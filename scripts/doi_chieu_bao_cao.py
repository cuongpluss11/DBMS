#!/usr/bin/env python3
"""Tính lại từng con số trong các bảng của báo cáo từ số liệu gốc và ghi kèm đường dẫn tới lượt đo (chỉ đọc, không cần DBMS).

Sinh docs/doi-chieu/ (để đọc) và results/official/doi-chieu.csv (để lọc). Mã thoát 1 nếu có số lệch.

  python scripts/doi_chieu_bao_cao.py
"""
import csv
import json
from collections import defaultdict
from pathlib import Path
from statistics import median
import sys

ROOT = Path(__file__).resolve().parents[1]
OFFICIAL = ROOT / "results/official"
HE = {"mysql": "MySQL", "mongo": "MongoDB", "tidb": "TiDB"}
out = []
titles = {}


def load(path):
    return json.loads((OFFICIAL / path).read_text(encoding="utf-8"))


def index(folder, name="INDEX.csv"):
    with (OFFICIAL / folder / name).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def add(table, config, metric, reported, value, sources, digits=0):
    """`reported` là số in trong báo cáo; khớp khi số tính lại làm tròn về đúng số đó."""
    ok = value is not None and abs(value - reported) <= 0.5 * 10 ** -digits + 1e-6
    out.append((table, config, metric, reported, value, digits, sorted(set(sources)), ok))


def pick(folder, runs="runs/", **want):
    """Các lượt trong INDEX.csv khớp mọi điều kiện; trả về [(result.json đã đọc, đường dẫn)]."""
    found = []
    for row in index(folder):
        if all((float(row[k]) == v) if isinstance(v, float) else row[k] == str(v) for k, v in want.items()):
            path = f"{folder}/{runs}{row['run_id']}/result.json"
            found.append((load(path), path))
    assert found, (folder, want)
    return found


def runs_in(path):
    return [(run, path) for run in load(path)]


def mid(runs, key):
    return median(key(run) for run, _ in runs)


def tps(run):
    return run["measurement"]["tps"]


def p99(run):
    return run["measurement"]["p99_ms"]


def orders(run):
    return run["measurement"]["new_order_success"] / 60


def refused(run):
    return run["measurement"]["out_of_stock_all"] / 60


def refused_in_window(run):
    return run["measurement"]["failure_counts"]["out_of_stock"] / 60


def put(table, config, metric, reported, runs, key, digits=0):
    add(table, config, metric, reported, mid(runs, key), [p for _, p in runs], digits)


# ---- Mục 2.2 và 2.4.1–2.4.4 (đợt chính, results/official/2.2-aws)
D22 = {"mysql": "2.2-aws/mysql", "mongo": "2.2-aws/mongo", "tidb": "2.2-aws/tidb3"}
COND = dict(label="hotspot", variant="p1", slots="", txn_mode="default", mongo_design="a")
LEVELS = [("θ = 0", 0.0, False), ("θ = 0,5", 0.5, False), ("θ = 0,7", 0.7, False), ("θ = 0,9", 0.9, False), ("một món", 0.0, True)]


def cond(engine, clients, theta, hot):
    folder = "2.2-aws/mongo-t1-c256-postfix" if engine == "mongo" and clients == 256 else D22[engine]
    return pick(folder, **COND, concurrency=clients, theta=theta, hot_item=hot)


titles["2.2.1"] = "TPS ở 64 client theo mức tập trung"
for engine, values in {"mysql": (1416, 1387, 1392, 1252, 426), "mongo": (1884, 1880, 1867, 1698, 673), "tidb": (956, 929, 983, 807, 255)}.items():
    for (name, theta, hot), value in zip(LEVELS, values):
        put("2.2.1", f"{HE[engine]}, {name}", "TPS", value, cond(engine, 64, theta, hot), tps)

titles["2.2.2"] = "Chỉ số tranh chấp ở 64 client, một món"
hot64 = cond("mysql", 64, 0.0, True)
put("2.2.2", "MySQL", "chờ khóa ÷ thời gian client (%)", 97, hot64, lambda r: r["lock_wait_ms"] / (64 * 600))
put("2.2.2", "MySQL, θ = 0,9", "deadlock", 23, cond("mysql", 64, 0.9, False), lambda r: r["measurement"]["error_counts"]["deadlock"])
hot64 = cond("mongo", 64, 0.0, True)
put("2.2.2", "MongoDB", "yêu cầu bị hủy (%)", 15.8, hot64, lambda r: r["measurement"]["abort_pct"], 1)
put("2.2.2", "MongoDB", "yêu cầu phải thử lại (%)", 40.4, hot64, lambda r: r["measurement"]["retry_pct"], 1)
put("2.2.2", "MongoDB", "lỗi write_conflict", 75207, hot64, lambda r: r["measurement"]["error_counts"]["write_conflict"])
rpc = runs_in("improve-2026-12/improve-t2-tidb/" + next((OFFICIAL / "improve-2026-12/improve-t2-tidb").glob("*.json")).name)
for name, value, pickone in (("nhỏ nhất", 3.77, min), ("lớn nhất", 3.84, max)):
    add("2.2.2", "TiDB", f"RPC khóa bi quan, {name} (triệu ms trong 60 giây)", value, pickone(r["lock_wait_ms"] for r, _ in rpc) / 1e6, [p for _, p in rpc], 2)

