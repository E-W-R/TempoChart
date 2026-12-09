"""Run one chart module at each test set. Invoked in a fresh subprocess by charts.render.

    python -m tempochart.charts.runner <chart.py> --out-dir build/renders --result r.json [--test-sets ...]

For each test set: load the chart input, call select() and draw() with the network blocked, check
both against the contract, then render the PNG at the eval resolution with the slot's style preset.
Then check the chart is stable across test sets: same series, same period spacing, and either the
same number of periods or the same first period (a window that reaches back as far as the data
allow grows as new periods arrive). A fresh process per chart keeps global plotting state isolated.
"""

from __future__ import annotations

import argparse
import ast
import contextlib
import hashlib
import importlib.util
import io
import json
import os
import re
import socket
import sys
import time
import traceback
import warnings
from pathlib import Path
from typing import Any

import numpy as np

from tempochart.charts.contract import SPECIAL_TYPES, Issues, allowed_strings, check_completeness, check_selection, check_source, check_spec, module_constants
from tempochart.charts.data import for_test_set, load_full_input
from tempochart.config import load_config
from tempochart.schema import load_schema
from tempochart.tables import write_json_atomic
from tempochart.testsets import test_sets

TRACE_LIMIT = 2500


# ----------------------------------------------------------------------------- sandbox helpers


@contextlib.contextmanager
def no_network():
    def refuse(*_a, **_k):
        raise PermissionError("network access is not allowed in chart code")

    saved = socket.socket.connect, socket.create_connection, socket.getaddrinfo
    socket.socket.connect, socket.create_connection, socket.getaddrinfo = refuse, refuse, refuse
    try:
        yield
    finally:
        socket.socket.connect, socket.create_connection, socket.getaddrinfo = saved


def short_trace(exc: BaseException, chart_file: str) -> str:
    """Traceback limited to frames in the chart module (plus the exception line)."""
    frames = [f for f in traceback.extract_tb(exc.__traceback__) if f.filename == chart_file]
    lines = [f'  line {f.lineno}, in {f.name}: {f.line}' for f in frames]
    msg = "".join(traceback.format_exception_only(type(exc), exc)).strip()
    return ("\n".join(lines + [msg]))[-TRACE_LIMIT:]


def size_px() -> tuple[int, int]:
    r = load_config()["render"]
    return round(r["figsize"][0] * r["dpi"]), round(r["figsize"][1] * r["dpi"])


# ----------------------------------------------------------------------------- per-library style + export


class Backend:
    def __init__(self, library: str, style: dict):
        self.library, self.style = library, style
        self.width, self.height = size_px()
        cfg = load_config()["render"]
        self.figsize, self.dpi = tuple(cfg["figsize"]), cfg["dpi"]
        if library in ("matplotlib", "seaborn"):
            import matplotlib

            matplotlib.use("Agg")
            import matplotlib.pyplot as plt

            plt.rcdefaults()
            if library == "matplotlib":
                plt.style.use(style["style"])
            else:
                import seaborn as sns

                sns.set_theme(**style)
        elif library == "altair":
            import altair as alt
            import matplotlib
            import vl_convert as vlc

            # Bundle-shipped fonts so text rendering doesn't depend on the machine's fonts.
            vlc.register_font_directory(str(Path(matplotlib.get_data_path()) / "fonts" / "ttf"))
            alt.theme.enable(style["theme"])
        elif library == "plotly":
            import plotly.io as pio

            pio.templates.default = style["template"]
            self._kaleido = None
        else:
            raise ValueError(library)

    def export(self, fig: Any, out: Path, check_text: bool = False) -> Issues:
        iss = Issues()
        out.parent.mkdir(parents=True, exist_ok=True)
        if self.library in ("matplotlib", "seaborn"):
            import matplotlib.pyplot as plt
            from matplotlib.figure import Figure

            if not isinstance(fig, Figure):
                iss.errors.append(f"draw() must return a matplotlib Figure, got {type(fig).__name__}")
                return iss
            fig.set_size_inches(*self.figsize)
            fig.savefig(out, dpi=self.dpi, metadata={"Software": None})
            if check_text:
                iss.errors += text_overlaps(fig)
            plt.close("all")
        elif self.library == "altair":
            import altair as alt
            import vl_convert as vlc

            if not isinstance(fig, (alt.Chart, alt.LayerChart)):
                iss.errors.append(f"draw() must return alt.Chart or alt.LayerChart, got {type(fig).__name__}")
                return iss
            spec = fig.to_dict()
            spec.update(width=self.width, height=self.height, autosize={"type": "fit", "contains": "padding"})
            spec["config"] = _merge(spec.get("config", {}), VEGA_FONT_CONFIG)
            svg = FONT_ATTR_RE.sub(_font_sub, vlc.vegalite_to_svg(spec))
            out.write_bytes(vlc.svg_to_png(svg, scale=1))
            if check_text:
                iss.errors += scientific_labels(re.findall(r">([^<>]+)</text>", svg))
        else:
            import plotly.graph_objects as go

            if not isinstance(fig, go.Figure):
                iss.errors.append(f"draw() must return a plotly go.Figure, got {type(fig).__name__}")
                return iss
            iss.extend(plotly_value_labels(fig))
            if not iss.ok:
                return iss
            if self._kaleido is None:
                import kaleido

                with contextlib.suppress(Exception):
                    kaleido.start_sync_server(silence_warnings=True)
                self._kaleido = True
            with warnings.catch_warnings():
                warnings.filterwarnings("ignore", message="The kopts argument is ignored")
                out.write_bytes(fig.to_image(format="png", width=self.width, height=self.height, scale=1))
        flatten_png(out)
        iss.extend(check_png(out, self.width, self.height))
        return iss


