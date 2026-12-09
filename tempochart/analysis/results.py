"""Evaluation results for the report: GPT-5.6 Luna and Muse Glimmer 30B on the three test sets.

    python -m tempochart.analysis.results [--out docs/figures] [--replicates 10000]

Reads results/scores/scores.jsonl (run tempochart.eval.score first). Test sets are named by their data period:
latest = TS1 (December 2026), post_cutoff = TS2 (April 2026), pre_cutoff = TS3 (April 2025).

Not-applicable questions count only in the figure broken down by question type (results_question_type), as in
the scorer's summary (HEADLINE_EXCLUDED); every other figure, and the dashed overall lines, leave them out.

Intervals are 95% percentile intervals from the scorer's chart-level bootstrap: each replicate redraws the 200
charts with replacement and keeps all of a drawn chart's questions. The same charts appear in all three test
sets, so for numbers pooled over the test sets a drawn chart brings its questions from all three.

Figures are drawn at ACL column width (3.0 in) unless noted; writes, under --out (each as .pdf and .png):
    results_main_bars          accuracy per model x test set as grouped bars from zero, with 95% intervals
    results_chart_type_strip   pooled accuracy per chart type as a two-row heatmap strip (full width, 6.3 in)
    results_question_type      accuracy per question type, pooled over test sets, both models on one row
    results_answer_type        as results_question_type, per answer type
    results_stability          accuracy by answer stability (how many different correct answers a question has
                               across TS1-3: 1 = the same in all three), one panel per answer type
and results/scores/figure_data.csv: every plotted number, with its interval and counts.
"""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap, to_rgb
from matplotlib.lines import Line2D

from tempochart.analysis.composition import COLUMN_IN, FONT, INK, INK_2, RAMP, label
from tempochart.charts.contract import CHART_TYPES
from tempochart.config import ROOT, load_config
from tempochart.eval.score import HEADLINE_EXCLUDED
from tempochart.qa.prompts import ANSWER_TYPES, QUESTION_TYPES

SCORES = ROOT / "results/scores/scores.jsonl"
FULL_IN = 6.3  # ACL text width
GRID = "#e6e6e6"
# Categorical slots 1 and 2 (validated: CVD dE 26.6, normal dE 35.2). The orange is under 3:1 on white,
# so every figure also tells the models apart by marker shape, legend and label, never by colour alone.
MODELS = {
    "gpt-5.6-luna-batch": {"name": "GPT-5.6 Luna", "short": "Luna", "color": "#257de0", "marker": "o"},
    "muse-glimmer-30b-batch": {"name": "Muse Glimmer 30B", "short": "Glimmer", "color": "#f47230", "marker": "D"},
}
TEST_SETS = {  # key: (short, period)
    "latest": ("TS1", "Dec 2026"),
    "post_cutoff": ("TS2", "Apr 2026"),
    "pre_cutoff": ("TS3", "Apr 2025"),
}
DIMS = {"chart_type": tuple(CHART_TYPES), "question_type": QUESTION_TYPES, "answer_type": ANSWER_TYPES}
ALL = "all"  # pooled over the test sets

plt.rcParams.update({
    "font.size": FONT, "font.family": "DejaVu Sans", "text.color": INK,
    "axes.labelcolor": INK, "xtick.color": INK_2, "ytick.color": INK, "pdf.fonttype": 42,
})


def ts_label(ts: str, sep: str = "\n") -> str:
    short, period = TEST_SETS[ts]
    return f"{short}{sep}{period}"


def load_rows() -> list[dict]:
    """Scored answers of MODELS, each with `stability`: how many different correct answers its question has across
    the three test sets (1: the same in all three, as the validator's "same answer at every test set" warning).
    None for not-applicable questions, whose answer is always "Not Applicable"."""
    rows = [r for r in map(json.loads, SCORES.open()) if r["model"] in MODELS and r["test_set"] in TEST_SETS]
    have = Counter((r["model"], r["test_set"]) for r in rows)
    if missing := [(m, ts) for m in MODELS for ts in TEST_SETS if not have[m, ts]]:
        raise SystemExit(f"no scores for {missing}; run tempochart.eval.score first")
    golds: dict[str, dict[str, str]] = defaultdict(dict)
    for r in rows:
        golds[r["qid"]][r["test_set"]] = json.dumps(r["gold"])
    for r in rows:
        g = golds[r["qid"]]
        r["stability"] = len(set(g.values())) if len(g) == len(TEST_SETS) and r["question_type"] != "not_applicable" else None
    return rows


# --- statistics -------------------------------------------------------------------------------------------------

