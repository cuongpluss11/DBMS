#!/usr/bin/env python3
"""Làm sập máy chủ cơ sở dữ liệu giữa lúc đang bán, khởi động lại rồi kiểm đơn đã báo thành công và ba luật tồn kho.

Khác `fault_kill_cycles.py` (giết tiến trình ứng dụng), ở đây ứng dụng vẫn sống còn DBMS chết. Client giữ nguyên
`request_id` của yêu cầu đang dở, đọc DB trước khi gửi lại, và thử cho tới khi có kết quả chắc chắn.

Kiểu sự cố (--fault):
  proc : SIGKILL mọi container của DBMS rồi khởi động lại ngay (hệ điều hành còn sống, page cache còn).
  tikv : SIGKILL TiKV đang giữ leader của dòng tồn kho nóng, để chết --down giây rồi mới bật lại.
  vm   : khởi động lại nóng cả máy ảo bằng sysrq-b, không ghi page cache xuống ổ (gần với mất điện của máy ảo).
--weak-durability (chỉ MySQL): innodb_flush_log_at_trx_commit=2 và sync_binlog=0, làm đối chứng âm cho kiểu `vm`.

Chạy trên máy tải; --ssh là đích SSH của máy DBMS (có quyền docker và sudo).
Ví dụ: python scripts/fault_db_crash.py mysql --fault proc --cycles 10 --ssh ubuntu@10.20.1.5 --out results/crash
"""
import argparse
from collections import Counter
import json
import multiprocessing as mp
from pathlib import Path
import random
import subprocess
import threading
import time
from urllib.request import Request as HttpRequest, urlopen
import uuid

from flashsale.adapters.base import DBError, open_adapter
from flashsale.config import Dataset
from flashsale.data.loader import load, prepare_slots
from flashsale.infra import endpoint, pd_url
from flashsale.transactions.core import TxnContext, execute, lookup
from flashsale.validation.checks import validate
from flashsale.workload.generator import Request

HOT = 1
DATA = Dataset(warehouses=1, districts=10, items=100, customers=100, initial_orders=10, inventory=10 ** 9)
CONTAINERS = {"mysql": ["flashsale-mysql-mysql-1"], "mongo": ["flashsale-mongo-mongo-1"],
              "tidb": [f"flashsale-tidb-{n}-1" for n in ("pd", "tikv1", "tikv2", "tikv3", "tidb")]}
CLIENT_TIMEOUT = 5.0
REOPEN_EVERY = 40


def client(target, run_id, prefix, variant, index, last_ok, stop, give_up, records):
    rng = random.Random(prefix)
    ctx = (TxnContext("p2", 9, frozenset({HOT}), 50, rng=rng) if variant == "slots9" else TxnContext("p1"))
    db = None
    number = 0
    while not stop.is_set():
        base = f"{run_id}-{prefix}-{number}"
        d, c = rng.randint(1, 10), rng.randint(1, DATA.customers)
        req = (Request(base, run_id, "new_order", 1, d, c, ((HOT, rng.randint(1, 10)),)) if number % 2 == 0
               else Request(base, run_id, "payment", 1, d, c, amount=rng.randint(100, 5000)))
        number += 1
        started, errors, ambiguous, outcome, last = time.time(), 0, False, None, None
        while outcome is None:
            try:
                if db is None:
                    db = open_adapter(target, timeout=CLIENT_TIMEOUT)
                if errors and lookup(db, req) is not None:
                    outcome = "found"
                else:
                    execute(db, req, ctx)
                    outcome = "redo" if errors else "first"
            except Exception as exc:  # noqa: BLE001 - mọi lỗi đều thử lại cùng request_id
                errors += 1
                last = f"{exc!r} <- {exc.__cause__!r}"[:400]
                ambiguous = ambiguous or getattr(exc, "ambiguous", False)
                # Lỗi lặp 40 lần (khoảng 2 giây) thì mở kết nối mới: pymongo nối lại đúng lúc mongod đang khởi động có thể
                # giữ mãi kết nối "Sessions are not supported by this MongoDB deployment".
                if db is not None and (not isinstance(exc, DBError) or errors % REOPEN_EVERY == 0):
                    try:
                        db.close()
                    except Exception:  # noqa: BLE001
                        pass
                    db = None
                if give_up.is_set():
                    outcome = "unresolved"
                else:
                    time.sleep(0.05)
        now = time.time()
        if outcome != "unresolved":
            last_ok[index] = now
        records.append((base, req.kind, started, now, outcome, errors, ambiguous, last if errors >= REOPEN_EVERY else None))
    if db is not None:
        db.close()