titles["2.3.1"] = "Đọc rồi ghi đè làm mất cập nhật"
for engine, (count, invalid, broken) in {"mysql": (7, 7, 1328), "tidb": (7, 7, 1031), "mongo": (21, 0, 0)}.items():
    runs = pick(D22[engine], variant="p0")
    src = [p for _, p in runs]
    add("2.3.1", HE[engine], "số lượt", count, len(runs), src)
    add("2.3.1", HE[engine], "lượt INVALID", invalid, sum(r["validation"]["status"] == "INVALID" for r, _ in runs), src)
    add("2.3.1", HE[engine], "dòng vi phạm luật khớp sổ", broken,
        sum("item" in e for r, _ in runs for e in r["validation"]["errors"].get("reconciliation", [])), src)

titles["2.3.2a"] = "Giết tiến trình ứng dụng"
KILL = [("TiDB, có hết hàng", "fault-injection/tidb-kill-stockout.json", 92, 76, 16, 119),
        ("TiDB, nhiều đơn", "fault-injection/tidb-kill-orders.json", 128, 95, 33, 3000),
        ("TiDB, đối chứng âm", "fault-injection/tidb-kill-idempotency-off.json", 129, 107, 22, 3051),
        ("MySQL, có hết hàng", "improve-2026-12/fault-injection/mysql-stock30.json", 31, 31, 0, 120),
        ("MySQL, nhiều đơn", "improve-2026-12/fault-injection/mysql-stock2000.json", 33, 31, 2, 3000),
        ("MySQL, đối chứng âm", "improve-2026-12/fault-injection/mysql-idem-off.json", 32, 30, 2, 3012),
        ("MongoDB, có hết hàng", "improve-2026-12/fault-injection/mongo-stock30.json", 46, 29, 16, 122),
        ("MongoDB, nhiều đơn", "improve-2026-12/fault-injection/mongo-stock2000.json", 55, 31, 22, 2859),
        ("MongoDB, đối chứng âm", "improve-2026-12/fault-injection/mongo-idem-off.json", 56, 32, 23, 2869)]
for name, path, *values in KILL:
    data = load(path)
    for metric, key, value in zip(("lần giết", "trúng cửa sổ đã commit", "chết trước commit", "đơn trong DB"),
                                  ("kills", "rerun_found_committed", "rerun_not_committed", "orders_committed_in_db"), values):
        add("2.3.2a", name, metric, value, data[key], [path])

titles["2.3.2b"] = "Làm sập máy chủ cơ sở dữ liệu"
CRASH = [("MySQL, giết tiến trình", ["chinh/mysql-proc-cond", "chinh/mysql-proc-slots9"], 20, 0, 3.6),
         ("MySQL, sập máy ảo", ["chinh/mysql-vm-cond"], 10, 0, 38.5),
         ("MySQL nới lỏng ghi đĩa, sập máy ảo", ["chinh/mysql-vm-cond-weak"], 10, 2623, 27.0),
         ("MongoDB, giết tiến trình", ["chinh/mongo-proc-cond", "chinh/mongo-proc-slots9"], 20, 0, 4.3),
         ("MongoDB, sập máy ảo", ["chinh/mongo-vm-cond"], 10, 0, 25.1),
         ("TiDB rf=1, giết mọi tiến trình", ["chinh/tidb-proc-cond-rf1", "chinh/tidb-proc-slots9-rf1"], 20, 0, 5.9),
         ("TiDB rf=1, giết một TiKV", ["chinh/tidb-tikv-cond-rf1"], 5, 0, 42.3),
         ("TiDB rf=3, giết một TiKV", ["tidb-3-ban-sao-va-sap-may/tidb-tikv-cond-rf3"], 10, 0, 14.1)]
for name, files, count, lost, outage in CRASH:
    src = [f"db-crash/{f}.json" for f in files]
    cycles = [c for p in src for c in load(p)["cycles"]]
    add("2.3.2b", name, "số lần sập", count, len(cycles), src)
    add("2.3.2b", name, "đơn đã xác nhận bị mất", lost, sum(c["orders_lost"] for c in cycles), src)
    add("2.3.2b", name, "ngừng bán, trung vị (giây)", outage, median(c["outage_seconds"] for c in cycles), src, 1)

SLOT = dict(label="hotspot", variant="p2", concurrency=64)
titles["2.4.1"] = "Chia slot ở 64 client, một món"
for engine, values in {"mysql": (426, 397, 992, 1847, 2741), "mongo": (673, 808, 1603, 2854, 3955), "tidb": (255, 229, 588, 1286, 2157)}.items():
    put("2.4.1", f"{HE[engine]}, trừ có điều kiện", "TPS", values[0], cond(engine, 64, 0.0, True), tps)
    for slots, value in zip((1, 3, 9, 27), values[1:]):
        put("2.4.1", f"{HE[engine]}, {slots} slot, lô 50", "TPS", value, pick(D22[engine], **SLOT, slots=slots, order_id_batch=50, hot_item=True), tps)

