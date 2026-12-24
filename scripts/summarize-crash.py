#!/usr/bin/env python3
"""Gom kết quả làm sập máy chủ cơ sở dữ liệu (scripts/fault_db_crash.py) thành một bảng.

Cột "ngừng" là khoảng dài nhất không có đơn nào thành công; cột "ổn định" là giây đầu tiên sau sự cố mà từ đó 3 giây
liền nhau đều đạt ít nhất 80% số đơn/giây trước sự cố (độ phân giải 1 giây).
"""
import json
from pathlib import Path
from statistics import median
import sys


def steady(cycle):
    floor = 0.8 * cycle["orders_per_second_before"]
    after = cycle["orders_by_second_from_minus5"][5:]
    return next((i for i in range(1, len(after) - 2) if min(after[i:i + 3]) >= floor), None)


def spread(values):
    values = [v for v in values if v is not None]
    return f"{median(values):.1f} ({min(values):.1f}–{max(values):.1f}), n={len(values)}" if values else "-"


def main(folder):
    print("| Điểm đo | Đạt/lần | Đơn mất | Payment mất | Đơn trong DB | Đơn/s trước | Dở dang: đã ghi/chưa ghi | Ngừng (s) "
          "| Ổn định (s) | Sửa PD |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for path in sorted(Path(folder).glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        rows = data["cycles"]
        groups = {"": [r for r in rows if not r.get("pd_stores_repaired")],
                  " (phải sửa PD)": [r for r in rows if r.get("pd_stores_repaired")]}
        for note, cycles in groups.items():
            if not cycles:
                continue
            total = max(r["orders_db"] for r in cycles)
            print(f"| {path.stem}{note} | {sum(r['passed'] for r in cycles)}/{len(cycles)} "
                  f"| {sum(r['orders_lost'] for r in cycles)} | {sum(r['payments_lost'] for r in cycles)} | {total} "
                  f"| {median(r['orders_per_second_before'] for r in cycles):.0f} "
                  f"| {sum(r['in_flight_committed'] for r in cycles)}/{sum(r['in_flight_not_committed'] for r in cycles)} "
                  f"| {spread([r['outage_seconds'] for r in cycles])} | {spread([steady(r) for r in cycles])} "
                  f"| {'có' if note else ''} |")
        for bad in data["invalid_cycles"]:
            print(f"| {path.stem}: chu kỳ {bad['cycle']} không đo được | {bad['error'][:80]} |")


if __name__ == "__main__":
    main(sys.argv[1])
