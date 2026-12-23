"""Tổng hợp số liệu đo kiểm chứng ngày 23 và 24/12/2026 (results/official/verify-2026-12) dùng trong Mục 2.4–2.7, Phụ lục C và D."""
import json
import re
import sys
from pathlib import Path
from statistics import median

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1] / "results/official/verify-2026-12"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def mid(values, digits=0):
    return f"{median(values):.{digits}f} ({min(values):.{digits}f}–{max(values):.{digits}f})"


def points(folder):
    for path in sorted(folder.rglob("*.json")):
        runs = load(path)
        assert all(r["validation"]["status"] == "VALID" for r in runs), path
        yield path.relative_to(ROOT).as_posix(), runs


def deadlocks():
    """Mỗi bản ghi khác nhau: (chờ vòng, tồn lớn nhất của các slot đang giữ hoặc chờ)."""
    seen = {}
    for block in (ROOT / "mysql-deadlock/innodb-status.txt").read_text(encoding="utf-8").split("#### "):
        stamp = re.search(r"DEADLOCK\n-+\n(\S+ \S+) ", block)
        if not stamp or stamp[1] in seen:
            continue
        slots, stock = {}, []
        for part in re.split(r"\n(?=\*\*\* )", block):
            head = re.match(r"\*\*\* \((\d)\) (HOLDS|WAITING)", part)
            if head:
                slots[head[2], head[1]] = {int(x, 16) - (1 << 31) for x in re.findall(r"\n 2: len 4; hex (\w+)", part)}
                stock += [int(x, 16) - (1 << 63) for x in re.findall(r"\n 5: len 8; hex (\w+)", part)]
        cycle = slots["WAITING", "1"] <= slots["HOLDS", "2"] and slots["WAITING", "2"] <= slots["HOLDS", "1"]
        seen[stamp[1]] = (cycle, max(stock))
    return list(seen.values())


print("== MySQL: đơn/giây | lượt từ chối/giây | deadlock mỗi lượt")
for name, runs in points(ROOT / "mysql-deadlock"):
    m = [r["measurement"] for r in runs]
    print(name, mid([x["new_order_success"] / 60 for x in m]), "|", mid([x["out_of_stock_all"] / 60 for x in m]), "|",
          mid([r["server_deadlocks"] for r in runs]))
found = deadlocks()
print(f"nhật ký deadlock: {len(found)} bản ghi, chờ vòng {sum(c for c, _ in found)}, "
      f"mọi slot liên quan đều hết hàng {sum(s == 0 for _, s in found)}")

print("== MongoDB: TPS cả pha | giây chạy DDL | lỗi hết thời gian chờ")
groups = {}
for path in (ROOT / "mongo-createindex").glob("*/result.json"):
    run = load(path)
    assert run["validation"]["status"] == "VALID", path
    groups.setdefault(run["scenario"], []).append(run)
for name, runs in sorted(groups.items()):
    print(name, mid([r["measurement"]["tps"] for r in runs], 1), "|", mid([r["ddl"]["duration_seconds"] for r in runs], 1),
          "|", mid([r["measurement"]["error_counts"]["timeout"] for r in runs]))
lines = (ROOT / "mongo-createindex/mongo-currentop.jsonl").read_text(encoding="utf-8").splitlines()
waiting = [s for s in map(json.loads, lines) if s.get("index_ops") and s["index_ops"][0]["waitingForLock"]
           and s["index_ops"][0]["locks"].get("Collection") == "W"]
print(f"mẫu createIndex đang chờ khóa: {len(waiting)}, có phiên đọc giữ khóa ý định: "
      f"{sum(any(t['locks'].get('Collection') == 'w' for t in s['long_txn']) for s in waiting)}, "
      f"có lệnh khác xếp hàng: {sum(any(k != 'createIndexes' for k in s['wait_by_cmd']) for s in waiting)}")

print("== TiDB: TPS | CPU TiDB Server | CPU từng TiKV (% của một vCPU)")
for name, runs in points(ROOT / "tidb-vcpu"):
    cpu = [r["container_cpu_pct"] for r in runs]
    print(name, mid([r["measurement"]["tps"] for r in runs]), "|", mid([c["tidb"] for c in cpu]), "|",
          " / ".join(f"{median(c[k] for c in cpu):.0f}" for k in ("tikv1", "tikv2", "tikv3")))

print("== Ổ đĩa: TPS ở 3.000 IOPS | TPS ở 10.000 IOPS")
for engine in ("mysql", "mongo"):
    for point in ("cond", "slots9", "slots27"):
        cells = []
        for iops in (3000, 10000):
            runs = load(ROOT / f"disk-one/{engine}-{iops}/{point}.json")
            assert all(r["validation"]["status"] == "VALID" for r in runs), (engine, iops, point)
            cells.append(mid([r["measurement"]["tps"] for r in runs]))
        print(engine, point, "|", " | ".join(cells))