titles["2.4.2"] = "Cấp mã đơn theo lô, 9 slot, 64 client"
for engine, values in {"mysql": (1504, 1847, 1423, 1786), "mongo": (1893, 2854, 1874, 3060), "tidb": (958, 1286, 912, 2276)}.items():
    for (name, hot, batch), value in zip((("một món, không lô", True, 0), ("một món, lô 50", True, 50), ("θ = 0,9, không lô", False, 0), ("θ = 0,9, lô 50", False, 50)), values):
        put("2.4.2", f"{HE[engine]}, {name}", "TPS", value, pick(D22[engine], **SLOT, slots=9, order_id_batch=batch, hot_item=hot), tps)

titles["2.4.3"] = "Chia slot và điều tiết, tải vòng mở, 256 client"
for engine, rows in {"mongo": [(1500, 1500, 28, 1500, 28), (2500, 2500, 77, 2500, 61), (3100, 3099, 315, 3100, 96), (3700, 3699, 327, 3700, 67)],
                     "mysql": [(900, 900, 50, 900, 48), (1450, 1450, 93, 1450, 74), (1800, 1798, 580, 1303, 4796), (2200, 2055, 1750, 1100, 4990)]}.items():
    for rate, *values in rows:
        for variant, name, (a, b) in (("p2", "chia slot", values[:2]), ("p3", "điều tiết", values[2:])):
            folder = "2.2-aws/mongo-t3-p2-postfix" if (engine, variant) == ("mongo", "p2") else f"2.2-aws/{engine}-t3"
            runs = pick(folder, variant=variant, arrival_rate=float(rate), concurrency=256)
            put("2.4.3", f"{HE[engine]}, {rate} yêu cầu/giây, {name}", "TPS", a, runs, tps)
            put("2.4.3", f"{HE[engine]}, {rate} yêu cầu/giây, {name}", "p99 (ms)", b, runs, p99)

titles["2.4.4"] = "Độ nhạy theo ngưỡng p99, MySQL, 256 client"
for rate, base, *rows in ((1800, (1788, 555), (500, 0, 1399, 4712), (500, 1, 1383, 4216), (1000, 0, 1800, 598), (2000, 0, 1799, 608)),
                          (2200, (2041, 1736), (500, 0, 1071, 5172), (500, 1, 1070, 5005), (1000, 0, 1908, 2128), (2000, 0, 2034, 1634))):
    runs = pick("2.2-aws/mysql-p3sens", variant="p2", arrival_rate=float(rate))
    groups = [("chia slot", runs, *base)]
    throttled = defaultdict(list)
    for run, path in pick("2.2-aws/mysql-p3sens", variant="p3", arrival_rate=float(rate)):
        manifest = load(path.replace("result.json", "manifest.json"))
        throttled[manifest["config"]["p99_limit_ms"]].append((manifest["started_utc"], run, path))
    for limit, again, a, b in rows:  # ngưỡng 500 ms được đo hai lần, phân biệt bằng thời điểm chạy
        found = [(run, path) for _, run, path in sorted(throttled[limit], key=lambda x: x[0])][3 * again:3 * again + 3]
        groups.append((f"điều tiết, ngưỡng {limit} ms{' (lặp lại)' if again else ''}", found, a, b))
    for name, found, a, b in groups:
        put("2.4.4", f"{rate} yêu cầu/giây, {name}", "TPS", a, found, tps)
        put("2.4.4", f"{rate} yêu cầu/giây, {name}", "p99 (ms)", b, found, p99)

titles["2.4.5"] = "Cơ chế riêng từng hệ, một món, 128 client"
OWN = dict(label="hotspot", concurrency=128, hot_item=True)
for name, engine, want, value in (
        ("MySQL, legacy", "mysql", dict(variant="legacy", lock_order=False, nowait=False, stored_procedure=False), 375),
        ("MySQL, stored procedure", "mysql", dict(variant="legacy", stored_procedure=True), 633),
        ("MySQL, NOWAIT", "mysql", dict(variant="legacy", nowait=True), 644),
        ("MySQL, khóa theo thứ tự i_id", "mysql", dict(variant="legacy", lock_order=True), 379),
        ("MongoDB giao dịch", "mongo", dict(mongo_design="a"), 845),
        ("MongoDB nhúng", "mongo", dict(mongo_design="b"), 8354),
        ("TiDB, bi quan", "tidb", dict(txn_mode="pessimistic"), 250),
        ("TiDB, lạc quan", "tidb", dict(txn_mode="optimistic"), 22)):
    put("2.4.5", name, "TPS", value, pick(D22[engine], **OWN, **want), tps)

# ---- Mục 2.4.5, 2.4.6 (đợt bổ sung, results/official/improve-2026-12)
EXTRA = "improve-2026-12"
CHECK = "verify-2026-12"


def point(folder, suffix):
    found = list((OFFICIAL / EXTRA / folder).glob(f"*-{suffix}.json"))
    assert len(found) == 1, (folder, suffix, found)
    return runs_in(f"{EXTRA}/{folder}/{found[0].name}")