# Vega themes name fonts (Lato, IBM Plex, Benton Gothic, ...) that may not be installed; resvg then
# drops the text. Map every font to the DejaVu fonts bundled with matplotlib: deterministic on
# any machine, and layout is measured with the font that is drawn. Theme colours/layout still vary.
SANS, SERIF = "DejaVu Sans", "DejaVu Serif"
VEGA_FONT_CONFIG = {
    "font": SANS,
    "title": {"font": SANS, "subtitleFont": SANS},
    "axis": {"labelFont": SANS, "titleFont": SANS},
    "legend": {"labelFont": SANS, "titleFont": SANS},
    "header": {"labelFont": SANS, "titleFont": SANS},
    "mark": {"font": SANS},
    "text": {"font": SANS},
}
FONT_ATTR_RE = re.compile(r'font-family="([^"]*)"')


def _font_sub(m: re.Match) -> str:
    fam = m.group(1).lower()
    serif = "serif" in fam.replace("sans-serif", "") or "georgia" in fam or "times" in fam
    return f'font-family="{SERIF if serif else SANS}"'


def _merge(base: dict, override: dict) -> dict:
    out = dict(base)
    for k, v in override.items():
        out[k] = _merge(out.get(k, {}), v) if isinstance(v, dict) and isinstance(out.get(k, {}), dict) else v
    return out


VALUE_PLACEHOLDERS = ("%{value", "%{percent", "%{z", "%{y", "%{x")


def plotly_value_labels(fig: Any) -> Issues:
    """Plotly writes values on marks by default in some traces (pie percentages); the static check
    can't see defaults, so inspect the built figure."""
    iss = Issues()
    for tr in fig.data:
        textpos = getattr(tr, "textposition", None)
        hidden = textpos == "none" or (isinstance(textpos, (list, tuple)) and all(t == "none" for t in textpos))
        if tr.type == "pie" and not hidden:
            info = tr.textinfo or "percent"  # plotly's default for pies
            if any(w in info for w in ("percent", "value")):
                iss.errors.append(f"pie shows {info!r} on slices; set textinfo='label' or 'none'")
        # Funnels write values by default; waterfalls and treemaps do if asked.
        if tr.type in ("funnel", "funnelarea", "waterfall", "treemap", "sunburst", "icicle") and not hidden:
            info = tr.textinfo or {"funnel": "value", "funnelarea": "percent"}.get(tr.type, "")
            if any(w in info for w in ("percent", "value", "delta", "initial", "final")):
                iss.errors.append(f"{tr.type} shows {info!r} on its marks; set textinfo='label' (treemap) or 'none'")
        tmpl = getattr(tr, "texttemplate", None)
        if tmpl and not hidden and any(p in str(tmpl) for p in VALUE_PLACEHOLDERS):
            iss.errors.append(f"{tr.type} texttemplate {tmpl!r} writes data values on marks")
        if tr.type in ("bar", "heatmap", "funnel") and getattr(tr, "text", None) is not None and not hidden:
            iss.warnings.append(f"{tr.type} trace has text labels: check they are names, not values")
    return iss


def flatten_png(p: Path) -> None:
    """Put a transparent background (some Vega themes set none) on white; viewers may show it as black.
    Opaque images are left byte-identical."""
    from PIL import Image

    with Image.open(p) as im:
        if im.mode != "RGBA" or im.getextrema()[3][0] == 255:
            return
        flat = Image.new("RGBA", im.size, "white")
        flat.alpha_composite(im)
    flat.convert("RGB").save(p)


SCI_RE = re.compile(r"^\s*[\d.]*e[+\-−]?\d+\s*$")


def scientific_labels(texts: list[str]) -> list[str]:
    bad = sorted({t.strip() for t in texts if SCI_RE.match(t)})
    return [f"labels in scientific notation ({', '.join(bad[:4])}): write plain numbers"] if bad else []


