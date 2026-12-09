"""Plan of the 200 charts: eight per table, split between table charts and planned charts.

Table charts (<table>_1.._4) take the common types, chosen by the model in one request per table
(`charts.gen tables`). Planned charts (<table>_5.._9) take the 15 special types, assigned here, and are written one
per request (`charts.gen charts`). Most tables have four of each; the tables in FIVE_PLANNED have three table charts
and five planned charts.

Types are assigned by a small integer program: each planned chart gets one special type its table can support
(VIABLE), a table gets a type at most once, type totals equal TARGETS, and no library carries too much of a type.
Libraries rotate over each table's charts, so all four are used in equal proportion.

`build()` is deterministic; `charts.gen plan` writes it to artifacts/charts/plan.json, which everything else reads.
"""

from __future__ import annotations

import json
import random
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

from tempochart.charts.contract import LIBRARIES, LOOK_IDEAS, SPECIAL_TYPES
from tempochart.charts.prompts import Slot, plan_slots
from tempochart.config import load_config, path, table_ids


@dataclass(frozen=True)
class PlannedSlot(Slot):
    chart_type: str = ""
    time_mode: str = ""
    map_kind: str | None = None


def plan_path() -> Path:
    return path("charts") / "plan.json"


def load_plan() -> list[PlannedSlot]:
    """The planned charts, from artifacts/charts/plan.json."""
    plan = json.loads(plan_path().read_text())
    slots = [
        PlannedSlot(chart_id=s["chart_id"], table_id=s["table_id"], slot=int(s["chart_id"].split("_")[1]), library=s["library"],
                    style=s["style"], look_ideas=tuple(s["look_ideas"]), chart_type=s["chart_type"], time_mode=s["time_mode"],
                    map_kind=s.get("map_kind"))
        for s in plan["charts"]
    ]
    return slots


def table_slots(table_id: str) -> list[Slot]:
    """The table charts of a table: one per library, without the slot its fifth planned chart takes."""
    return [s for s in plan_slots(table_id) if s.slot != FIVE_PLANNED.get(table_id)]


TARGETS = {
    "map": 8, "funnel": 5, "candlestick": 4,
    "waterfall": 9, "histogram": 9, "dumbbell": 9, "combo": 8, "box": 9, "bubble": 9,
    "diverging_bar": 9, "bump": 9, "radar": 8, "rose": 8, "treemap": 8, "ridgeline": 8,
}
# Tables with three table charts and five planned charts, and the table slot that the fifth planned chart
# (<table>_9) takes: the table request leaves that slot out, and <table>_9 gets its library.
FIVE_PLANNED = {
    "10100127": 4, "10100132": 4, "14100017": 1, "14100021": 3, "14100058": 1, "14100065": 3, "14100223": 1,
    "14100471": 3, "16100011": 1, "18100001": 4, "18100004": 1, "18100205": 1, "18100245": 2, "18100266": 3,
    "20100056": 4, "23100312": 4, "24100050": 3, "25100015": 4, "33100163": 1, "36100639": 1,
}
LIB_EXCLUDED = {("radar", "altair")}  # Vega-Lite has no polar axes
MAX_TYPE_LIB = 3