titles["2.4.6"] = "Hết hàng, một món, 8 client"
for name, suffix, *values in (("trừ có điều kiện", "s1-cond", 718, 579, 376, 0), ("9 slot", "s2-slots9", 408, 313, 45, 11338),
                              ("27 slot", "s3-slots27", 153, 155, 14, 10470), ("9 slot, gộp slot", "slots9-merge", 717, 580, 396, 0),
                              ("9 slot, chặn sớm", "slots9-early", 758, 625, 614, 41), ("9 slot, gộp slot và chặn sớm", "slots9-both", 766, 639, 554, 0)):
    for engine, value in zip(HE, values):
        put("2.4.6", f"{HE[engine]}, {name}", "TPS", value, point(f"improve-s-{engine}", suffix), tps)
    put("2.4.6", f"MySQL, {name}", "deadlock của máy chủ", values[3], point("improve-s-mysql", suffix), lambda r: r["server_deadlocks"])

titles["2.4.7"] = "Điều tiết, tải vòng mở, 256 client"
for name, suffix, *values in (("chia slot", "q-p2", (2172, 763), (3100, 64), (3700, 67), (1500, 58), (1619, 3017)),
                              ("điều tiết mặc định", "q-p3-default", (1349, 4803), (3100, 156), (3700, 343), (1500, 74), (1756, 1620)),
                              ("điều tiết nhẹ", "q-p3-gentle", (1684, 3702), (3100, 145), (3700, 81), (1499, 86), (1794, 1444)),
                              ("điều tiết nhẹ và sàn 16", "q-p3-gentle-floor16", (1750, 2773), (3100, 49), (3700, 52), (1500, 215), (1800, 186))):
    for (engine, folder, rate), (a, b) in zip((("mysql", "improve-q-mysql", 2200), ("mongo", "improve-qm-mongo", 3100), ("mongo", "improve-qm-mongo", 3700),
                                               ("tidb", "improve-q2-tidb", 1500), ("tidb", "improve-q2-tidb", 1800)), values):
        runs = point(folder, f"{suffix}-r{rate}")
        put("2.4.7", f"{HE[engine]}, {rate} yêu cầu/giây, {name}", "TPS", a, runs, tps)
        put("2.4.7", f"{HE[engine]}, {rate} yêu cầu/giây, {name}", "p99 (ms)", b, runs, p99)

titles["2.4.8"] = "Tồn nhỏ trên 10 kho, 64 client"
for name, suffix, *values in (("trừ có điều kiện, đơn một kho", "w1-cond", 1165, 2858, 2323), ("9 slot", "w2-slots9", 1146, 2489, 1833),
                              ("9 slot, gộp slot và chặn sớm", "w3-slots9-both", 1161, 2728, 2143), ("trừ có điều kiện, đơn 1 đến 3 kho", "cross-cond", 1078, 2611, 2209),
                              ("9 slot, đơn 1 đến 3 kho", "cross-slots9", 1031, 2332, 1533), ("9 slot, gộp slot và chặn sớm, đơn 1 đến 3 kho", "cross-both", 1054, 2517, 1869)):
    for engine, value in zip(HE, values):
        put("2.4.8", f"{HE[engine]}, {name}", "TPS", value, point(f"improve-w-{engine}", suffix), tps)

FOUR = (("trừ có điều kiện", "cond"), ("9 slot", "slots9"), ("9 slot, điều tiết mặc định", "p3"), ("9 slot, điều tiết nhẹ", "p3-gentle"))
THREE = (("trừ có điều kiện", "cond"), ("9 slot", "slots9"), ("9 slot, gộp slot và chặn sớm", "slots9-both"))
for table, title, folder, prefix, columns, metric, key, data in (
    ("2.4.9", "Tăng client khi còn hàng, θ = 0,9", "scale-c", "c", FOUR, "TPS", tps, {
        "mysql": {256: (1099, 1772, 1184, 1629), 512: (1084, 1799, 1190, 1616), 1024: (1050, 1655, 1228, 1648), 2048: (1024, 1563, 1255, 1711)},
        "mongo": {256: (3276, 4166, 3875, 4114), 512: (4035, 5110, 4414, 4736), 1024: (3109, 3960, 4498, 4888)},
        "tidb": {256: (447, 1521, 1818, 1844), 512: (380, 983, 2399, 2200), 1024: (324, 620, 2400, 2442), 2048: (276, 541, 2080, 1627)}}),
    ("2.4.10", "Tăng client khi hết hàng, một món", "scale-cs", "cs", THREE, "lượt từ chối mỗi giây", refused_in_window, {
        "mysql": {512: (2678, 155, 5537), 1024: (2541, 117, 3598), 2048: (1725, 68, 1003)},
        "mongo": {512: (7059, 3868, 7692), 1024: (6541, 3699, 6983)},
        "tidb": {512: (358, 0, 33), 1024: (377, 0, 14), 2048: (347, 0, 10)}}),
    ("2.4.11", "Tăng client khi còn hàng, một món", "one-c", "c", FOUR, "đơn thành công mỗi giây", orders, {
        "mysql": {64: (195, 846, 820, 838), 256: (183, 873, 791, 819), 512: (181, 911, 806, 841), 1024: (174, 883, 820, 854), 2048: (164, 863, 809, 847)},
        "mongo": {64: (286, 839, 435, 862), 256: (284, 1324, 431, 1061), 512: (193, 937, 440, 1068), 1024: (21, 163, 433, 1037)},
        "tidb": {64: (118, 579, 449, 519), 256: (112, 590, 536, 557), 512: (108, 597, 558, 571), 1024: (116, 515, 576, 575), 2048: (90, 544, 558, 588)}})):
    titles[table] = title
    for engine, rows in data.items():
        for clients, values in rows.items():
            for (name, suffix), value in zip(columns, values):
                put(table, f"{HE[engine]}, {clients} client, {name}", metric, value, point(f"{folder}-{engine}", f"{prefix}{clients}-{suffix}"), key)

