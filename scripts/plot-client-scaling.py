"""Biểu đồ mở rộng số client (256 đến 4.096), cùng kiểu với scripts/plot-2.4.py
(không gắn tiêu đề trên đỉnh ảnh để đặt tên hình dưới ảnh trong báo cáo).

Đọc `results/scale-{c,c4096,cs}-{mysql,mongo,tidb}/point-*/run.json`; hệ nào chưa có số thì bỏ qua,
nên đo xong thêm hệ nào chỉ cần chạy lại.

    python scripts/plot-client-scaling.py
Đầu ra (docs/figures/scale/):
    scale_tps.png       thông lượng theo số client (còn hàng)
    scale_p95.png       độ trễ p95 theo số client (còn hàng)
    scale_soldout.png   lượt từ chối/giây theo số client (hết hàng)
    scale_one_orders.png  số đơn thành công/giây ở chế độ một món (còn hàng), đọc results/one-c-*;
                        không dùng TPS vì khi New-Order bị hủy nhiều, TPS chủ yếu là Payment
    scale_one_p95.png   độ trễ p95 theo số client ở chế độ một món
    scale.csv           trung vị, min, max từng điểm để đối chiếu
"""
from __future__ import annotations

import csv
import json
import statistics
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker as ticker  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
OFFICIAL_IMPROVE = RESULTS / "official" / "improve-2026-12"
OUT_DIR = ROOT / "docs" / "figures" / "scale"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.titlesize": 10.5, "axes.labelsize": 10,
    "legend.fontsize": 9, "axes.grid": True, "grid.alpha": 0.3, "figure.dpi": 150,
})

ENGINES = [("mysql", "MySQL 8.4.8 (InnoDB)"), ("mongo", "MongoDB 8.0.20 (WiredTiger)"), ("tidb", "TiDB v8.5.7 (3 TiKV)")]
# hậu tố tên điểm -> (nhãn, màu, marker, nét)
STOCK = {
    "cond": ("Trừ có điều kiện (P1)", "#7f7f7f", "s", ":"),
    "slots9": ("9 slot (P2)", "#1f77b4", "o", "-"),
    "p3": ("9 slot + điều tiết (P3)", "#ff7f0e", "^", "--"),
    "p3-gentle": ("P3 bản nhẹ", "#2ca02c", "D", "-."),
}
SOLD_OUT = {
    "cond": ("Trừ có điều kiện (P1)", "#7f7f7f", "s", ":"),
    "slots9": ("9 slot (P2)", "#1f77b4", "o", "-"),
    "slots9-both": ("P2 + chặn sớm, gộp slot", "#d62728", "^", "--"),
}


def records(node):
    if isinstance(node, dict):
        if "loadgen_cpu_pct" in node:
            yield node
        else:
            for value in node.values():
                yield from records(value)
    elif isinstance(node, list):
        for value in node:
            yield from records(value)


def load(tiers: tuple[str, ...], engine: str) -> dict[str, dict[int, list[dict]]]:
    """{hậu tố: {số client: [các lượt VALID]}}."""
    out: dict[str, dict[int, list[dict]]] = {}
    for tier in tiers:
        folder = f"one-c-{engine}" if tier == "one" else f"scale-{tier}-{engine}"
        paths = sorted((RESULTS / folder).glob("point-*/run.json"))
        if not paths:
            paths = sorted((OFFICIAL_IMPROVE / folder).glob("point-*.json"))
        for path in paths:
            # tên thư mục/tệp: point-NN-c256-slots9 hoặc point-NN-cs512-slots9-both
            point_name = path.parent.name if path.name == "run.json" else path.stem
            _, _, level, suffix = point_name.split("-", 3)
            clients = int(level.lstrip("cs"))
            runs = [r for r in records(json.loads(path.read_text(encoding="utf-8")))
                    if (r.get("validation") or {}).get("status") == "VALID"]
            if runs:
                out.setdefault(suffix, {})[clients] = runs
    return out


def tps(run: dict) -> float:
    return run["measurement"]["tps"]


def p95(run: dict) -> float:
    return run["measurement"]["p95_ms"] / 1000


def orders(run: dict) -> float:
    return run["measurement"]["new_order_success"] / run["measurement"]["seconds"]


def rejects(run: dict) -> float:
    return run["measurement"]["failure_counts"]["out_of_stock"] / run["measurement"]["seconds"]


def vn_fmt(value: float, _pos: int) -> str:
    if abs(value - round(value)) < 1e-9:
        return f"{int(round(value)):,}".replace(",", ".")
    return f"{value:.2f}".rstrip("0").rstrip(".").replace(".", ",")


def plot(name: str, tiers: tuple[str, ...], styles: dict, metric, ylabel: str, table: list) -> None:
    data = [(engine, title, load(tiers, engine)) for engine, title in ENGINES]
    data = [d for d in data if d[2]]
    if not data:
        return
    fig, axes = plt.subplots(1, len(data), figsize=(max(7.5, 3.2 * len(data)), 3.2), squeeze=False)
    for ax, (engine, title, points) in zip(axes[0], data):
        levels = sorted({c for series in points.values() for c in series})
        for suffix, (label, color, marker, line) in styles.items():
            series = points.get(suffix, {})
            xs = [c for c in levels if c in series]
            if not xs:
                continue
            values = [[metric(r) for r in series[c]] for c in xs]
            med = [statistics.median(v) for v in values]
            err = [[m - min(v) for m, v in zip(med, values)], [max(v) - m for m, v in zip(med, values)]]
            ax.errorbar([levels.index(c) for c in xs], med, yerr=err, label=label, color=color, marker=marker,
                        linestyle=line, linewidth=2, capsize=3)
            table += [[name, engine, suffix, c, m, min(v), max(v), len(v)] for c, m, v in zip(xs, med, values)]
        ax.set_xticks(range(len(levels)), [f"{c:,}".replace(",", ".") for c in levels])
        ax.yaxis.set_major_formatter(ticker.FuncFormatter(vn_fmt))
        ax.set_xlabel("Số client")
        if ax is axes[0][0]:
            ax.set_ylabel(ylabel)
        ax.set_ylim(bottom=0)
        ax.set_title(title.split(" (")[0], fontweight="bold")
        ax.margins(x=0.08)
    handles, labels = axes[0][0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=2 if len(data) == 1 else 4, frameon=False, handletextpad=0.4, columnspacing=1.0)
    fig.tight_layout(rect=(0, 0.11, 1, 1), w_pad=0.6)
    fig.savefig(OUT_DIR / f"{name}.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    table: list = []
    plot("scale_tps", ("c", "c4096"), STOCK, tps, "Thông lượng (TPS)", table)
    plot("scale_p95", ("c", "c4096"), STOCK, p95, "Độ trễ p95 (giây)", table)
    plot("scale_soldout", ("cs",), SOLD_OUT, rejects, "Lượt từ chối mỗi giây", table)
    plot("scale_one_orders", ("one",), STOCK, orders, "Đơn thành công mỗi giây", table)
    plot("scale_one_p95", ("one",), STOCK, p95, "Độ trễ p95 (giây)", table)
    with (OUT_DIR / "scale.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["hinh", "he", "cau_hinh", "client", "trung_vi", "min", "max", "n"])
        writer.writerows(table)
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"Đã ghi hình và CSV vào {OUT_DIR.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