def group_keys(r: dict) -> list[tuple]:
    """Every statistic a row counts towards. Keys: (dimension, model, test set or ALL, value).
    Not-applicable answers count only where results are broken down by question type (HEADLINE_EXCLUDED)."""
    m, ts, qt = r["model"], r["test_set"], r["question_type"]
    keys = [("question_type", m, ts, qt), ("question_type", m, ALL, qt)]
    if qt in HEADLINE_EXCLUDED:
        return keys
    keys += [("overall", m, ts, ALL), ("overall", m, ALL, ALL)]
    for dim in DIMS:
        if dim != "question_type":
            keys += [(dim, m, ts, r[dim]), (dim, m, ALL, r[dim])]
    if r["stability"]:
        keys.append(("stability", m, ALL, (r["answer_type"], r["stability"])))
    return keys


def statistics(rows: list[dict], replicates: int, seed: int, level: float = 0.95) -> dict[tuple, dict]:
    """Accuracy, n, charts and a chart-cluster bootstrap interval for every key of group_keys()."""
    charts = sorted({r["chart_id"] for r in rows})
    ci = {c: i for i, c in enumerate(charts)}
    groups: dict[tuple, list[dict]] = defaultdict(list)
    for r in rows:
        for k in group_keys(r):
            groups[k].append(r)
    keys = list(groups)
    K, N = np.zeros((len(charts), len(keys))), np.zeros((len(charts), len(keys)))
    for j, k in enumerate(keys):
        for r in groups[k]:
            K[ci[r["chart_id"]], j] += r["correct"]
            N[ci[r["chart_id"]], j] += 1
    out = {k: {"estimate": K[:, j].sum() / N[:, j].sum(), "n": int(N[:, j].sum()), "charts": int((N[:, j] > 0).sum()),
               "lo": float("nan"), "hi": float("nan")} for j, k in enumerate(keys)}
    if replicates:
        rng, c, draws = np.random.default_rng(seed), len(charts), []
        for start in range(0, replicates, 1000):
            w = rng.multinomial(c, np.full(c, 1 / c), size=min(1000, replicates - start)).astype(float)
            with np.errstate(invalid="ignore", divide="ignore"):
                draws.append((w @ K) / (w @ N))
        alpha = (1 - level) / 2
        lo, hi = np.nanquantile(np.concatenate(draws), [alpha, 1 - alpha], axis=0)
        for j, k in enumerate(keys):
            out[k]["lo"], out[k]["hi"] = float(lo[j]), float(hi[j])
    return out


def write_csv(stats: dict[tuple, dict], f: Path) -> None:
    with f.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["dimension", "model", "test_set", "value", "accuracy", "lo", "hi", "n", "charts"])
        for (dim, m, ts, v), s in sorted(stats.items(), key=lambda kv: tuple(map(str, kv[0]))):
            v = "x".join(map(str, v)) if isinstance(v, tuple) else v
            w.writerow([dim, m, ts, v, *(f"{100 * s[x]:.2f}" for x in ("estimate", "lo", "hi")), s["n"], s["charts"]])


# --- drawing helpers --------------------------------------------------------------------------------------------

def clean(ax: plt.Axes, grid: str = "y") -> None:
    for s in ax.spines.values():
        s.set_visible(False)
    if grid:
        ax.grid(axis=grid, color=GRID, lw=0.6, zorder=0)
    ax.tick_params(length=0, pad=3)


def model_legend(fig: plt.Figure, y: float = 1.0, **kw) -> None:
    handles = [Line2D([], [], color=s["color"], marker=s["marker"], ms=5, lw=1.2, mec="white", mew=0.8, label=s["name"])
               for s in MODELS.values()]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, y), ncol=len(handles), frameon=False,
               handlelength=1.6, columnspacing=1.4, borderaxespad=0, **kw)


def point(ax: plt.Axes, x: float, s: dict, model: str, horizontal: bool = False, ms: float = 5) -> None:
    """One estimate with its interval; a white ring keeps overlapping markers apart."""
    st = MODELS[model]
    e, lo, hi = 100 * s["estimate"], 100 * s["lo"], 100 * s["hi"]
    if horizontal:
        ax.plot([lo, hi], [x, x], color=st["color"], lw=1.2, solid_capstyle="round", zorder=3)
        ax.plot(e, x, st["marker"], color=st["color"], ms=ms, mec="white", mew=0.8, zorder=4)
    else:
        ax.plot([x, x], [lo, hi], color=st["color"], lw=1.2, solid_capstyle="round", zorder=3)
        ax.plot(x, e, st["marker"], color=st["color"], ms=ms, mec="white", mew=0.8, zorder=4)