titles["2.4.12"] = "Dò slot không khóa khi hết hàng, một món"
for engine, clients, *values in (("mysql", 8, 714, 398, 571, 758), ("mysql", 512, 2756, 162, 4970, 5611), ("tidb", 8, 422, 46, 567, 657), ("tidb", 512, 453, 0.1, 2727, 26)):
    for (name, suffix), value in zip((("trừ có điều kiện", "cond"), ("9 slot", "slots9"), ("9 slot, dò không khóa", "peek"), ("9 slot, gộp slot và chặn sớm", "both")), values):
        put("2.4.12", f"{HE[engine]}, {clients} client, {name}", "lượt từ chối mỗi giây", value, point(f"probe-p-{engine}", f"p-out{clients}-{suffix}"), refused, 1 if value == 0.1 else 0)

# ---- Mục 2.5 (results/official/2.3-aws)
titles["2.5.1"] = "Thêm TiKV, θ = 0,9, 64 client"
for nodes, a, b in ((1, 616, 845), (3, 751, 2121)):
    for name, want, value in (("trừ có điều kiện", dict(variant="p1"), a), ("27 slot", dict(variant="p2", slots=27), b)):
        put("2.5.1", f"{nodes} TiKV, {name}", "TPS", value, pick(f"2.3-aws/tidb{nodes}", theta=0.9, **want), tps)

titles["2.5.2"] = "Đơn nhiều kho và vị trí leader, 3 TiKV"
for name, place, rows in (("PD tự quyết", "none", ((1569, 163), (1746, 135), (1487, 158))), ("tách", "spread", ((1459, 209), (1562, 189), (1539, 183))),
                          ("chung theo nhóm", "group", ((2022, 133), (1455, 202), (1462, 203)))):
    for span, (a, b) in zip(("1-1", "2-2", "3-4"), rows):
        runs = pick("2.3-aws/tidb3", placement=place, placement_scope="all", order_warehouses=span)
        kho = {"1-1": "1", "2-2": "2", "3-4": "3–4"}[span]
        put("2.5.2", f"{name}, {kho} kho", "TPS", a, runs, tps)
        put("2.5.2", f"{name}, {kho} kho", "p99 (ms)", b, runs, p99)

titles["2.5.3"] = "Sao chép: rf=3 → rf=1 → rf=3"
for name, want, values in (("trừ có điều kiện, θ = 0", dict(theta=0.0), (1597, 2147, 1128)), ("trừ có điều kiện, θ = 0,9", dict(theta=0.9, variant="p1"), (667, 535, 519)),
                           ("3 slot", dict(variant="p2", slots=3), (1030, 1370, 984)), ("9 slot", dict(variant="p2", slots=9), (1280, 2391, 1365)),
                           ("27 slot", dict(variant="p2", slots=27), (1272, 1915, 1403))):
    for phase, value in zip(("ph1-rf3", "ph2-rf1", "ph3-rf3"), values):
        put("2.5.3", f"{name}, pha {phase[2]} ({phase[4:6]}={phase[6]})", "TPS", value, pick("2.3-aws/tidb3-R2", run_note=f"tidb3-{phase}", **want), tps)

# ---- Phụ lục C (kiểm chứng cơ chế, results/official/verify-2026-12)
titles["C.1.1"] = "Các điểm mốc nền"
for name, value, tail, want in (
        ("MySQL mặc định, 8 client", 259, 150, dict(engine="mysql", label="baseline", concurrency=8, warehouse_mode="uniform")),
        ("MySQL chỉnh, 8 client", 438, 65, dict(engine="mysql", label="baseline-tuned")),
        ("MongoDB, 8 client", 448, 54, dict(engine="mongo", label="baseline-cross", concurrency=8)),
        ("TiDB, 8 client", 447, 46, dict(engine="tidb", label="baseline-cross", concurrency=8)),
        ("MySQL mặc định, một kho, 8 client", 381, 106, dict(engine="mysql", label="baseline", warehouse_mode="single-warehouse")),
        ("MySQL mặc định, 1 client", 185, 14, dict(engine="mysql", label="baseline", concurrency=1)),
        ("MongoDB, 1 client", 190, 10, dict(engine="mongo", label="baseline-cross", concurrency=1)),
        ("TiDB, 1 client", 96, 27, dict(engine="tidb", label="baseline-cross", concurrency=1)),
        ("MySQL, Payment cập nhật w_ytd, d_ytd", 251, 161, dict(engine="mysql", label="payment_ytd")),
        ("MongoDB, Payment cập nhật w_ytd, d_ytd", 410, 58, dict(engine="mongo", label="payment_ytd")),
        ("TiDB, Payment cập nhật w_ytd, d_ytd", 417, 45, dict(engine="tidb", label="payment_ytd"))):
    runs = pick("2.1-aws", runs="", **want)
    put("C.1.1", name, "TPS", value, runs, tps)
    put("C.1.1", name, "p99 (ms)", tail, runs, p99)