MIN_TEXT_OVERLAP = 0.05  # share of the smaller text box


def text_overlaps(fig: Any) -> list[str]:
    """Texts of a drawn matplotlib figure that collide with each other or leave the canvas."""
    from matplotlib.text import Text

    rend = fig.canvas.get_renderer()
    ticks, shown = set(), []
    for ax in fig.axes:
        for axis in (ax.xaxis, ax.yaxis):
            if not hasattr(axis, "get_major_ticks"):
                continue
            lo, hi = sorted(axis.get_view_interval())
            tol = 1e-6 * (hi - lo)
            for t in [*axis.get_major_ticks(), *axis.get_minor_ticks()]:
                for lab in (t.label1, t.label2):
                    ticks.add(id(lab))
                    if ax.get_visible() and axis.get_visible() and ax.axison and lab.get_visible() and lo - tol <= t.get_loc() <= hi + tol:
                        shown.append(lab)
    shown += [t for t in fig.findobj(Text) if id(t) not in ticks and t.get_visible() and (t.axes is None or t.axes.get_visible())]
    boxes = []
    for t in shown:
        s = " ".join(t.get_text().split())
        if not s or t.get_alpha() == 0 or round(t.get_rotation()) % 90:
            continue
        axis = getattr(t.axes, "axison", True)
        if not axis and t.axes is not None and t in (t.axes.xaxis.label, t.axes.yaxis.label):
            continue
        bb = t.get_window_extent(rend)
        if bb.width > 0 and bb.height > 0:
            boxes.append((s, bb))
    errs = scientific_labels([s for s, _ in boxes])
    w, h = fig.bbox.width, fig.bbox.height
    for i, (s, a) in enumerate(boxes):
        if a.x0 < -2 or a.y0 < -2 or a.x1 > w + 2 or a.y1 > h + 2:
            errs.append(f"text {s[:60]!r} runs off the canvas")
        for r, b in boxes[i + 1:]:
            ox, oy = min(a.x1, b.x1) - max(a.x0, b.x0), min(a.y1, b.y1) - max(a.y0, b.y0)
            if ox > 0 and oy > 0 and ox * oy > MIN_TEXT_OVERLAP * min(a.width * a.height, b.width * b.height):
                errs.append(f"texts {s[:60]!r} and {r[:60]!r} overlap")
    return errs[:8]


def check_png(p: Path, w: int, h: int) -> Issues:
    from PIL import Image

    iss = Issues()
    with Image.open(p) as im:
        if im.size != (w, h):
            iss.errors.append(f"rendered size {im.size}, expected {(w, h)}")
        arr = np.asarray(im.convert("L"), dtype=float)
    if arr.std() < 2.0:
        iss.errors.append("rendered image is (nearly) blank")
    return iss


# ----------------------------------------------------------------------------- run


