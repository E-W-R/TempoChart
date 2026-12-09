"""The chart-code contract and the checks that enforce it.

A chart is one Python module (artifacts/charts/<table>_<n>.py):

    TABLE_ID = "..."; LIBRARY = "..."; STYLE = {...}     # header written by charts.gen (harness-owned)
    CHART_TYPE = "<CHART_TYPES key>"                      # written by the model
    TIME_MODE = "time_axis" | "latest_period"

    def select(df) -> pd.DataFrame      # the rows that are plotted: a pure row subset of df
    def draw(data) -> (figure, spec)    # figure: mpl Figure | alt.Chart | go.Figure; spec: dict

`df` is charts.data.load_chart_input(table, test_set): the full history of every eligible series
up to the test set's latest period (valid rows only; older periods can have gaps). Answer code (tempochart.qa) reads `select(df)`, so every answer comes from
exactly the plotted data.

The harness (charts.runner) owns style presets, figure size, DPI and saving.
"""

from __future__ import annotations

import ast
import re
from dataclasses import dataclass, field
from typing import Any

import numpy as np
import pandas as pd

from tempochart.config import load_config

# ----------------------------------------------------------------------------- chart types

BASIC_TIME_MODES = ("time_axis", "latest_period")
# two_period: the latest period and one earlier period. window: marks summarise the last N periods.
TIME_MODES = BASIC_TIME_MODES + ("two_period", "window")

# name -> (allowed TIME_MODEs, one-line description used in the prompt)
# Common types: a table request (charts.gen tables) chooses among these for each of its charts.
COMMON_TYPES: dict[str, tuple[tuple[str, ...], str]] = {
    "line": (("time_axis",), "one series over time"),
    "multi_line": (("time_axis",), "2-8 series over time"),
    "bar": (BASIC_TIME_MODES, "vertical or horizontal bars: categories at the latest period, or one series over time"),
    "grouped_bar": (BASIC_TIME_MODES, "bars for categories x a second dimension (2-4 groups), at the latest period or over time"),
    "stacked_bar": (BASIC_TIME_MODES, "stacked sibling components, over time or across categories at the latest period"),
    "area": (("time_axis",), "single or stacked area over time"),
    "pie": (("latest_period",), "pie or donut of 3-8 sibling categories at the latest period"),
    "heatmap": (("time_axis",), "period x category grid, or year x month grid of one series; colour = value"),
    "scatter": (("latest_period",), "two measures plotted against each other, one point per category, at the latest period"),
}

# Special types: assigned to charts by the plan (charts.plan) and written one chart per request (charts.gen charts).
# Each has a guide in templates/types/<name>.md.
SPECIAL_TYPES: dict[str, tuple[tuple[str, ...], str]] = {
    "bubble": (("latest_period",), "three measures per category: x, y and bubble area, at the latest period"),
    "waterfall": (("two_period", "time_axis", "latest_period"), "running total built from increases and decreases"),
    "histogram": (("latest_period", "window"), "counts of observations per bin"),
    "dumbbell": (("latest_period", "two_period"), "two values per category joined by a line"),
    "combo": (("time_axis",), "bars and a line over time, on separate value axes"),
    "box": (("window", "latest_period"), "box and whisker: one distribution per category"),
    "radar": (("latest_period", "two_period"), "1-3 polygons over 4-10 spokes sharing one radial axis"),
    "rose": (("latest_period", "time_axis"), "equal-angle wedges whose radius (or area) is the value"),
    "treemap": (("latest_period",), "rectangles whose area is the value, flat or in two levels"),
    "funnel": (("latest_period",), "centred bars for 3-7 nested stages, widest first"),
    "candlestick": (("time_axis",), "open, high, low and close of equal blocks of periods"),
    "map": (("latest_period", "two_period"), "provinces of Canada coloured by value or by class"),
    "diverging_bar": (BASIC_TIME_MODES + ("two_period",), "bars to both sides of a zero line: changes, or two groups back to back"),
    "bump": (("time_axis",), "rank of 4-10 series over time"),
    "ridgeline": (("window",), "overlapping density curves, one per category"),
}
CHART_TYPES = COMMON_TYPES | SPECIAL_TYPES