titles["C.1.3"] = "TPS theo mức tập trung ở 8 và 256 client (64 client xem Bảng 2.2.1)"
for (engine, clients), values in {("mysql", 8): (653, 656, 655, 659, 412), ("mysql", 256): (1465, 1490, 1459, 1283, 427), ("mongo", 8): (538, 539, 538, 526, 403),
                                  ("mongo", 256): (2700, 2682, 2679, 2564, 1153), ("tidb", 8): (515, 497, 510, 527, 262), ("tidb", 256): (1040, 898, 987, 836, 260)}.items():
    for (name, theta, hot), value in zip(LEVELS, values):
        put("C.1.3", f"{HE[engine]}, {clients} client, {name}", "TPS", value, cond(engine, clients, theta, hot), tps)

titles["C.3.5"] = "Vị trí bắt đầu dò slot trên MySQL"
for name, path, reject, dead in (("dò từ slot ngẫu nhiên", "slots9", 351, 11037), ("dò tăng dần từ slot 0", "ordered", 504, 0)):
    runs = runs_in(f"{CHECK}/mysql-deadlock/m-out8-{path}.json")
    put("C.3.5", f"hết hàng, 8 client, {name}", "lượt từ chối mỗi giây", reject, runs, refused)
    put("C.3.5", f"hết hàng, 8 client, {name}", "deadlock trong 60 giây đo", dead, runs, lambda r: r["server_deadlocks"])
for name, path, value in (("dò từ slot ngẫu nhiên", "slots9", 831), ("dò tăng dần từ slot 0", "ordered", 157)):
    put("C.3.5", f"còn hàng, 64 client, {name}", "đơn thành công mỗi giây", value, runs_in(f"{CHECK}/mysql-deadlock/m-in64-{path}.json"), orders)

titles["C.3.6"] = "Ổ đĩa 3.000 và 10.000 IOPS, một món, 64 client"
for engine, name, point_name, *values in (("mysql", "trừ có điều kiện", "cond", 430, 363), ("mysql", "9 slot", "slots9", 1871, 2470), ("mysql", "27 slot", "slots27", 2770, 4859),
                                          ("mongo", "trừ có điều kiện", "cond", 667, 667), ("mongo", "9 slot", "slots9", 2859, 2852), ("mongo", "27 slot", "slots27", 3951, 3967)):
    for iops, value in zip((3000, 10000), values):
        put("C.3.6", f"{HE[engine]}, {name}, {iops} IOPS", "TPS", value, runs_in(f"{CHECK}/disk-one/{engine}-{iops}/{point_name}.json"), tps)

titles["C.4.2"] = "Lần dựng cụm 2 của Bảng 2.5.1"
for name, want, value in (("tải đều", dict(theta=0.0), 1.96), ("trừ có điều kiện", dict(theta=0.9, variant="p1"), 1.29), ("3 slot", dict(slots=3), 1.72),
                          ("9 slot", dict(slots=9), 2.39), ("27 slot", dict(slots=27), 2.64)):
    small, large = (pick(f"2.3-aws/tidb{n}-build2", **want) for n in (1, 3))
    add("C.4.2", name, "TPS 3 TiKV ÷ 1 TiKV", value, mid(large, tps) / mid(small, tps), [p for _, p in small + large], 2)

titles["C.4.5"] = "Chia vCPU giữa TiDB Server và TiKV"
for name, rows in (("rf=1, trừ có điều kiện", (("1-16-3x2/1-rf1-cond", 821), ("2-8-3x4/4-rf1-cond", 889), ("3-16-3x2-do-lai/1-rf1-cond", 743))),
                   ("rf=1, 9 slot", (("1-16-3x2/2-rf1-slots9", 2361), ("2-8-3x4/3-rf1-slots9", 2073), ("3-16-3x2-do-lai/2-rf1-slots9", 1816))),
                   ("rf=3, trừ có điều kiện", (("1-16-3x2/4-rf3-cond", 540), ("2-8-3x4/1-rf3-cond", 730))),
                   ("rf=3, 9 slot", (("1-16-3x2/3-rf3-slots9", 1401), ("2-8-3x4/2-rf3-slots9", 2069)))):
    for path, value in rows:
        put("C.4.5", f"{name}, {path.split('/')[0][2:]} vCPU", "TPS", value, runs_in(f"{CHECK}/tidb-vcpu/{path}.json"), tps)

