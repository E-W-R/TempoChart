"""Prompt construction for chart generation (charts.gen).

Table requests: table i (urls.txt order) gets one slot per library, in an order rotated by i, so
every library is used in equal proportion and no library is tied to a slot position. Each slot gets a
style preset (cycled through a seeded shuffle of the library's presets, so every preset is used)
and two look ideas, all deterministic in config `seed`. The system prompt is identical for every
table (cacheable); the per-table message carries the schema, the slots and the running counts of
the common chart types.

Planned-chart requests: one chart of a type fixed by the plan (charts.plan). The message carries the
schema, the slot, the type's guide (templates/types/<type>.md) and limits, and the table's other charts.
"""

from __future__ import annotations

import ast
import random
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path
from string import Template

from tempochart.charts.contract import COMMON_TYPES, LIMITS, LIBRARIES, LOOK_IDEAS, MIN_HISTOGRAM_OBS, Limits, module_constants
from tempochart.config import load_config, path, table_ids
from tempochart.schema import load_schema, render_schema_text

TEMPLATES = Path(__file__).with_name("templates")
TYPE_GUIDES = TEMPLATES / "types"


@dataclass(frozen=True)
class Slot:
    chart_id: str      # <table>_<n>
    table_id: str
    slot: int          # 1-based
    library: str
    style: dict
    look_ideas: tuple[str, ...]

    def describe(self) -> str:
        lib = LIBRARIES[self.library]
        ideas = "; ".join(self.look_ideas)
        return (
            f"Slot {self.slot}: library **{self.library}** (draw returns {lib.figure}); "
            f"style preset {lib.describe_preset(self.style)}. Look ideas: {ideas}."
        )

    def to_json(self) -> dict:
        return asdict(self)


def _template(name: str) -> Template:
    return Template((TEMPLATES / name).read_text())


def plan_slots(table_id: str, all_tables: list[str] | None = None) -> list[Slot]:
    cfg = load_config()
    libs = list(cfg["charts"]["libraries"])
    k = int(cfg["charts"]["per_table"])
    tables = all_tables or table_ids()
    i = tables.index(table_id)
    seed = cfg["seed"]
    order = [libs[(i + j) % len(libs)] for j in range(k)]
    ideas = random.Random(f"{seed}-looks-{table_id}").sample(LOOK_IDEAS, 2 * k)
    slots = []
    for j, lib in enumerate(order):
        presets = list(LIBRARIES[lib].presets)
        random.Random(f"{seed}-presets-{lib}").shuffle(presets)
        # Count how often this library appeared before table i (k slots per table, rotating).
        uses_before = sum(1 for t in range(i) for jj in range(k) if libs[(t + jj) % len(libs)] == lib)
        uses_before += order[:j].count(lib)
        slots.append(Slot(
            chart_id=f"{table_id}_{j + 1}",
            table_id=table_id,
            slot=j + 1,
            library=lib,
            style=presets[uses_before % len(presets)],
            look_ideas=tuple(ideas[2 * j: 2 * j + 2]),
        ))
    return slots


# ----------------------------------------------------------------------------- table requests


def chart_type_counts(exclude_table: str | None = None) -> tuple[Counter, int, int]:
    """Common-type CHART_TYPE counts over chart modules already in artifacts/charts (excluding one table)."""
    counts: Counter = Counter()
    tables = set()
    for p in sorted(path("charts").glob("*_*.py")):
        tid = p.stem.split("_")[0]
        if tid == exclude_table:
            continue
        ct = module_constants(ast.parse(p.read_text())).get("CHART_TYPE")
        if ct in COMMON_TYPES:
            counts[ct] += 1
            tables.add(tid)
    return counts, sum(counts.values()), len(tables)


def table_system_prompt() -> str:
    cfg = load_config()
    w_in, h_in = cfg["render"]["figsize"]
    dpi = cfg["render"]["dpi"]
    ch = cfg["charts"]
    types = "\n".join(
        f"- `{name}` ({' or '.join(modes)}): {desc}" for name, (modes, desc) in COMMON_TYPES.items()
    )
    return _template("table_system.md").substitute(
        n_slots=ch["per_table"],
        min_periods=ch["min_time_periods"],
        max_bar_periods=ch["max_bar_periods"],
        max_heatmap_cells=ch["max_heatmap_cells"],
        max_series=ch["max_series"],
        max_total=2 * int(ch["max_series"]),
        width=round(w_in * dpi),
        height=round(h_in * dpi),
        fig_w=w_in,
        fig_h=h_in,
        chart_types=types,
    )