BAR_TYPES = ("bar", "grouped_bar", "stacked_bar")


@dataclass(frozen=True)
class Limits:
    """Per-type limits for the special types; None = the config default (max_series per dimension, twice that in all)."""

    members: int | None = None               # members of one varying dimension
    total: int | None = None                 # series (combinations of varying dimensions)
    series: tuple[int, int] | None = None    # (min, max) series
    periods: tuple[int, int] | None = None   # (min, max) periods in time_axis / window mode
    max_units: int | None = 1                # distinct units; None = any


LIMITS: dict[str, Limits] = {
    "bubble": Limits(members=15, total=45, max_units=None),
    "waterfall": Limits(members=12, total=12, periods=(6, 24)),
    "histogram": Limits(members=120, total=160, periods=(24, 240)),
    "dumbbell": Limits(members=12, total=24),
    "combo": Limits(series=(2, 2), periods=(6, 36), max_units=2),
    "box": Limits(members=40, total=240, periods=(24, 240)),
    "radar": Limits(series=(4, 30), total=30),
    "rose": Limits(series=(1, 12), periods=(12, 12)),
    "treemap": Limits(members=16, total=32, series=(4, 32)),
    "funnel": Limits(series=(3, 7)),
    "candlestick": Limits(series=(1, 1), periods=(48, 360)),
    "map": Limits(members=14, total=14, series=(10, 14)),
    "diverging_bar": Limits(total=26, members=13, periods=(6, 36)),
    "bump": Limits(series=(4, 10), periods=(6, 24)),
    "ridgeline": Limits(series=(4, 10), periods=(24, 240)),
}
MIN_HISTOGRAM_OBS = 20
PROVINCES = ("Newfoundland and Labrador", "Prince Edward Island", "Nova Scotia", "New Brunswick", "Quebec", "Ontario",
             "Manitoba", "Saskatchewan", "Alberta", "British Columbia", "Yukon", "Northwest Territories", "Nunavut")

# Columns of df that are not dimensions.
NON_DIM_COLUMNS = ("REF_DATE", "period_start", "period_end", "UOM", "SCALAR_FACTOR", "VALUE")
REQUIRED_DATA_COLUMNS = ("REF_DATE", "period_start", "VALUE")
SPEC_KEYS = ("title", "x", "y", "unit")
SPEC_KEYS_BY_TYPE = {"combo": ("y2", "unit2"), "bubble": ("size",), "map": ("map_kind",)}
MAP_KINDS = ("heat", "classes")
HEADER_NAMES = ("TABLE_ID", "LIBRARY", "STYLE")

# ----------------------------------------------------------------------------- libraries

COMMON_MODULES = {"pandas", "numpy", "math", "textwrap"}
HELPERS_MODULE = "tempochart.charts.helpers"  # the only tempochart import chart code may make


@dataclass(frozen=True)
class Library:
    name: str
    modules: frozenset[str]          # importable top-level modules besides COMMON_MODULES
    required: str                    # must be imported
    presets: tuple[dict, ...]        # style presets the harness applies before draw()
    figure: str                      # what draw() returns, for the prompt

    def describe_preset(self, preset: dict) -> str:
        return ", ".join(f"{k}={v!r}" for k, v in preset.items())


def _sns_presets() -> tuple[dict, ...]:
    styles = ["whitegrid", "darkgrid", "white", "ticks", "dark"]
    palettes = ["deep", "muted", "colorblind", "Set2", "dark", "bright", "pastel", "tab10", "husl", "Paired"]
    contexts = ["notebook", "paper"]
    # Zip with different strides so consecutive presets differ on every axis.
    return tuple(
        {"style": styles[i % len(styles)], "palette": palettes[(3 * i) % len(palettes)], "context": contexts[i % len(contexts)]}
        for i in range(len(palettes))
    )