titles["C.5.1"] = "MySQL qua ba pha 20 → 24 → 20 vCPU"
for name, want, values in (("trừ có điều kiện, kho đều, θ = 0", dict(theta=0.0), (1201, 1184, 1187)), ("trừ có điều kiện, một kho, θ = 0,9", dict(theta=0.9, variant="p1"), (1234, 1228, 1224)),
                           ("3 slot", dict(slots=3), (1901, 1895, 1905)), ("9 slot", dict(slots=9), (1920, 1972, 1940)), ("27 slot", dict(slots=27), (1938, 1940, 1908))):
    for phase, value in zip(("ph1-20vcpu", "ph2-24vcpu", "ph3-20vcpu"), values):
        put("C.5.1", f"{name}, pha {phase[2]} ({phase[4:6]} vCPU)", "TPS", value, pick("2.3-aws/mysql-ctl", run_note=f"mysql-ctl-{phase}", **want), tps)

# ---- Mục 2.6, Phụ lục D (results/official/2.4-*)
titles["D.1"] = "Đổi lược đồ gốc khi đang có tải"
e1 = index("2.4-e1", "E1_INDEX.csv")
for engine, scenario, name, value, frozen in (("mysql", "add_column_instant", "ADD COLUMN INSTANT", 1420.2, 0), ("mysql", "add_column_copy", "ADD COLUMN COPY", 903.4, 21),
                                              ("mysql", "add_index_inplace", "ADD INDEX INPLACE", 1084.6, 1), ("mysql", "mdl_freeze", "phiên đọc mở 60 giây + INSTANT", 502.1, 57),
                                              ("mysql", "mdl_timeout_retry", "phiên đọc mở 60 giây + lock_wait_timeout = 3", 1276.8, 2), ("mongo", "create_index", "createIndex", 2125.5, 0),
                                              ("mongo", "create_index_long_txn", "phiên đọc mở 60 giây + createIndex", 706.1, 0), ("tidb", "add_column_online", "ADD COLUMN", 920.1, 0),
                                              ("tidb", "add_index_online", "ADD INDEX", 848.1, 0), ("tidb", "mdl_long_txn", "phiên đọc mở 60 giây + ADD COLUMN", 1042.2, 0)):
    rows = [r for r in e1 if (r["engine"], r["scenario"]) == (engine, scenario)]
    src = [f"2.4-e1/{r['run_id']}/result.json" for r in rows]
    add("D.1", f"{HE[engine]}, {name}", "TPS", value, median(float(r["meas_tps"]) for r in rows), src, 1)
    add("D.1", f"{HE[engine]}, {name}", "đóng băng lâu nhất (giây)", frozen, median(float(r["max_freeze_s"]) for r in rows), src)

PLANS = (("nền", "2.4-baseline", dict(migration_strategy="none")), ("Eager", "2.4-eager", dict(migration_strategy="eager")),
         ("Batch 5.000", "2.4-batch", dict(migration_strategy="batch", migration_batch_size=5000)),
         ("Batch 1.000", "2.4-batch", dict(migration_strategy="batch", migration_batch_size=1000)), ("Lazy", "2.4-lazy", dict(migration_strategy="lazy")))
for table, title, high, data in (
    ("D.2", "Chuyển dữ liệu cũ, 64 client, θ = 0,5, q = 25%", False, {"mysql": (1499.6, 704.9, 1104.8, 1255.2, 1069.8), "mongo": (2185.4, 2053.0, 2088.7, 2172.4, 1755.2), "tidb": (980.1, 568.5, 702.1, 895.0, 655.0)}),
    ("D.3", "Chuyển dữ liệu cũ, 128 client, θ = 0,9, q = 25%", True, {"mysql": (1890.3, 702.6, 1472.4, 1587.8, 1288.0), "mongo": (2652.3, 2425.6, 2446.3, 2478.6, 1979.6), "tidb": (1073.5, 708.6, 568.2, 710.4, 567.8)})):
    titles[table] = title
    for engine, values in data.items():
        for (name, folder, want), value in zip(PLANS, values):
            runs = pick("2.4-highload" if high else folder, runs="", engine=engine, old_order_read_pct=25.0, **want)
            put(table, f"{HE[engine]}, {name}", "TPS", value, runs, tps, 1)
titles["D.4"] = "Batch 1.000 và Lazy theo tỉ lệ đọc đơn cũ, 64 client"
for engine, q, *values in (("mysql", 5.0, 1262.0, 988.0, 1027.1), ("mysql", 50.0, 2011.8, 1553.4, 1165.4), ("mongo", 5.0, 1882.9, 1835.5, 1754.7), ("mongo", 50.0, 3044.2, 2829.7, 1788.9)):
    for (name, folder, want), value in zip((PLANS[0], PLANS[3], PLANS[4]), values):
        put("D.4", f"{HE[engine]}, q = {q:.0f}%, {name}", "TPS", value, pick(folder, runs="", engine=engine, old_order_read_pct=q, **want), tps, 1)


