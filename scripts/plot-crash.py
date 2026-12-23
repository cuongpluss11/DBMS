"""Hình C.2: số lần giết tiến trình và số đơn trùng, số liệu chép từ Bảng 2.3.2 của báo cáo (đều đo trên AWS).

    python scripts/plot-crash.py   ->   docs/figures/2.3/fig_c2_crash.png
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "docs" / "figures" / "2.3" / "fig_c2_crash.png"

MODES = ["Thường,\ncó hết hàng", "Thường,\nnhiều đơn", "Đối chứng âm"]
# (trúng cửa sổ "đã commit, chưa ack", chết trước commit, đơn trùng)
DATA = {
    "TiDB": [(76, 16, 0), (95, 33, 0), (107, 22, 51)],
    "MySQL": [(31, 0, 0), (31, 2, 0), (30, 2, 12)],
    "MongoDB": [(29, 16, 0), (31, 22, 0), (32, 23, 13)],
}

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.grid": True, "grid.alpha": 0.3})


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 3, figsize=(13, 6.6), sharex=True, sharey="row",
                             gridspec_kw={"height_ratios": [1.5, 1]})
    xs = range(len(MODES))
    for col, (engine, rows) in enumerate(DATA.items()):
        window, before, duplicates = zip(*rows)
        top, bottom = axes[0, col], axes[1, col]
        top.bar(xs, window, color="#1f77b4", label='Trúng cửa sổ "đã commit, chưa ack"')
        top.bar(xs, before, bottom=window, color="#aec7e8", label="Chết trước commit")
        for x, (w, b) in enumerate(zip(window, before)):
            top.text(x, w + b + 2, str(w + b), ha="center", va="bottom", fontsize=9)
        top.set_title(engine, fontweight="bold")
        bars = bottom.bar(xs, duplicates, color="#d62728")
        bottom.bar_label(bars, padding=2, fontsize=9)
        bottom.set_xticks(xs, MODES, fontsize=9)
    axes[0, 0].set_ylabel("Số lần giết có yêu cầu dở dang")
    axes[1, 0].set_ylabel("Số đơn trùng")
    axes[0, 0].set_ylim(0, 150)
    axes[1, 0].set_ylim(0, 62)
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=2, frameon=False)
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    fig.savefig(OUT, dpi=300, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
