"""Gom số liệu đợt bổ sung 12/2026 (mục 2.4.5, 2.4.6 và TiDB ở Bảng 2.2.2) từ `results/` vào
`results/official/improve-2026-12/` để truy được từng bảng về lượt đo gốc.

Giữ nguyên nội dung run.json của từng điểm (mỗi file có đủ các lần lặp và chuỗi TPS theo giây), thêm summary.csv
một dòng mỗi lượt. Bỏ lượt thử một lần (`*-probe-*`), log và dữ liệu nạp.

    python scripts/collect-improve.py
"""
from __future__ import annotations

import csv
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
OUT = RESULTS / "official" / "improve-2026-12"
PATTERNS = ("improve-s-*", "improve-q*", "improve-t2-tidb", "improve-w-*", "scale-c-*", "scale-cs-*", "scale-q-tidb",
            "one-c-*", "disk-w-mysql-*", "probe-p-*")
FIELDS = ("dot_do", "diem", "lan_lap", "he", "bien_the", "slot", "client", "theta", "mot_mon", "tai_dat", "chan_som",
          "gop_slot", "cach_do_slot", "tps", "don_thanh_cong_moi_giay", "tu_choi_moi_giay", "p95_ms", "p99_ms", "abort_pct",
          "deadlock_may_chu", "cho_khoa_ms", "cpu_may_tai_pct", "canh_bao", "kiem_tra")


README = """# Số liệu đợt bổ sung 12/2026

Đo trên AWS từ ngày 21 đến 23/12/2026, ngân sách 24 vCPU / 60 GiB mỗi hệ như Bảng 2.1.3 của báo cáo. Toàn bộ 668 lượt đều VALID.

- `<đợt đo>/<điểm>.json`: nội dung gốc của từng điểm, đủ các lần lặp và chuỗi TPS theo giây.
- `summary.csv`: một dòng mỗi lượt. Báo cáo lấy trung vị các lần lặp.
- `disk-w-mysql-*/iostat.txt`: iostat của máy MySQL, gồm cả lúc đặt lại dữ liệu giữa các lượt.
- `fault-injection/`: giết tiến trình ứng dụng trên MySQL và MongoDB. Hai file `*-idem-off` là đối chứng âm (tắt chống trùng
  đơn) nên INVALID là kết quả mong đợi; không tính vào 668 lượt ở trên.

Tạo lại thư mục này từ `results/` bằng `python scripts/collect-improve.py`.

| Bảng trong báo cáo | Thư mục |
| --- | --- |
| 2.2.2 (TiDB, thời gian RPC khóa bi quan) | `improve-t2-tidb` |
| 2.3.2a (giết tiến trình, MySQL và MongoDB) | `fault-injection` |
| 2.4.6 (hết hàng, 8 client) | `improve-s-*` |
| 2.4.7 (điều tiết, tải vòng mở) | `improve-q-mysql`, `improve-qm-mongo` (nhóm `matrix-q`), `improve-q2-tidb`; lần dựng cụm đầu của TiDB: `improve-q-tidb`; 5 lần lặp: `scale-q-tidb` |
| 2.4.8 (tồn nhỏ, 10 kho) | `improve-w-*` |
| 2.4.5 (đối chứng ổ đĩa 3.000 và 10.000 IOPS) | `disk-w-mysql-*` |
| 2.4.9 (tăng client, θ = 0,9) | `scale-c-*` |
| 2.4.10 (tăng client, hết hàng) | `scale-cs-*` |
| 2.4.11 (tăng client, một món) | `one-c-*` |
| 2.4.12 (dò slot không khóa, `slot_probe` = `peek`) | `probe-p-*` |
| MongoDB nhúng còn giữ giao dịch (mức tăng khoảng 16%) | `improve-qm-mongo` (nhóm `matrix-m`) |

## Lưu ý khi đọc

- `tps` gồm cả Payment. Khi có nhiều đơn bị hủy, dùng `don_thanh_cong_moi_giay`.
- `canh_bao` có `loadgen_cpu_*` là lượt mà máy tạo tải dùng từ 80% CPU trở lên, nên thông lượng chỉ là cận dưới.
- Trừ `probe-p-*`, các lượt có gộp slot kèm chặn sớm dùng mã trước khi `merge_slots` xóa ghi nhớ hết hàng, nên có thể từ chối oan tối đa 1 giây.
- Bảng 2.4.12 lấy lượt từ chối từ `out_of_stock_all` và số deadlock từ `error_counts` trong file JSON; `deadlock_may_chu` chỉ có ở MySQL.
- Từ `scale-*` trở đi, bộ điều tiết giãn dần khoảng chờ (0,5 đến 20 ms), nên không so trực tiếp với `improve-q*`.
"""


def runs(node):
    if isinstance(node, dict):
        if "loadgen_cpu_pct" in node and "measurement" in node:
            yield node
        else:
            for value in node.values():
                yield from runs(value)
    elif isinstance(node, list):
        for value in node:
            yield from runs(value)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    if OUT.exists():
        shutil.rmtree(OUT)  # thư mục chỉ chứa file do script này sinh ra
    OUT.mkdir(parents=True)
    rows = []
    for folder in sorted({p for pattern in PATTERNS for p in RESULTS.glob(pattern) if p.is_dir()}):
        # Chỉ lấy điểm nằm ngay trong đợt đo hoặc trong matrix-*: improve-s-mysql còn kèm một bản sao results/ của máy tải.
        sources = [p for pattern in ("run.json", "point-*/run.json", "matrix-*/point-*/run.json")
                   for p in folder.glob(pattern)]
        for source in sorted(sources):
            group = source.parent.parent.name if source.parent.parent.name.startswith("matrix-") else ""
            name = "run" if source.parent == folder else source.parent.name
            target = OUT / folder.name / (f"{group}__{name}.json" if group else f"{name}.json")
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
            for run in runs(json.loads(source.read_text(encoding="utf-8"))):
                m = run["measurement"]
                rows.append((folder.name, target.stem, run["repetition"], run["engine"], run["variant"], run["slots"],
                             run["concurrency"], run["theta"], run["hot_item"], run.get("arrival_rate"),
                             run.get("early_exit"), run.get("merge_slots"), run.get("slot_probe"), round(m["tps"], 1),
                             round(m["new_order_success"] / m["seconds"], 1),
                             round(m["failure_counts"].get("out_of_stock", 0) / m["seconds"], 1),
                             round(m["p95_ms"], 1) if m["p95_ms"] is not None else None,
                             round(m["p99_ms"], 1) if m["p99_ms"] is not None else None, round(m["abort_pct"], 2),
                             run.get("server_deadlocks"), run.get("lock_wait_ms"), round(run["loadgen_cpu_pct"], 1),
                             " ".join(run.get("resource_warnings") or []),
                             (run.get("validation") or {}).get("status")))
        if (folder / "iostat.txt").exists():
            shutil.copyfile(folder / "iostat.txt", OUT / folder.name / "iostat.txt")
    for source in sorted(RESULTS.glob("improve-fault-*/*.json")):
        target = OUT / "fault-injection" / f"{source.parent.name.removeprefix('improve-fault-')}.json"
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    with (OUT / "summary.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(FIELDS)
        writer.writerows(rows)
    (OUT / "README.md").write_text(README, encoding="utf-8", newline="\n")
    bad = sum(row[-1] != "VALID" for row in rows)
    print(f"{len(rows)} lượt, {bad} lượt không VALID, ghi vào {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