def load_module(chart_file: Path):
    spec = importlib.util.spec_from_file_location(f"tempochart_chart_{chart_file.stem}", chart_file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_chart(chart_file: Path, out_dir: Path, sets: list[str]) -> dict[str, Any]:
    src = chart_file.read_text()
    const = module_constants(ast.parse(src)) if src.strip() else {}
    table_id, library, style = const.get("TABLE_ID"), const.get("LIBRARY"), const.get("STYLE")
    result: dict[str, Any] = {
        "chart_id": chart_file.stem,
        "table_id": table_id,
        "library": library,
        "style": style,
        "chart_type": const.get("CHART_TYPE"),
        "time_mode": const.get("TIME_MODE"),
        "source_sha256": hashlib.sha256(src.encode()).hexdigest(),
        "errors": [],
        "warnings": [],
        "test_sets": {},
    }
    schema = load_schema(table_id)["schema"]
    static = check_source(src, allowed_strings=allowed_strings(schema))
    result["warnings"] += static.warnings
    if not static.ok:
        result["errors"] += [f"static: {e}" for e in static.errors]
        result["ok"] = False
        return result

    backend = Backend(library, style)
    try:
        with no_network(), contextlib.redirect_stdout(io.StringIO()):
            mod = load_module(chart_file)
    except Exception as ex:  # noqa: BLE001
        result["errors"].append(f"import failed:\n{short_trace(ex, str(chart_file))}")
        result["ok"] = False
        return result

    full = load_full_input(table_id)
    for ts in sets:
        r: dict[str, Any] = {"errors": []}
        result["test_sets"][ts] = r
        t0 = time.time()
        df = for_test_set(full, table_id, ts)
        try:
            with no_network(), contextlib.redirect_stdout(io.StringIO()):
                data = mod.select(df.copy())
        except Exception as ex:  # noqa: BLE001
            r["errors"].append(f"select() raised:\n{short_trace(ex, str(chart_file))}")
            continue
        iss, summary = check_selection(df, data, result["chart_type"], result["time_mode"])
        r["summary"] = summary
        r["errors"] += iss.errors
        if not r["errors"]:
            r["errors"] += check_completeness(df, data, src).errors
        if r["errors"]:
            continue
        try:
            with no_network(), contextlib.redirect_stdout(io.StringIO()):
                out = mod.draw(data.copy())
        except Exception as ex:  # noqa: BLE001
            r["errors"].append(f"draw() raised:\n{short_trace(ex, str(chart_file))}")
            continue
        if not (isinstance(out, tuple) and len(out) == 2):
            r["errors"].append("draw() must return (figure, spec)")
            continue
        fig, spec = out
        r["errors"] += check_spec(spec, result["chart_type"], summary["n_periods"]).errors
        png = out_dir / ts / f"{chart_file.stem}.png"
        # Write to a fresh file and rename over the target, so an interrupted export never leaves a
        # truncated PNG behind.
        tmp_png = png.with_name(f"{chart_file.stem}.tmp.png")
        try:
            exp = backend.export(fig, tmp_png, check_text=result["chart_type"] in SPECIAL_TYPES)
            if tmp_png.exists():
                os.replace(tmp_png, png)
            r["errors"] += exp.errors
            result["warnings"] += [w for w in exp.warnings if w not in result["warnings"]]
        except Exception as ex:  # noqa: BLE001
            r["errors"].append(f"rendering failed: {type(ex).__name__}: {str(ex)[:TRACE_LIMIT]}")
        if png.exists() and not r["errors"]:
            r["png"] = str(png)
            r["png_sha256"] = hashlib.sha256(png.read_bytes()).hexdigest()
        r["spec"] = _jsonable(spec)
        r["seconds"] = round(time.time() - t0, 2)

    for ts, r in result["test_sets"].items():
        result["errors"] += [f"[{ts}] {e}" for e in r["errors"]]
    result["errors"] += stability_errors(result["test_sets"])
    result["ok"] = not result["errors"]
    if result["ok"]:
        latest = result["test_sets"].get("latest") or next(iter(result["test_sets"].values()))
        result["chart_spec"] = {
            "chart_type": result["chart_type"],
            "time_mode": result["time_mode"],
            "library": library,
            "style": style,
            **latest["spec"],
            "n_periods": latest["summary"]["n_periods"],
            "period_step": latest["summary"]["period_step"],
            "first_period": latest["summary"]["first_period"],
            "varying_dimensions": latest["summary"]["varying_dimensions"],
            "fixed_dimensions": latest["summary"]["fixed_dimensions"],
            "series": latest["summary"]["series"],
            "units": latest["summary"]["units"],
        }
    return result


def stability_errors(per_set: dict[str, dict]) -> list[str]:
    """The same chart must show the same series, with the same period spacing, in every test set.
    Its window either keeps its length (the last N periods) or keeps its first period (as far back
    as the data allow)."""
    summaries = {ts: r.get("summary") for ts, r in per_set.items() if r.get("summary") and not r["errors"]}
    if len(summaries) < 2:
        return []
    errs = []
    ref_ts, ref = next(iter(summaries.items()))
    for ts, s in summaries.items():
        for k in ("series", "varying_dimensions", "fixed_dimensions", "period_step"):
            if s[k] != ref[k]:
                errs.append(f"{k} differs between {ref_ts} and {ts}: the chart must show the same series in every test set")
        if s["n_periods"] != ref["n_periods"] and s["first_period"] != ref["first_period"]:
            errs.append(
                f"time window differs between {ref_ts} ({ref['first_period']}..{ref['latest_period']}, {ref['n_periods']} "
                f"periods) and {ts} ({s['first_period']}..{s['latest_period']}, {s['n_periods']} periods): keep either "
                "the number of periods or the first period fixed"
            )
    return errs


def _jsonable(x: Any) -> Any:
    return json.loads(json.dumps(x, default=str))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("chart", type=Path)
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--result", type=Path, required=True)
    ap.add_argument("--test-sets", nargs="*")
    args = ap.parse_args(argv)
    os.environ.setdefault("MPLBACKEND", "Agg")
    try:
        res = run_chart(args.chart.resolve(), args.out_dir, args.test_sets or list(test_sets()))
    except Exception as ex:  # noqa: BLE001 - harness failure, not chart failure
        res = {"chart_id": args.chart.stem, "ok": False, "harness_error": traceback.format_exc()[-TRACE_LIMIT:],
               "errors": [f"harness error: {type(ex).__name__}: {ex}"]}
    args.result.parent.mkdir(parents=True, exist_ok=True)
    write_json_atomic(args.result, json.loads(json.dumps(res, default=str)))
    return 0 if res.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main())