LIBRARIES: dict[str, Library] = {
    "matplotlib": Library(
        "matplotlib",
        frozenset({"matplotlib"}),
        "matplotlib",
        tuple({"style": s} for s in (
            "default", "ggplot", "bmh", "fivethirtyeight", "Solarize_Light2", "tableau-colorblind10",
            "classic", "petroff10", "grayscale", "fast",
        )),
        "a matplotlib Figure",
    ),
    "seaborn": Library(
        "seaborn", frozenset({"seaborn", "matplotlib"}), "seaborn", _sns_presets(), "a matplotlib Figure",
    ),
    "altair": Library(
        "altair",
        frozenset({"altair"}),
        "altair",
        tuple({"theme": t} for t in (
            "default", "fivethirtyeight", "urbaninstitute", "latimes", "vox", "ggplot2", "quartz",
            "googlecharts", "powerbi", "excel", "carbonwhite", "carbong10",
        )),
        "an alt.Chart or alt.LayerChart",
    ),
    "plotly": Library(
        "plotly",
        frozenset({"plotly"}),
        "plotly",
        tuple({"template": t} for t in (
            "plotly_white", "simple_white", "ggplot2", "seaborn", "plotly", "presentation",
            "plotly_white+xgridoff", "none",
        )),
        "a plotly go.Figure",
    ),
}

# Look ideas sampled per slot (the prompt says to use those that fit the chosen chart type).
LOOK_IDEAS = (
    "label series directly at the end of their lines or next to their marks instead of a legend",
    "put the legend outside the plotting area (top or right)",
    "horizontal orientation, with categories on the y axis",
    "sort categories by value",
    "emphasise one series in a strong colour and mute the others",
    "light gridlines on the value axis only, no top/right frame",
    "a subtitle stating the unit and the period range shown",
    "time ticks at round intervals suited to the span (years or decades for long histories)",
    "visible markers on data points",
    "compact value-axis tick labels (e.g. 1.2M, 850k) with the unit in the axis title",
    "a palette chosen for the chart type (sequential for magnitudes, qualitative for categories)",
    "a donut, a lollipop or a step line in place of the plainest form",
    "a reference line at zero or at the first period shown, if it helps reading change",
    "larger, bolder title with a smaller, lighter axis font",
    "shortened, wrapped category labels (record the mapping in spec['labels'])",
)

# ----------------------------------------------------------------------------- static checks

FORBIDDEN_NAMES = {"open", "exec", "eval", "compile", "__import__", "input", "breakpoint", "globals", "vars"}
FORBIDDEN_ATTRS = {
    # output is the harness's job
    "savefig", "show", "write_image", "write_html", "to_image", "save", "to_csv", "to_parquet", "to_excel",
    # chart code reads only `df`
    "read_csv", "read_parquet", "read_excel", "read_json", "read_table", "read_sql",
    # the style preset is the harness's job
    "set_theme", "set_style", "set_context",
}
STYLE_OVERRIDES = (("style", "use"), ("theme", "enable"), ("templates", "default"))
VALUE_LABEL_ATTRS = {"bar_label"}
VALUE_LABEL_KWARGS = {"autopct", "texttemplate", "text_auto"}
TEXT_WARN_ATTRS = {"annotate", "text", "mark_text", "add_annotation"}
DATE_RE = re.compile(r"(?<!\d)(?:19|20)\d{2}(?:-\d{2})?(?!\d)")


@dataclass
class Issues:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.errors

    def extend(self, other: "Issues") -> None:
        self.errors += other.errors
        self.warnings += other.warnings


def module_constants(tree: ast.Module) -> dict[str, Any]:
    out = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            try:
                out[node.targets[0].id] = ast.literal_eval(node.value)
            except ValueError:
                pass
    return out