def heat(ax: plt.Axes, m: np.ndarray, vmin: float, vmax: float, fmt=lambda v: f"{v:.0f}") -> None:
    """Accuracy heatmap, values in the cells, white gaps between cells; NaN cells are left blank with a dash."""
    cmap = LinearSegmentedColormap.from_list("blue", RAMP)
    ax.imshow(np.ma.masked_where(np.isnan(m), m), cmap=cmap, vmin=vmin, vmax=vmax, aspect="auto")
    for i in range(m.shape[0]):
        for j in range(m.shape[1]):
            v = m[i, j]
            if np.isnan(v):
                ax.text(j, i, "–", ha="center", va="center", fontsize=FONT - 1, color=INK_2)
                continue
            r, g, b = to_rgb(cmap((v - vmin) / (vmax - vmin)))
            dark = 0.2126 * r + 0.7152 * g + 0.0722 * b < 0.45
            ax.text(j, i, fmt(v), ha="center", va="center", fontsize=FONT - 1, color="white" if dark else INK)
    for x in np.arange(m.shape[1] + 1) - 0.5:
        ax.axvline(x, color="white", lw=1.5)
    for y in np.arange(m.shape[0] + 1) - 0.5:
        ax.axhline(y, color="white", lw=1.5)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0, pad=2)


def scale(values) -> tuple[float, float]:
    """Colour range for accuracies: from the 10 below the lowest value to 100."""
    lo = np.nanmin(np.asarray(values, dtype=float))
    return float(np.floor(lo / 10) * 10), 100.0


def order(stats: dict, dim: str) -> list[str]:
    """Values of a dimension, best first by the two models' mean accuracy pooled over the test sets."""
    vals = [v for v in DIMS[dim] if all((dim, m, ALL, v) in stats for m in MODELS)]
    return sorted(vals, key=lambda v: -np.mean([stats[dim, m, ALL, v]["estimate"] for m in MODELS]))


# --- figures ----------------------------------------------------------------------------------------------------

def main_bars_figure(stats: dict) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(COLUMN_IN, 2.1))
    width, gap = 0.36, 0.03
    for i, m in enumerate(MODELS):
        st = MODELS[m]
        xs = np.arange(len(TEST_SETS)) + (i - 0.5) * (width + gap)
        ss = [stats["overall", m, ts, ALL] for ts in TEST_SETS]
        e = np.array([100 * s["estimate"] for s in ss])
        err = np.array([[100 * (s["estimate"] - s["lo"]) for s in ss], [100 * (s["hi"] - s["estimate"]) for s in ss]])
        ax.bar(xs, e, width, color=st["color"], zorder=2, label=st["name"])
        ax.errorbar(xs, e, yerr=err, fmt="none", ecolor=INK, elinewidth=0.9, capsize=0, zorder=3)
        for x, v, s in zip(xs, e, ss):
            ax.text(x, 100 * s["hi"] + 1.5, f"{v:.1f}", ha="center", va="bottom", fontsize=FONT - 1.5)
    ax.set_xticks(range(len(TEST_SETS)), [ts_label(ts) for ts in TEST_SETS])
    ax.set_ylim(0, 100)
    ax.set_ylabel("Accuracy (%)")
    clean(ax, "y")
    fig.tight_layout(pad=0.2, rect=(0, 0, 1, 0.9))
    handles = [plt.Rectangle((0, 0), 1, 1, color=s["color"], label=s["name"]) for s in MODELS.values()]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.9), ncol=2, frameon=False, borderaxespad=0,
               handlelength=1.0, columnspacing=1.4)
    return fig