ALL = set(table_ids())
VIABLE: dict[str, set[str]] = {
    # every province has a value for at least one measure, in every test set
    "map": {"14100017", "14100021", "14100036", "14100065", "14100223", "14100471", "18100004", "18100205", "18100245",
            "20100056", "25100015"},
    # nested stages within one dimension
    "funnel": {"14100017", "14100021", "14100471", "10100108", "24100050", "36100639"},
    # market-like series that move every month
    "candlestick": {"33100163", "18100001", "10100132", "18100266"},
    # additive components, or one volatile series whose monthly changes can be bridged
    "waterfall": {"10100108", "10100127", "14100017", "14100058", "14100125", "16100011", "20100085", "20100056", "23100312",
                  "24100050", "25100015", "36100639", "10100132", "33100163", "23100079"},
    "histogram": {"18100266", "18100245", "18100004", "14100223", "18100205", "33100163", "10100132", "18100001", "23100079",
                  "14100017", "14100065", "10100127", "25100015", "14100036"},
    "dumbbell": ALL - {"33100163", "23100079", "14100125", "10100108"},
    # two measures worth separate axes
    "combo": {"14100017", "14100223", "14100036", "14100065", "14100021", "14100471", "20100085", "23100079", "25100015",
              "36100639", "20100056", "10100127"},
    "box": {"10100132", "14100017", "14100021", "14100036", "14100058", "14100065", "14100223", "14100471", "16100011", "18100001",
            "18100004", "18100205", "18100245", "18100266", "20100056", "23100312", "20100085", "25100015", "23100079", "33100163"},
    "bubble": {"14100017", "14100021", "14100036", "14100058", "14100065", "14100125", "14100471", "16100011", "18100001", "18100004",
               "18100245", "20100056", "20100085", "23100312", "24100050"},
    "diverging_bar": ALL,
    "bump": ALL - {"10100127", "23100079", "14100017", "14100065", "20100085"},
    "radar": {"14100017", "14100021", "14100036", "14100065", "14100125", "14100223", "14100471", "18100004", "18100266", "16100011",
              "18100205", "18100001", "10100132", "14100058"},
    "rose": {"14100036", "14100058", "14100125", "10100132", "18100001", "20100056", "20100085", "23100079", "23100312", "24100050",
             "25100015", "16100011", "36100639"},
    "treemap": {"10100108", "10100127", "14100036", "14100058", "14100125", "14100223", "16100011", "20100056", "20100085", "23100312",
                "24100050", "25100015", "36100639"},
    "ridgeline": {"14100017", "14100021", "14100036", "14100058", "14100065", "14100471", "18100001", "18100205", "18100266", "10100132",
                  "23100312", "24100050", "16100011", "14100223", "20100056"},
}
# Tables where a mode is possible, when not all of the type's tables support it.
MODE_TABLES = {
    ("histogram", "latest_period"): {"18100266", "18100245", "18100004", "14100223", "18100205"},
    ("box", "latest_period"): {"14100223", "14100036", "18100004", "18100205", "18100001", "16100011"},
    ("rose", "time_axis"): {"23100079", "20100085", "23100312", "24100050", "25100015", "14100036", "20100056"},
    ("rose", "latest_period"): VIABLE["rose"] - {"23100079"},
    ("waterfall", "two_period"): VIABLE["waterfall"] - {"10100132", "33100163", "23100079"},
    ("waterfall", "latest_period"): VIABLE["waterfall"] - {"10100132", "33100163", "23100079"},
    ("dumbbell", "latest_period"): VIABLE["dumbbell"] - {"10100132", "10100127", "18100266", "36100639"},
    ("radar", "latest_period"): VIABLE["radar"],
}
MODE_ORDER = {  # cycled over a type's charts, so independent sessions don't all pick the same mode
    "waterfall": ["two_period", "time_axis", "latest_period"], "histogram": ["latest_period", "window"],
    "dumbbell": ["two_period", "latest_period"], "box": ["window", "latest_period"], "radar": ["latest_period", "latest_period", "two_period"],
    "rose": ["latest_period", "time_axis"], "diverging_bar": ["two_period", "latest_period", "two_period", "time_axis"],
}
# Maps: levels suit "heat" when the measure is a rate, price or wage; the rest are "classes" (4 + 4).
# Classes come from year-over-year change: above / below Canada hardly ever changes between test sets.
HEAT_FIRST = ["14100223", "14100065", "14100036", "18100245", "18100004", "14100471", "14100021", "14100017", "18100205", "25100015",
              "20100056"]

# Changes made after the plan was built. 10100127 has few series, so a latest-period chart would repeat its pie and treemap.
OVERRIDES = {
    "10100127_5": {"time_mode": "time_axis", "look_ideas": [
        "visible markers on data points", "time ticks at round intervals suited to the span (years or decades for long histories)"]},
}