def check_source(src: str, library: str | None = None, allowed_strings: set[str] | None = None) -> Issues:
    """Static checks on a chart module. `allowed_strings` = schema member names / units / title,
    which may legitimately contain years (e.g. '2002=100')."""
    iss = Issues()
    try:
        tree = ast.parse(src)
    except SyntaxError as e:
        iss.errors.append(f"SyntaxError: {e}")
        return iss
    const = module_constants(tree)
    library = library or const.get("LIBRARY")
    lib = LIBRARIES.get(library)
    if lib is None:
        iss.errors.append(f"unknown LIBRARY {library!r}")
        return iss

    ctype, tmode = const.get("CHART_TYPE"), const.get("TIME_MODE")
    if ctype not in CHART_TYPES:
        iss.errors.append(f"CHART_TYPE must be one of {list(CHART_TYPES)}, got {ctype!r}")
    elif tmode not in CHART_TYPES[ctype][0]:
        iss.errors.append(f"TIME_MODE for {ctype} must be one of {CHART_TYPES[ctype][0]}, got {tmode!r}")

    funcs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
    for name in ("select", "draw"):
        f = funcs.get(name)
        if f is None:
            iss.errors.append(f"missing top-level function {name}()")
        elif len(f.args.args) != 1 or f.args.vararg or f.args.kwonlyargs:
            iss.errors.append(f"{name}() must take exactly one positional argument")

    allowed_modules = COMMON_MODULES | lib.modules
    imported = set()
    header_lines = {
        n.lineno for n in tree.body
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id in HEADER_NAMES for t in n.targets)
    }
    allowed_strings = allowed_strings or set()
    # Year-like integers are errors only inside comparisons (e.g. `dt.year >= 2020`, a hardcoded window);
    # elsewhere they are usually tick values or a dummy year for month names, so only a warning.
    compared = {id(c) for n in ast.walk(tree) if isinstance(n, ast.Compare) for c in ast.walk(n)}
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            mods = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""]
            for m in mods:
                root = m.split(".")[0]
                imported.add(root)
                if root not in allowed_modules and m != HELPERS_MODULE:
                    iss.errors.append(f"import of {m!r} not allowed for library {library} (allowed: {sorted(allowed_modules)})")
        elif isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES:
            iss.errors.append(f"use of {node.id}() is not allowed")
        elif isinstance(node, ast.Attribute):
            if node.attr in FORBIDDEN_ATTRS:
                iss.errors.append(f".{node.attr} is not allowed (the harness saves the figure and applies the style)")
            if node.attr in VALUE_LABEL_ATTRS:
                iss.errors.append(f".{node.attr}() writes data values on marks; values must be read from the axes")
            if node.attr in TEXT_WARN_ATTRS:
                iss.warnings.append(f".{node.attr}() used: check that it writes labels, not data values")
            if node.attr == "random" or (isinstance(node.value, ast.Name) and node.value.id == "random"):
                iss.errors.append("randomness is not allowed (charts must be reproducible)")
            for owner, attr in STYLE_OVERRIDES:
                if node.attr == attr and isinstance(node.value, ast.Attribute) and node.value.attr == owner:
                    iss.errors.append(f".{owner}.{attr} overrides the harness's style preset")
        elif isinstance(node, ast.keyword) and node.arg:
            if node.arg in VALUE_LABEL_KWARGS:
                iss.errors.append(f"{node.arg}= writes data values on marks; values must be read from the axes")
            if node.arg == "textinfo" and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
                if any(w in node.value.value for w in ("value", "percent")):
                    iss.errors.append("textinfo showing values/percentages is not allowed (use 'label' or 'none')")
            if node.arg in ("width", "height") and library in ("altair", "plotly") and _is_sizing_call(node):
                iss.warnings.append(f"{node.arg}= set; the harness sizes the chart to the eval resolution")
        elif isinstance(node, ast.Constant) and getattr(node, "lineno", None) not in header_lines:
            v = node.value
            if isinstance(v, str) and any(
                not any(m.group() in s for s in allowed_strings) for m in DATE_RE.finditer(v)
            ):
                iss.errors.append(f"hardcoded date/year in string {v!r}; derive periods from df")
            elif isinstance(v, int) and not isinstance(v, bool) and 1900 <= v <= 2100:
                if id(node) in compared:
                    iss.errors.append(f"hardcoded year-like number {v} in a comparison; derive periods from df")
                else:
                    iss.warnings.append(f"year-like number {v}: check it is not a hardcoded period")
    if lib.required not in imported:
        iss.errors.append(f"slot library is {library} but {lib.required} is never imported")
    return iss


