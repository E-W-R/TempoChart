"""Prompt construction for Q/A generation (qa.gen).

One request per chart: the system prompt (identical for every chart, cacheable) plus a per-chart
message with the table schema, the chart module (without its harness header) and the question plan.

The plan fixes each chart's question types so the benchmark has roughly equal numbers of each.
`trend` needs a time axis, so latest-period and window charts get none; to keep trend at its share,
some time-axis charts get two, and charts of two periods get one if that isn't enough. Charts that
already have questions keep the plan they were written to (`fixed`), and charts without any balance the total.
Every other slot is filled greedily with the type used least so far (ties broken by a seeded per-chart order),
and each chart's slot order is shuffled.

Charts of the special types (charts.contract.SPECIAL_TYPES) also get notes on asking about their type
(templates/types/).
"""

from __future__ import annotations

import ast
import json
import random
from collections import Counter
from pathlib import Path
from string import Template

from tempochart.charts.contract import SPECIAL_TYPES, module_constants
from tempochart.config import load_config, path
from tempochart.schema import load_schema, render_schema_text

TEMPLATES = Path(__file__).with_name("templates")

QUESTION_TYPES = (
    "comparison", "ratio", "rank", "trend", "range",
    "extreme_of_calculation", "conditional", "either_or", "negated", "not_applicable",
)
TIME_AXIS_ONLY = frozenset({"trend"})
ANSWER_TYPES = ("binary", "multiple_choice", "numeric", "categorical")


def _template(name: str) -> Template:
    return Template((TEMPLATES / name).read_text())


# ----------------------------------------------------------------------------- charts


def chart_modules(charts_dir: Path | None = None) -> dict[str, Path]:
    d = charts_dir or path("charts")
    return {p.stem: p for p in sorted(d.glob("*_*.py"))}


def chart_info(p: Path) -> dict:
    src = p.read_text()
    const = module_constants(ast.parse(src))
    header, _, body = src.partition("\nSTYLE = ")
    body = body.split("\n", 1)[1] if body else src
    idea = next((ln[len("# Idea: "):] for ln in header.splitlines() if ln.startswith("# Idea: ")), "")
    return {
        "chart_id": p.stem,
        "table_id": const["TABLE_ID"],
        "library": const["LIBRARY"],
        "chart_type": const.get("CHART_TYPE"),
        "time_mode": const.get("TIME_MODE"),
        "idea": idea.strip(),
        "code": body.strip(),  # the model's code, without the harness header
    }


# ----------------------------------------------------------------------------- plan


def plan_questions(time_modes: dict[str, str], n: int | None = None, max_per_type: int | None = None,
                   seed: int | None = None, fixed: dict[str, list[str]] | None = None) -> dict[str, list[str]]:
    """chart_id -> its n question types (in asking order), balanced over all charts (`fixed` plans included)."""
    cfg = load_config()
    n = n or int(cfg["qa"]["questions_per_chart"])
    max_per_type = max_per_type or int(cfg["qa"]["max_per_type"])
    seed = cfg["seed"] if seed is None else seed
    fixed = {c: p for c, p in (fixed or {}).items() if c in time_modes}
    ids = sorted(set(time_modes) - set(fixed))
    counts: Counter = Counter(t for p in fixed.values() for t in p)
    time_ids = [c for c in ids if time_modes[c] == "time_axis"]
    two_ids = [c for c in ids if time_modes[c] == "two_period"]
    target = len(time_modes) * n / len(QUESTION_TYPES) - counts["trend"]
    extra = min(max(0, round(target) - len(time_ids)), len(time_ids) * (max_per_type - 1))
    double = set(random.Random(f"{seed}-qa-trend").sample(time_ids, min(extra, len(time_ids))))
    short = max(0, round(target) - len(time_ids) - len(double))
    two = set(random.Random(f"{seed}-qa-trend-two").sample(two_ids, min(short, len(two_ids))))
    others = [t for t in QUESTION_TYPES if t not in TIME_AXIS_ONLY]
    plans = dict(fixed)
    for cid in ids:
        rng = random.Random(f"{seed}-qa-plan-{cid}")
        k = (2 if cid in double else 1) if time_modes[cid] == "time_axis" else int(cid in two)
        slots = ["trend"] * k
        order = others[:]
        rng.shuffle(order)
        while len(slots) < n:
            have = Counter(slots)
            pool = [t for t in order if have[t] < max_per_type] or order
            pool.sort(key=lambda t: (have[t], counts[t]))  # stable: ties keep the seeded order
            slots.append(pool[0])
        counts.update(slots)
        rng.shuffle(slots)
        plans[cid] = slots
    return {c: plans[c] for c in sorted(plans)}


def saved_plans(chart_ids) -> dict[str, list[str]]:
    """The plans that existing questions were written to (artifacts/qa/<chart_id>.json)."""
    files = {c: path("qa") / f"{c}.json" for c in chart_ids}
    return {c: json.loads(p.read_text())["plan"] for c, p in files.items() if p.exists()}


def current_plan() -> dict[str, list[str]]:
    infos = {cid: chart_info(p) for cid, p in chart_modules().items()}
    return plan_questions({cid: i["time_mode"] for cid, i in infos.items()}, fixed=saved_plans(infos))


# ----------------------------------------------------------------------------- prompts


def system_prompt() -> str:
    return _template("system.md").substitute(n_questions=load_config()["qa"]["questions_per_chart"])


def type_notes(chart_type: str, time_mode: str) -> str:
    """Notes on asking about a special chart type (and its time mode); empty for the common types."""
    if chart_type not in SPECIAL_TYPES:
        return ""
    files = [TEMPLATES / "types" / f"{name}.md" for name in (f"_{time_mode}", chart_type, "_common")]
    notes = [f.read_text().strip() for f in files if f.exists()]
    return f"## Asking about this chart type ({chart_type})\n\n" + "\n".join(notes) + "\n\n"


def chart_prompt(info: dict, plan: list[str]) -> str:
    return _template("chart.md").substitute(
        schema=render_schema_text(load_schema(info["table_id"])["schema"]),
        chart_id=info["chart_id"],
        chart_type=info["chart_type"],
        time_mode=info["time_mode"],
        library=info["library"],
        idea=info["idea"] or "(none)",
        code=info["code"],
        type_notes=type_notes(info["chart_type"], info["time_mode"]),
        n_questions=len(plan),
        plan="\n".join(f"{i}. {t}" for i, t in enumerate(plan, 1)),
    )
