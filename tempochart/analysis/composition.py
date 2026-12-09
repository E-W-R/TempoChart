"""Benchmark composition for the report: chart types as sorted bars, question x answer types as a heatmap.

    uv run python -m tempochart.analysis.composition [--out docs/figures]

Counts come from the committed artifacts (artifacts/charts/*.py, artifacts/qa/*.json). Figures are drawn at ACL column width
(3.0 in) so their text prints at about the size of a caption. Writes, under --out:
    chart_types.pdf/.png   one bar per chart type, with the equal-share reference line
    qa_types.pdf/.png      question type x answer type counts, with row and column totals
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap, to_rgb

from tempochart.charts.contract import CHART_TYPES
from tempochart.config import ROOT, path
from tempochart.qa.prompts import ANSWER_TYPES, QUESTION_TYPES, chart_info, chart_modules

COLUMN_IN = 3.0  # ACL column is 7.7 cm
FONT = 8.5
INK = "#191919"
INK_2 = "#666666"
BAR = "#257de0"
# Sequential blue ramp, steps 100 -> 700.
RAMP = ("#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e")

plt.rcParams.update({
    "font.size": FONT, "font.family": "DejaVu Sans", "text.color": INK,
    "axes.labelcolor": INK, "xtick.color": INK_2, "ytick.color": INK, "pdf.fonttype": 42,
})


def ordered(counts: Counter, known: tuple[str, ...]) -> list[tuple[str, int]]:
    """Non-zero counts, largest first; ties keep the order of `known`."""
    if unknown := set(counts) - set(known):
        raise ValueError(f"unknown types: {sorted(map(str, unknown))}")
    return sorted(((k, counts[k]) for k in known if counts[k]), key=lambda kv: -kv[1])


def label(key: str) -> str:
    return key.replace("_", " ").capitalize()


def load() -> tuple[Counter, Counter]:
    """(chart types, (question type, answer type) pairs) over every chart and its questions."""
    charts, pairs = Counter(), Counter()
    for chart_id, module in chart_modules().items():
        charts[chart_info(module)["chart_type"]] += 1
        for q in json.loads((path("qa") / f"{chart_id}.json").read_text())["questions"]:
            pairs[q["question_type"], q["answer_type"]] += 1
    return charts, pairs


def chart_types_figure(charts: Counter) -> plt.Figure:
    items = ordered(charts, tuple(CHART_TYPES))
    total, n = sum(v for _, v in items), len(items)
    equal = total / n
    fig, ax = plt.subplots(figsize=(COLUMN_IN, 0.15 * n + 0.5))
    y = np.arange(n)
    ax.barh(y, [v for _, v in items], height=0.68, color=BAR, zorder=2)
    for yi, (_, v) in zip(y, items):  # count inside the bar end, so it never meets the reference line
        ax.text(v - 0.2, yi, str(v), va="center", ha="right", fontsize=FONT - 1, color="white", zorder=4)
    ax.axvline(equal, color=INK, lw=0.8, ls=(0, (3, 2)), zorder=1.5)  # behind the bars, over the grid
    ax.text(equal, -0.9, f"equal share ({equal:.1f})", ha="center", va="bottom", fontsize=FONT - 0.5, color=INK)
    ax.set_yticks(y, [label(k) for k, _ in items])
    ax.set_ylim(n - 0.5, -1.1)
    ax.set_xlim(0, max(v for _, v in items) + 0.5)
    ax.set_xlabel(f"Charts (n = {total})")
    ax.xaxis.set_major_locator(matplotlib.ticker.MultipleLocator(2))
    ax.grid(axis="x", color="#e6e6e6", lw=0.6, zorder=0)
    ax.tick_params(axis="y", length=0, pad=3)
    ax.tick_params(axis="x", length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    fig.tight_layout(pad=0.2)
    return fig


def qa_types_figure(pairs: Counter) -> plt.Figure:
    q_tot, a_tot = Counter(), Counter()
    for (q, a), v in pairs.items():
        q_tot[q] += v
        a_tot[a] += v
    rows = [k for k, _ in ordered(q_tot, QUESTION_TYPES)]
    cols = [k for k, _ in ordered(a_tot, ANSWER_TYPES)]
    m = np.array([[pairs[q, a] for a in cols] for q in rows])
    cmap = LinearSegmentedColormap.from_list("blue", RAMP)
    vmax = m.max()

    fig, ax = plt.subplots(figsize=(COLUMN_IN, 0.24 * len(rows) + 0.85))
    ax.imshow(m, cmap=cmap, vmin=0, vmax=vmax, aspect="auto")
    for i in range(len(rows)):
        for j in range(len(cols)):
            v = m[i, j]
            r, g, b = to_rgb(cmap(v / vmax))
            dark = 0.2126 * r + 0.7152 * g + 0.0722 * b < 0.45
            ax.text(j, i, str(v) if v else "–", ha="center", va="center", fontsize=FONT - 0.5,
                    color="white" if dark else (INK if v else INK_2))
    # 1.5 pt white gaps between cells
    for x in np.arange(len(cols) + 1) - 0.5:
        ax.axvline(x, color="white", lw=1.5)
    for yv in np.arange(len(rows) + 1) - 0.5:
        ax.axhline(yv, color="white", lw=1.5)
    # Marginal totals as plain text: one column right of the grid, one row below it
    tc, tr = len(cols) - 0.5 + 0.7, len(rows) - 0.5 + 0.5
    for i, q in enumerate(rows):
        ax.text(tc, i, f"{q_tot[q]:,}", ha="center", va="center", fontsize=FONT - 0.5, fontweight="bold")
    for j, a in enumerate(cols):
        ax.text(j, tr, f"{a_tot[a]:,}", ha="center", va="center", fontsize=FONT - 0.5, fontweight="bold")
    ax.text(tc, tr, f"{sum(q_tot.values()):,}", ha="center", va="center", fontsize=FONT - 0.5, fontweight="bold", color=INK_2)
    ax.text(tc - 0.1, -0.62, "Total", ha="left", va="bottom", fontsize=FONT, color=INK_2, rotation=35, rotation_mode="anchor")
    ax.text(-0.62, tr, "Total", ha="right", va="center", fontsize=FONT, color=INK_2)

    ax.set_xticks(range(len(cols)), [label(a) for a in cols], rotation=35, ha="left", rotation_mode="anchor")
    ax.xaxis.tick_top()
    ax.set_yticks(range(len(rows)), [label(q) for q in rows])
    ax.set_xlim(-0.5, tc + 0.5)
    ax.set_ylim(tr + 0.45, -0.5)
    ax.tick_params(length=0, pad=2)
    for s in ax.spines.values():
        s.set_visible(False)
    fig.tight_layout(pad=0.2)
    return fig


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, default=ROOT / "docs/figures", help="output directory")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    charts, pairs = load()
    for name, fig in (("chart_types", chart_types_figure(charts)), ("qa_types", qa_types_figure(pairs))):
        for ext in ("pdf", "png"):
            f = args.out / f"{name}.{ext}"
            fig.savefig(f, dpi=300, facecolor="white", bbox_inches="tight", pad_inches=0.02)
            print(f)


if __name__ == "__main__":
    main()