def allowed_strings(schema: dict) -> set[str]:
    """Schema strings that may legitimately contain a year (member names, units, title)."""
    out = {schema["title"], schema["default_unit"]}
    out |= {u["uom"] for u in schema["units"]}
    for d in schema["dimensions"]:
        out |= {m["name"] for m in d["members"]}
    return out


def _is_sizing_call(kw: ast.keyword) -> bool:
    return isinstance(kw.value, ast.Constant) and isinstance(kw.value.value, (int, float))


# ----------------------------------------------------------------------------- runtime checks


def dimension_columns(df: pd.DataFrame) -> list[str]:
    return [c for c in df.columns if c not in NON_DIM_COLUMNS]


def check_selection(df: pd.DataFrame, data: Any, chart_type: str, time_mode: str) -> tuple[Issues, dict]:
    """Validate select(df) output against the contract; return issues + a summary of what is plotted."""
    cfg = load_config()["charts"]
    lim = LIMITS.get(chart_type, Limits())
    iss = Issues()
    if not isinstance(data, pd.DataFrame):
        iss.errors.append(f"select() must return a DataFrame, got {type(data).__name__}")
        return iss, {}
    if data.empty:
        iss.errors.append("select() returned no rows (check member names against the schema)")
        return iss, {}
    missing = [c for c in REQUIRED_DATA_COLUMNS if c not in data.columns]
    extra = [c for c in data.columns if c not in df.columns]
    if missing:
        iss.errors.append(f"select() output lacks required columns {missing}")
    if extra:
        iss.errors.append(f"select() must not add columns: {extra}")
    if data.index.duplicated().any() or not data.index.isin(df.index).all():
        iss.errors.append("select() must return a row subset of df with its original index (no new or duplicated rows)")
    if iss.errors:
        return iss, {}
    orig = df.loc[data.index, data.columns]
    if not all(orig[c].equals(data[c]) for c in data.columns):
        iss.errors.append("select() modified values; it may only filter, sort and drop columns")

    dims = [c for c in dimension_columns(df) if c in data.columns]
    varying = [c for c in dims if data[c].nunique() > 1]
    periods = pd.Index(sorted(data["period_start"].unique()))
    n_periods = len(periods)
    grid = pd.Index(sorted(df["period_start"].unique()))  # published periods of the snapshot
    pos = grid.get_indexer(periods)
    steps = sorted(set(pos[1:] - pos[:-1]))
    step = int(steps[0]) if steps else 1
    if periods[-1] != grid[-1]:
        iss.errors.append(f"latest period plotted is {periods[-1].date()}, not the latest in df")
    if time_mode == "latest_period" and n_periods != 1:
        iss.errors.append(f"TIME_MODE latest_period but {n_periods} periods selected")
    if time_mode == "two_period" and n_periods != 2:
        iss.errors.append(f"TIME_MODE two_period but {n_periods} periods selected")
    if time_mode in ("time_axis", "window"):
        lo, hi = lim.periods or (int(cfg["min_time_periods"]), None)
        if n_periods < lo:
            iss.errors.append(f"time_axis charts show at least {lo} periods, got {n_periods}" if lim.periods is None
                              else f"{chart_type} in {time_mode} mode needs at least {lo} periods, got {n_periods}")
        if hi is not None and n_periods > hi:
            iss.errors.append(f"{chart_type} in {time_mode} mode uses at most {hi} periods, got {n_periods}")
        if len(steps) > 1:
            iss.errors.append(
                "periods shown must be consecutive periods of df, or evenly spaced (e.g. the same month each year), "
                "ending at the latest period"
            )
        if chart_type in BAR_TYPES and n_periods > int(cfg["max_bar_periods"]):
            iss.errors.append(f"{chart_type} over time shows at most {cfg['max_bar_periods']} periods, got {n_periods}")
    if len(varying) > 2:
        iss.errors.append(f"{len(varying)} dimensions vary ({varying}); pin all but at most two")
    # The full dimension tuple identifies a series; dims dropped by select() are checked via df.
    key = dims
    dropped = [c for c in dimension_columns(df) if c not in data.columns]
    if dropped:
        full = df.loc[data.index, dropped]
        if (full.nunique() > 1).any():
            bad = list(full.columns[full.nunique() > 1])
            iss.errors.append(f"dropped columns {bad} still vary in the selected rows; pin them before dropping")
    counts = data.groupby(key, observed=True).size() if key else pd.Series([len(data)])
    n_series = len(counts)
    per_dim, total = lim.members or int(cfg["max_series"]), lim.total or 2 * int(cfg["max_series"])
    if lim.series and not lim.series[0] <= n_series <= lim.series[1]:
        lo, hi = lim.series
        iss.errors.append(f"{chart_type} shows {'exactly ' + str(lo) if lo == hi else f'{lo}-{hi}'} series/categories, got {n_series}")
    for c in varying:
        if chart_type != "scatter" and data[c].nunique() > per_dim:
            iss.errors.append(f"{data[c].nunique()} members of {c!r} shown; at most {per_dim} per dimension")
    if n_series > total:
        iss.errors.append(f"{n_series} series/categories selected (combinations of varying dimensions); at most {total}")
    if (counts != n_periods).any():
        short = int((counts != n_periods).sum())
        iss.errors.append(
            f"each series must have exactly one row per period shown ({short} of {n_series} series lack some periods; "
            "a long window must start where every selected series has unbroken data)"
        )
    if chart_type == "heatmap" and n_series * n_periods > int(cfg["max_heatmap_cells"]):
        iss.errors.append(f"heatmap has {n_series * n_periods} cells; at most {cfg['max_heatmap_cells']}")
    if chart_type != "scatter" and lim.max_units is not None:
        units = df.loc[data.index, ["UOM", "SCALAR_FACTOR"]].drop_duplicates()
        if len(units) > lim.max_units:
            iss.errors.append(f"mixed units on one chart: {units.to_dict('records')}")
    iss.errors += _type_errors(chart_type, time_mode, df, data, varying, n_series, n_periods)
    summary = {
        "n_rows": int(len(data)),
        "n_periods": n_periods,
        "period_step": step,
        "first_period": str(data.loc[data["period_start"].idxmin(), "REF_DATE"]),
        "latest_period": str(data.loc[data["period_start"].idxmax(), "REF_DATE"]),
        "varying_dimensions": varying,
        "fixed_dimensions": {c: str(data[c].iloc[0]) for c in dims if c not in varying},
        "series": sorted(
            data[varying].drop_duplicates().astype(str).to_dict("records"), key=lambda r: tuple(r.values())
        ) if varying else [],
        "units": df.loc[data.index, ["UOM", "SCALAR_FACTOR"]].drop_duplicates().astype(str).to_dict("records"),
    }
    return iss, summary