def client_process(target, run_id, cycle, process, threads, variant, last_ok, stop, give_up, out):
    records = []
    pool = [threading.Thread(target=client, args=(target, run_id, f"{cycle}x{process * threads + t}", variant,
                                                  process * threads + t, last_ok, stop, give_up, records))
            for t in range(threads)]
    for thread in pool:
        thread.start()
    for thread in pool:
        thread.join()
    Path(out).write_text(json.dumps(records), encoding="utf-8")


class Node:
    def __init__(self, ssh):
        self.base = ["ssh", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=accept-new", "-o", "ConnectTimeout=5",
                     "-o", "ServerAliveInterval=5", ssh]

    def run(self, command, timeout=120):
        return subprocess.run([*self.base, command], capture_output=True, text=True, timeout=timeout, check=True,
                              stdin=subprocess.DEVNULL).stdout

    def crash_vm(self):
        self.run("sudo sysctl -qw kernel.sysrq=1; sudo -n true")
        at = time.time()
        proc = subprocess.Popen([*self.base, "echo b | sudo tee /proc/sysrq-trigger"], stdin=subprocess.DEVNULL,
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(3)
        proc.kill()
        proc.wait()
        return at

    def boot_id(self):
        return self.run("cat /proc/sys/kernel/random/boot_id", timeout=15).strip()


# PD mở hai kho LevelDB cục bộ (đệm thông tin Region và thống kê vùng nóng, TiKV gửi lại được) mà không fsync MANIFEST;
# máy sập ngay sau đó có thể để lại MANIFEST 0 byte và PD không khởi động được nữa. Bước sửa: dời thư mục hỏng sang
# chỗ khác (không xóa) rồi bật lại PD. In ra các thư mục đã dời.
REPAIR_PD = r'''
docker logs --since 60s flashsale-tidb-pd-1 2>&1 | grep -q "manifest corrupted" || exit 0
data=$(docker volume inspect -f "{{.Mountpoint}}" flashsale-tidb_pd_data)
docker stop flashsale-tidb-pd-1 >/dev/null
for name in region-meta hot-region; do
  manifest=$(sudo sh -c "ls $data/$name/MANIFEST-* 2>/dev/null | tail -1")
  if [ -n "$manifest" ] && ! sudo test -s "$manifest"; then
    sudo mv "$data/$name" "/data/$name.crash.$(date +%s)"; echo "$name"
  fi
done
docker start flashsale-tidb-pd-1 >/dev/null
docker restart flashsale-tidb-tidb-1 >/dev/null
'''


def pd(path, body=None):
    data = None if body is None else json.dumps(body).encode()
    with urlopen(HttpRequest(pd_url() + path, data=data), timeout=5) as response:
        text = response.read().decode()
    return json.loads(text) if body is None else text


def tidb_healthy(replicas, timeout=300):
    """Đủ 3 TiKV Up và mọi Region đủ số bản sao."""
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        try:
            up = [s for s in pd("/stores")["stores"] if s["store"]["state_name"] == "Up"]
            regions = pd("/regions")["regions"]
            if len(up) == 3 and all(len(r["peers"]) == replicas and not r.get("pending_peers") and not r.get("down_peers")
                                    and r.get("leader", {}).get("id") for r in regions):
                return len(regions)
        except Exception:  # noqa: BLE001
            pass
        time.sleep(2)
    raise RuntimeError("Cụm TiDB không về trạng thái đủ bản sao")


def stock_leader(target):
    db = open_adapter(target)
    try:
        # Một kho, 100 món nên bảng stock nằm gọn trong một Region.
        rows = db.query("SHOW TABLE stock REGIONS")
    finally:
        db.close()
    store = rows[0]["LEADER_STORE_ID"]
    address = next(s["store"]["address"] for s in pd("/stores")["stores"] if s["store"]["id"] == store)
    return address.split(":")[0], len(rows)


def wait_db(target, timeout=300):
    deadline = time.monotonic() + timeout
    while True:
        try:
            db = open_adapter(target, admin=True)
            try:
                return db.ping()
            finally:
                db.close()
        except Exception:
            if time.monotonic() > deadline:
                raise
            time.sleep(1)


def new_dataset(engine, variant):
    target = endpoint(engine)
    db = open_adapter(target, admin=True, timeout=60)
    db.create()
    counts = load(db, DATA, 2026)
    if variant == "slots9":
        prepare_slots(db, DATA, [HOT], 9)
    db.close()
    return target, uuid.uuid4().hex, counts, {"new_order": set(), "payment": set()}


def verify(target, run_id, counts, acked, variant):
    db = open_adapter(target, admin=False, timeout=120)
    try:
        orders = [r["request_id"] for r in db.rows("orders", ("request_id",), tagged=True)]
        payments = [r["request_id"] for r in db.rows("history", ("request_id",)) if r.get("request_id")]
        report = validate(db, DATA, run_id, sorted(acked["new_order"]), counts, slots=variant == "slots9")
    finally:
        db.close()
    return {"orders_db": len(orders), "orders_acked": len(acked["new_order"]),
            "orders_lost": len(acked["new_order"] - set(orders)), "orders_unacked": len(set(orders) - acked["new_order"]),
            "orders_duplicate": len(orders) - len(set(orders)),
            "payments_db": len(payments), "payments_acked": len(acked["payment"]),
            "payments_lost": len(acked["payment"] - set(payments)),
            "payments_unacked": len(set(payments) - acked["payment"]),
            "payments_duplicate": len(payments) - len(set(payments)),
            "validation": report["status"], "rules": report["rules"]}


def timings(records, fault_at):
    """Khoảng dài nhất không có đơn nào thành công quanh sự cố, và lúc đơn/giây trở lại 80% mức trước sự cố."""
    done = sorted(r[3] for r in records if r[1] == "new_order" and r[4] != "unresolved")
    before = sum(fault_at - 5 <= t < fault_at for t in done) / 5
    near = [t for t in done if t >= fault_at - 2]
    gap, start = max(((b - a, a) for a, b in zip(near, near[1:])), default=(None, None))
    recovered = None
    if gap is not None and before:
        t = start + gap
        while t + 1 <= done[-1]:
            if sum(t <= x < t + 1 for x in done) >= 0.8 * before:
                recovered = round(t - fault_at, 2)
                break
            t += 0.25
    series = [0] * int(done[-1] - fault_at + 6)
    for t in done:
        offset = int((t - fault_at + 5) // 1)
        if 0 <= offset < len(series):
            series[offset] += 1
    return {"orders_per_second_before": round(before, 1), "outage_seconds": None if gap is None else round(gap, 2),
            "outage_start_after_fault": None if start is None else round(start - fault_at, 2),
            "back_to_80pct_seconds": recovered, "orders_by_second_from_minus5": series}


def cycle(args, node, state, number, rng, work):
    target, run_id, counts, acked = state
    if args.weak_durability:
        db = open_adapter(target, admin=True)
        db.query("SET GLOBAL innodb_flush_log_at_trx_commit = 2")
        db.query("SET GLOBAL sync_binlog = 0")
        db.close()
    victims, regions = CONTAINERS[args.engine], None
    if args.fault == "tikv":
        tidb_healthy(args.replicas)
        service, regions = stock_leader(target)
        victims = [f"flashsale-tidb-{service}-1"]
    ctx = mp.get_context("spawn")
    total = args.processes * args.threads
    last_ok, stop, give_up = ctx.Array("d", total, lock=False), ctx.Event(), ctx.Event()
    outs = [work / f"{run_id}-{number}-{p}.json" for p in range(args.processes)]
    procs = [ctx.Process(target=client_process, args=(target, run_id, number, p, args.threads, args.variant, last_ok,
                                                      stop, give_up, str(outs[p]))) for p in range(args.processes)]
    for proc in procs:
        proc.start()
    deadline = time.monotonic() + 60
    while min(last_ok) == 0 and time.monotonic() < deadline:
        time.sleep(0.1)
    time.sleep(6 + rng.uniform(0, 4))
    if args.fault == "vm":
        boot = node.boot_id()
        fault_at = node.crash_vm()
        back_at = fault_at + 3
        dead_at = fault_at + 1
    elif args.fault == "proc":
        names = " ".join(victims)
        stamps = node.run(f"date +%s.%N; docker kill {names} >/dev/null; date +%s.%N; docker start {names} >/dev/null").split()
        fault_at, back_at = map(float, stamps)
        dead_at = back_at
    else:
        stamps = node.run(f"date +%s.%N; docker kill {victims[0]} >/dev/null; date +%s.%N").split()
        fault_at, dead_at = map(float, stamps)
        time.sleep(args.down)
        back_at = time.time()
        node.run(f"docker start {victims[0]}")
    deadline = time.monotonic() + 400
    repaired, repaired_after = [], None
    next_check = fault_at + 90
    while min(last_ok) < back_at and time.monotonic() < deadline:
        time.sleep(0.2)
        if args.engine == "tidb" and args.fault == "vm" and time.time() >= next_check:
            next_check = time.time() + 45
            moved = node.run(REPAIR_PD).split()
            if moved:
                repaired += moved
                repaired_after = round(time.time() - fault_at, 1)
    all_back = min(last_ok) >= back_at
    time.sleep(args.tail)
    stop.set()
    if not all_back:
        give_up.set()
    for proc in procs:
        proc.join(timeout=120)
        if proc.is_alive():
            give_up.set()
            proc.join(timeout=30)
            proc.kill()
    records = [tuple(r) for out in outs for r in json.loads(out.read_text(encoding="utf-8"))]
    for request_id, kind, _, _, outcome, *_ in records:
        if outcome != "unresolved":
            acked[kind].add(request_id)
    if args.fault == "vm" and node.boot_id() == boot:
        raise RuntimeError("Máy ảo chưa khởi động lại, chu kỳ không hợp lệ")
    # Yêu cầu đang dở lúc DBMS chết: gửi trước khi chết hẳn, gặp lỗi và chỉ có kết quả sau đó. Mốc `dead_at` (lệnh kill
    # đã xong) loại các lần thử lại thông thường vì xung đột ghi.
    hit = [r for r in records if r[5] and r[2] <= dead_at <= r[3]]
    result = {"cycle": number, "fault_at": fault_at, "victims": victims, "stock_regions": regions, "all_clients_back": all_back,
              "pd_stores_repaired": repaired, "pd_repaired_after": repaired_after,
              "in_flight": len(hit), "in_flight_committed": sum(r[4] == "found" for r in hit),
              "in_flight_not_committed": sum(r[4] == "redo" for r in hit),
              "in_flight_ambiguous_commit": sum(r[6] for r in hit),
              "unresolved": sum(r[4] == "unresolved" for r in records),
              "stuck_errors": dict(Counter(r[7] for r in records if r[7]).most_common(5)),
              **timings(records, fault_at), **verify(target, run_id, counts, acked, args.variant)}
    result["passed"] = (result["validation"] == "VALID" and not any(
        result[k] for k in ("orders_lost", "orders_unacked", "orders_duplicate", "payments_lost", "payments_unacked",
                            "payments_duplicate", "unresolved")))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("engine", choices=tuple(CONTAINERS))
    parser.add_argument("--fault", choices=("proc", "tikv", "vm"), required=True)
    parser.add_argument("--variant", choices=("cond", "slots9"), default="cond")
    parser.add_argument("--cycles", type=int, default=10)
    parser.add_argument("--processes", type=int, default=8)
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--down", type=float, default=40)
    parser.add_argument("--tail", type=float, default=6)
    parser.add_argument("--replicas", type=int, choices=(1, 3), default=1, help="TiDB: số bản sao mỗi Region")
    parser.add_argument("--weak-durability", action="store_true")
    parser.add_argument("--ssh", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    if (args.fault == "tikv" and args.engine != "tidb") or (args.weak_durability and args.engine != "mysql"):
        parser.error("tikv chỉ dùng cho tidb, --weak-durability chỉ dùng cho mysql")
    node, rng, work = Node(args.ssh), random.Random(2026), Path(args.out) / "raw"
    work.mkdir(parents=True, exist_ok=True)
    label = "-".join([args.engine, args.fault, args.variant, *([f"rf{args.replicas}"] if args.engine == "tidb" else []),
                      *(["weak"] if args.weak_durability else [])])
    info = wait_db(endpoint(args.engine))
    if args.engine == "tidb":
        pd("/config", {"max-replicas": args.replicas})
        tidb_healthy(args.replicas)
    state, cycles, failures = None, [], []
    for number in range(1, args.cycles + 1):
        try:
            if state is None:
                state = new_dataset(args.engine, args.variant)
            row = cycle(args, node, state, number, rng, work)
        except Exception as exc:  # noqa: BLE001 - ghi lại rồi đi tiếp với dataset mới
            failures.append({"cycle": number, "error": f"{type(exc).__name__}: {exc}"})
            print(f"LỖI {label} chu kỳ {number}: {exc}", flush=True)
            state = None
            wait_db(endpoint(args.engine))
            continue
        cycles.append(row)
        print(f"Điểm {label} {number}: ngừng {row['outage_seconds']}s, 80% sau {row['back_to_80pct_seconds']}s, dở "
              f"{row['in_flight_committed']}/{row['in_flight']}, mất {row['orders_lost']}+{row['payments_lost']}, "
              f"{row['validation']}, {'ĐẠT' if row['passed'] else 'KHÔNG ĐẠT'}"
              + (f" (phải sửa PD: {', '.join(row['pd_stores_repaired'])})" if row["pd_stores_repaired"] else ""), flush=True)
        if not row["passed"]:
            state = None  # sổ đã lệch: chu kỳ sau dùng dataset mới để không cộng dồn lỗi cũ
        (Path(args.out) / f"{label}.json").write_text(json.dumps(
            {"label": label, "engine": args.engine, "fault": args.fault, "variant": args.variant,
             "replicas": args.replicas if args.engine == "tidb" else None, "weak_durability": args.weak_durability,
             "clients": args.processes * args.threads, "client_timeout_seconds": CLIENT_TIMEOUT,
             "down_seconds": args.down if args.fault == "tikv" else None, "dbms": info,
             "cycles": cycles, "invalid_cycles": failures}, ensure_ascii=False, indent=1, default=str), encoding="utf-8")


if __name__ == "__main__":
    main()