def show(value, digits):
    return "–" if value is None else f"{value:,.{digits}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    bad = [row for row in out if not row[-1]]
    with (OFFICIAL / "doi-chieu.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["bang", "cau_hinh", "chi_so", "so_trong_bao_cao", "tinh_lai_tu_so_goc", "khop", "file_goc"])
        for table, config, metric, reported, value, digits, sources, ok in out:
            writer.writerow([table, config, metric, reported, round(value, digits + 2), "khớp" if ok else "lệch",
                             ";".join(f"results/official/{s}" for s in sources)])
    groups = defaultdict(list)
    for row in out:
        groups[row[0]].append(row)
    pages = {"muc-2.2-2.3.md": ("Mục 2.2 và 2.3: nghẽn và tính đúng đắn", ("2.2.", "2.3.")),
             "muc-2.4.md": ("Mục 2.4: giảm nghẽn, hết hàng, tăng client", ("2.4.",)),
             "muc-2.5.md": ("Mục 2.5: thêm TiKV và sao chép", ("2.5.",)),
             "phu-luc-c.md": ("Phụ lục C: mốc nền và kiểm chứng", ("C.",)),
             "phu-luc-d.md": ("Mục 2.6 và Phụ lục D: đổi lược đồ", ("D.",))}
    folder = ROOT / "docs/doi-chieu"
    folder.mkdir(exist_ok=True)
    lines = ["# Đối chiếu số liệu báo cáo với lượt đo gốc", "",
             "Mỗi dòng trong các trang dưới đây là một con số trong báo cáo, số tính lại từ dữ liệu gốc, và link tới đúng các lượt đo đã dùng. "
             "Các trang do [`scripts/doi_chieu_bao_cao.py`](../../scripts/doi_chieu_bao_cao.py) sinh ra; bản dạng bảng tính là "
             "[`doi-chieu.csv`](../../results/official/doi-chieu.csv).", "",
             f"**Kết quả:** {len(out) - len(bad)}/{len(out)} con số khớp, thuộc {len(titles)} bảng.", "",
             "| Bảng trong báo cáo | Nội dung | Số con số | Khớp |", "| --- | --- | ---: | ---: |"]
    for page, (_, prefixes) in pages.items():
        for table, name in titles.items():
            if table.startswith(prefixes):
                rows = groups[table]
                lines.append(f"| [Bảng {table}]({page}#bảng-{table.lower().replace('.', '')}) | {name} | {len(rows)} | {sum(r[-1] for r in rows)} |")
    lines += ["", "## Cách đọc", "",
              "- Số trong báo cáo là trung vị các lần lặp, trừ các dòng đếm (số lượt, số lần giết, số đơn). TPS gồm cả New-Order và Payment.",
              "- Mỗi link mở một file JSON: cấu hình ở các trường `engine`, `variant`, `slots`, `concurrency`, `theta`, `hot_item`; kết quả ở `measurement`; "
              "ba luật tồn kho ở `validation`; TPS từng giây ở `tps_series`. File ở `improve-2026-12` và `verify-2026-12` chứa đủ các lần lặp của một điểm.",
              "- Ở `2.1-aws`, `2.2-aws`, `2.3-aws` và `2.4-*`, thư mục của mỗi lượt còn có `manifest.json` (thời điểm chạy, phiên bản DBMS, máy, cấu hình đầy đủ).",
              "- `p0` là đọc rồi ghi đè, `p1` là trừ có điều kiện, `p2` là chia slot, `p3` là chia slot kèm điều tiết.",
              "- Bảng 2.4.10 chỉ đếm lượt từ chối trong 60 giây đo; Bảng 2.4.12 và C.3.5 tính cả các yêu cầu đang chạy dở lúc hết giờ, nên cao hơn một chút.",
              "- Bảng 2.3.2b chưa gồm dòng TiDB sập máy ảo vì số liệu nằm ở nhiều đợt, có lần phải sửa PD bằng tay; xem [`db-crash`](../../results/official/db-crash/README.md).",
              "- Bảng không có ở đây xem nguồn số liệu ở mục 3 của [README](../../README.md)."]
    texts = {"README.md": lines}
    for page, (title, prefixes) in pages.items():
        texts[page] = body = [f"# {title}", "", "Cách đọc và danh sách bảng: [README](README.md)."]
        for table, name in titles.items():
            if not table.startswith(prefixes):
                continue
            body += ["", f"## Bảng {table}", "", f"{name}.", "", "| Cấu hình | Chỉ số | Báo cáo | Tính lại | Khớp | Lượt đo gốc |", "| --- | --- | ---: | ---: | :---: | --- |"]
            for _, config, metric, reported, value, digits, sources, ok in groups[table]:
                links = " ".join(f"[{i}](../../results/official/{s})" for i, s in enumerate(sources, 1))
                body.append(f"| {config} | {metric} | {show(reported, digits)} | {show(value, digits + 1)} | {'có' if ok else '**lệch**'} | {links} |")
    for page, body in texts.items():
        (folder / page).write_text("\n".join(body) + "\n", encoding="utf-8", newline="\n")
    for row in bad:
        print("LỆCH", *row[:5], row[6][:2])
    print(f"{len(out) - len(bad)}/{len(out)} con số khớp, {len(titles)} bảng")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