def _type_errors(chart_type: str, time_mode: str, df: pd.DataFrame, data: pd.DataFrame, varying: list[str],
                 n_series: int, n_periods: int) -> list[str]:
    """Shape rules of the special types that a limit alone can't express."""
    members = {c: data[c].nunique() for c in varying}
    errs = []
    if chart_type == "bubble":
        if len(varying) != 2 or 3 not in members.values():
            errs.append(f"bubble varies two dimensions, one of them the measure with exactly 3 members (x, y, size); got {members}")
    elif chart_type == "dumbbell":
        if time_mode == "latest_period" and (len(varying) != 2 or 2 not in members.values()):
            errs.append(f"a latest_period dumbbell varies the category and one dimension with exactly 2 members; got {members}")
        if time_mode == "two_period" and len(varying) != 1:
            errs.append(f"a two_period dumbbell varies one dimension (its two ends are the two periods); got {members}")
    elif chart_type == "histogram" and n_series * n_periods < MIN_HISTOGRAM_OBS:
        errs.append(f"histogram has {n_series * n_periods} observations; at least {MIN_HISTOGRAM_OBS}")
    elif chart_type == "waterfall" and time_mode == "time_axis" and n_series != 1:
        errs.append(f"a time_axis waterfall shows the changes of one series, got {n_series}")
    elif chart_type == "rose" and time_mode == "time_axis" and n_series != 1:
        errs.append(f"a time_axis rose shows one series, got {n_series}")
    elif chart_type == "rose" and time_mode == "latest_period" and n_series < 5:
        errs.append(f"a rose needs at least 5 wedges, got {n_series}")
    elif chart_type == "map":
        others = [c for c in varying if c != "GEO"]
        geos = set(df.loc[data.index, "GEO"])
        if others:
            errs.append(f"a map varies GEO only; pin {others}")
        if bad := sorted(geos - set(PROVINCES) - {"Canada"}):
            errs.append(f"map GEO members must be provinces, territories or Canada (for comparison); got {bad}")
        if missing := [p for p in PROVINCES[:10] if p not in geos]:
            errs.append(f"a map shows all ten provinces; missing {missing}")
    return errs