def _solve(c, cons, n):
    res = milp(c=c, constraints=[LinearConstraint(np.array(a), lo, hi) for a, lo, hi in cons], integrality=np.ones(n),
               bounds=Bounds(0, 1), options={"time_limit": 60})
    if res.x is None:
        raise RuntimeError(f"no feasible plan: {res.message}")
    return res.x > 0.5


def build() -> dict:
    cfg = load_config()
    seed, libs, tables = cfg["seed"], list(cfg["charts"]["libraries"]), table_ids()
    assert set(TARGETS) == set(SPECIAL_TYPES) and sum(TARGETS.values()) == 120
    slots = []
    for i, t in enumerate(tables):
        for j in range(4):
            slots.append({"chart_id": f"{t}_{5 + j}", "table_id": t, "library": libs[(i + j) % 4]})
        if t in FIVE_PLANNED:
            lib = next(s.library for s in plan_slots(t) if s.slot == FIVE_PLANNED[t])
            slots.append({"chart_id": f"{t}_9", "table_id": t, "library": lib})

    types = list(TARGETS)
    var = [(s, t) for s in range(len(slots)) for t in types
           if slots[s]["table_id"] in VIABLE[t] and (t, slots[s]["library"]) not in LIB_EXCLUDED]
    rng = random.Random(f"{seed}-plan-v2")
    cons = []
    row = lambda f: [float(f(s, t)) for s, t in var]  # noqa: E731
    cons += [(row(lambda s, t, i=i: s == i), 1, 1) for i in range(len(slots))]
    cons += [(row(lambda s, t, k=k: t == k), n, n) for k, n in TARGETS.items()]
    cons += [(row(lambda s, t, k=k, lib=lib: t == k and slots[s]["library"] == lib), 0, MAX_TYPE_LIB) for k in types for lib in libs]
    cons += [(row(lambda s, t, k=k, tb=tb: t == k and slots[s]["table_id"] == tb), 0, 1) for k in types for tb in tables]
    chosen = _solve(np.array([rng.random() for _ in var]), cons, len(var))
    for (s, t), on in zip(var, chosen):
        if on:
            slots[s]["chart_type"] = t

    # modes: the type's least-used mode that the table supports (MODE_ORDER may repeat a mode to weight it)
    used: Counter = Counter()
    for s in sorted(slots, key=lambda s: random.Random(f"{seed}-mode-{s['chart_id']}").random()):
        t = s["chart_type"]
        order = MODE_ORDER.get(t)
        if not order:
            s["time_mode"] = None if t == "map" else SPECIAL_TYPES[t][0][0]
            continue
        ok = [m for m in dict.fromkeys(order) if s["table_id"] in MODE_TABLES.get((t, m), ALL)]
        s["time_mode"] = min(ok, key=lambda m: (used[t, m] + 1) / order.count(m))
        used[t, s["time_mode"]] += 1
    # map kinds, styles, look ideas
    maps = sorted((s for s in slots if s["chart_type"] == "map"), key=lambda s: HEAT_FIRST.index(s["table_id"]))
    for i, s in enumerate(maps):
        s["map_kind"] = "heat" if i < len(maps) // 2 else "classes"
        s["time_mode"] = "latest_period" if s["map_kind"] == "heat" else "two_period"
    ideas = [x for x in LOOK_IDEAS if "donut" not in x]
    uses: dict[str, int] = defaultdict(lambda: len(tables))  # table charts come first in each library's rotation
    for s in slots:
        presets = list(LIBRARIES[s["library"]].presets)
        random.Random(f"{seed}-presets-{s['library']}").shuffle(presets)
        s["style"] = presets[uses[s["library"]] % len(presets)]
        uses[s["library"]] += 1
        s["look_ideas"] = random.Random(f"{seed}-looks-{s['chart_id']}").sample(ideas, 2)
    for s in slots:
        s.update(OVERRIDES.get(s["chart_id"], {}))
    return {"charts": slots}