def dumbbell_figure(stats: dict, dim: str, columns: int = 1) -> plt.Figure:
    """One row per value of `dim`, pooled over test sets; both models' dots and intervals, joined by a grey line.
    Dashed lines mark each model's overall accuracy. columns > 1 wraps the rows into that many panels at full text
    width, on a shared accuracy axis."""
    vals = order(stats, dim)
    per = -(-len(vals) // columns)
    chunks = [vals[i:i + per] for i in range(0, len(vals), per)]
    width = COLUMN_IN if columns == 1 else FULL_IN
    fig, axes = plt.subplots(1, len(chunks), figsize=(width, 0.2 * per + 0.75), squeeze=False)
    lo = min(100 * stats[dim, m, ALL, v]["lo"] for m in MODELS for v in vals)
    off = 0.16 if per > 6 else 0.12
    for ax, chunk in zip(axes[0], chunks):
        for y, v in enumerate(chunk):
            es = [100 * stats[dim, m, ALL, v]["estimate"] for m in MODELS]
            ax.plot([min(es), max(es)], [y, y], color="#dcdcdc", lw=1.6, solid_capstyle="round", zorder=2)
            for i, m in enumerate(MODELS):
                point(ax, y + (i - 0.5) * 2 * off, stats[dim, m, ALL, v], m, horizontal=True, ms=4.5)
        for m, st in MODELS.items():
            ax.axvline(100 * stats["overall", m, ALL, ALL]["estimate"], color=st["color"], lw=0.8, ls=(0, (3, 2)),
                       zorder=1)
        ax.set_yticks(range(len(chunk)), [label(v) for v in chunk])
        ax.set_ylim(per - 0.5, -0.6)
        ax.set_xlim(max(0, np.floor(lo / 10) * 10), 100)
        clean(ax, "x")
        ax.set_xlabel("Accuracy (%), all three test sets")
    fig.tight_layout(pad=0.2, w_pad=1.5, rect=(0, 0, 1, 1 - 0.3 / fig.get_figheight()))
    model_legend(fig, 1 - 0.3 / fig.get_figheight())
    return fig


def strip_figure(stats: dict, dim: str) -> plt.Figure:
    """Pooled accuracy as a heatmap strip at full text width: one row per model, one column per value of `dim`
    (best first)."""
    vals = order(stats, dim)
    mat = np.array([[100 * stats[dim, m, ALL, v]["estimate"] for v in vals] for m in MODELS])
    fig, ax = plt.subplots(figsize=(FULL_IN, 0.28 * len(MODELS) + 0.95))
    heat(ax, mat, *scale(mat))
    for t in ax.texts:
        t.set_fontsize(FONT - 1.5)
    ax.set_xticks(range(len(vals)), [label(v) for v in vals], rotation=40, ha="right", rotation_mode="anchor",
                  fontsize=FONT - 0.5)
    ax.set_yticks(range(len(MODELS)), [s["name"] for s in MODELS.values()])
    ax.set_ylim(len(MODELS) - 0.5, -0.5)
    fig.tight_layout(pad=0.2)
    return fig


def stability_figure(stats: dict) -> plt.Figure:
    """Accuracy against answer stability, pooled over test sets: one panel per answer type, because the levels
    differ in their answer-type mix (most questions whose answer differs at all three test sets are numeric).
    Binary questions have two possible answers, so at most 2 different ones."""
    fig, axes = plt.subplots(2, 2, figsize=(COLUMN_IN, 3.7), sharey=True)
    lo = 100
    for ax, at in zip(axes.flat, ANSWER_TYPES):
        levels = sorted(v[1] for (d, m, _, v) in stats if d == "stability" and m == next(iter(MODELS)) and v[0] == at)
        for i, m in enumerate(MODELS):
            ss = [stats["stability", m, ALL, (at, lv)] for lv in levels]
            xs = np.arange(len(levels)) + (i - 0.5) * 0.24
            ax.plot(xs, [100 * s["estimate"] for s in ss], color=MODELS[m]["color"], lw=0.8, alpha=0.6, zorder=2)
            for x, s in zip(xs, ss):
                point(ax, x, s, m)
                lo = min(lo, 100 * s["lo"])
        n = [stats["stability", next(iter(MODELS)), ALL, (at, lv)]["n"] // len(TEST_SETS) for lv in levels]
        ax.set_xticks(range(len(levels)), [f"{lv}\n({k})" for lv, k in zip(levels, n)], fontsize=FONT - 1)
        ax.set_xlim(-0.5, 2.5)
        ax.set_title(label(at), fontsize=FONT, fontweight="bold", loc="left", pad=3)
        clean(ax, "y")
    axes[0, 0].set_ylim(np.floor(lo / 10) * 10, 100)
    for ax in axes[:, 0]:
        ax.set_ylabel("Accuracy (%)")
    fig.supxlabel("Different correct answers across TS1–TS3 (questions)", fontsize=FONT, y=0.0)
    fig.tight_layout(pad=0.2, h_pad=0.8, w_pad=0.6, rect=(0, 0.03, 1, 0.93))
    model_legend(fig, 0.93)
    return fig


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, default=ROOT / "docs/figures", help="output directory")
    ap.add_argument("--replicates", type=int, default=10_000, help="bootstrap replicates (0: no intervals)")
    args = ap.parse_args()
    rows = load_rows()
    stats = statistics(rows, args.replicates, int(load_config()["seed"]))
    write_csv(stats, ROOT / "results/scores/figure_data.csv")
    figures = {
        "results_main_bars": main_bars_figure(stats),
        "results_chart_type_strip": strip_figure(stats, "chart_type"),
        "results_question_type": dumbbell_figure(stats, "question_type"),
        "results_answer_type": dumbbell_figure(stats, "answer_type"),
        "results_stability": stability_figure(stats),
    }
    args.out.mkdir(parents=True, exist_ok=True)
    for name, fig in figures.items():
        for ext in ("pdf", "png"):
            f = args.out / f"{name}.{ext}"
            fig.savefig(f, dpi=300, facecolor="white", bbox_inches="tight", pad_inches=0.02)
        print(args.out / f"{name}.pdf")
        plt.close(fig)


if __name__ == "__main__":
    main()