def listed_strings(source: str) -> set[str]:
    """Strings in list / tuple / set / dict-key literals: how chart code names the members it shows."""
    out = set()
    for n in ast.walk(ast.parse(source)):
        items = n.keys if isinstance(n, ast.Dict) else n.elts if isinstance(n, (ast.List, ast.Tuple, ast.Set)) else []
        out |= {i.value for i in items if isinstance(i, ast.Constant) and isinstance(i.value, str)}
    return out


def check_completeness(df: pd.DataFrame, data: pd.DataFrame, source: str) -> Issues:
    """Every member the module lists is plotted, and every combination of the varying dimensions has
    data. A member can be in the schema yet have no series under the module's other choices; without
    this check the chart silently loses it (e.g. a one-slice pie)."""
    iss = Issues()
    dims = [c for c in dimension_columns(df) if c in data.columns]
    listed = listed_strings(source) - set(df.columns)
    shown = {c: set(data[c].unique()) for c in dims}
    wanted = {c: shown[c] | (listed & set(df[c].unique())) for c in dims}
    latest = df[df["period_start"].eq(df["period_start"].max())]
    missing = {c: sorted(wanted[c] - shown[c]) for c in dims if wanted[c] - shown[c]}
    n_combos = len(data[dims].drop_duplicates())
    grid = 1
    for c in dims:
        grid *= len(shown[c])
    if not missing and n_combos == grid:
        return iss
    if missing:
        iss.errors.append(f"members listed in the code but not plotted (no data with the other choices made): {missing}")
    if n_combos != grid:
        iss.errors.append(f"only {n_combos} of {grid} combinations of the members shown have data; show a complete grid")
    iss.errors[-1] += "." + "".join(_alternatives(latest, wanted, dims))
    return iss


def _alternatives(latest: pd.DataFrame, wanted: dict[str, set], dims: list[str]) -> list[str]:
    """For each dimension, the members that have data for everything wanted in the other dimensions."""
    out = []
    for c in dims:
        others = [d for d in dims if d != c]
        sub = latest[np.logical_and.reduce([latest[d].isin(wanted[d]) for d in others])] if others else latest
        need = 1
        for d in others:
            need *= len(wanted[d])
        n = sub.groupby(c, observed=True).size()
        full = sorted(n[n == need].index)
        if full:
            out.append(f" With the other dimensions as written, {c!r} members with complete data: {full[:25]}.")
    return out


def check_spec(spec: Any, chart_type: str | None = None, n_periods: int | None = None) -> Issues:
    iss = Issues()
    if not isinstance(spec, dict):
        iss.errors.append(f"draw() must return (figure, spec dict); spec is {type(spec).__name__}")
        return iss
    for k in SPEC_KEYS + SPEC_KEYS_BY_TYPE.get(chart_type, ()):
        if not isinstance(spec.get(k), str) or not spec[k].strip():
            iss.errors.append(f"spec[{k!r}] must be a non-empty string")
    if "labels" in spec and not isinstance(spec["labels"], dict):
        iss.errors.append("spec['labels'] must map member names to the labels shown")
    if chart_type == "map" and spec.get("map_kind") not in MAP_KINDS:
        iss.errors.append(f"spec['map_kind'] must be one of {MAP_KINDS}")
    if chart_type == "candlestick":
        block = spec.get("block")
        if not isinstance(block, int) or block < 2 or (n_periods and n_periods % block):
            iss.errors.append(f"spec['block'] must be the number of periods per candle and divide the {n_periods} periods selected")
    return iss