def table_prompt(table_id: str, slots: list[Slot]) -> str:
    counts, n_done, n_tables = chart_type_counts(exclude_table=table_id)
    type_counts = ", ".join(f"{t} {counts.get(t, 0)}" for t in COMMON_TYPES)
    return _template("table.md").substitute(
        schema=render_schema_text(load_schema(table_id)["schema"]),
        slots="\n".join(f"- {s.describe()}" for s in slots),
        n_slots=len(slots),
        n_done=n_done,
        n_tables_done=n_tables,
        type_counts=type_counts,
    )


def table_repair_prompt(slot: Slot, code: str, errors: list[str]) -> str:
    return _template("table_repair.md").substitute(
        slot=slot.slot,
        schema=render_schema_text(load_schema(slot.table_id)["schema"]),
        slot_line=slot.describe(),
        code=code.strip(),
        errors="\n".join(f"- {e}" for e in errors),
    )


# ----------------------------------------------------------------------------- planned-chart requests


def chart_system_prompt() -> str:
    r = load_config()["render"]
    (w, h), dpi = r["figsize"], r["dpi"]
    return _template("chart_system.md").substitute(width=round(w * dpi), height=round(h * dpi), fig_w=w, fig_h=h)


def type_guide(chart_type: str) -> str:
    return (TYPE_GUIDES / f"{chart_type}.md").read_text().strip()


def limits_text(chart_type: str, time_mode: str) -> str:
    cfg = load_config()["charts"]
    lim = LIMITS.get(chart_type, Limits())
    out = [f"- At most {lim.members or cfg['max_series']} members of a varying dimension and "
           f"{lim.total or 2 * cfg['max_series']} series (combinations) in all."]
    if lim.series:
        lo, hi = lim.series
        out.append(f"- {'Exactly ' + str(lo) if lo == hi else f'{lo} to {hi}'} series (combinations of the varying dimensions).")
    if lim.periods and time_mode in ("time_axis", "window"):
        out.append(f"- {lim.periods[0]} to {lim.periods[1]} periods in the window." if lim.periods[0] != lim.periods[1]
                   else f"- Exactly {lim.periods[0]} periods.")
    if chart_type == "histogram":
        out.append(f"- At least {MIN_HISTOGRAM_OBS} observations (series × periods).")
    return "\n".join(out)


def existing_charts(slot) -> str:
    """The table's other charts (type and one-line idea)."""
    from tempochart.qa.prompts import chart_info, chart_modules

    seen = {}
    for cid, p in chart_modules(path("charts")).items():
        if cid.startswith(slot.table_id + "_") and cid != slot.chart_id:
            info = chart_info(p)
            seen[cid] = f"- {info['chart_type']}: {info['idea']}"
    return "\n".join(seen[c] for c in sorted(seen)) or "(none)"


def chart_prompt(slot, existing: str) -> str:
    """The message for one planned chart (`slot` is a charts.plan.PlannedSlot)."""
    extra = f' This map\'s kind is **"{slot.map_kind}"**.' if slot.map_kind else ""
    return _template("chart.md").substitute(
        schema=render_schema_text(load_schema(slot.table_id)["schema"]),
        slot_line=slot.describe(),
        chart_type=slot.chart_type,
        time_mode=slot.time_mode,
        extra=extra,
        guide=type_guide(slot.chart_type),
        limits=limits_text(slot.chart_type, slot.time_mode),
        existing=existing,
    )


def chart_repair_prompt(message: str, code: str, errors: list[str]) -> str:
    """A repair request for a planned chart: its original message, the failing module and the errors."""
    return _template("chart_repair.md").substitute(
        slot_message=message, code=code.strip(), errors="\n".join(f"- {e}" for e in errors), slot=1)
