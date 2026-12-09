"""Write the browsable docs: the generation prompts and the chart gallery.

    uv run python -m tempochart.docs

Writes, from the templates, the frozen charts (artifacts/charts/index.json) and the `latest` evaluation set
(build/eval/latest, made by tempochart.build):

    docs/prompts/charts.md      the prompts used to write chart code
    docs/prompts/questions.md   the prompts used to write questions and answer code
    docs/gallery/<type>.md      one page per chart type, linked as tabs: each chart and its questions
    docs/gallery/img/<id>.png   the charts at `latest`, palette-compressed for the pages
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

from PIL import Image

from tempochart.charts import prompts as cp
from tempochart.charts.contract import COMMON_TYPES, SPECIAL_TYPES
from tempochart.config import ROOT, path
from tempochart.qa import prompts as qp
from tempochart.qa.prompts import chart_info

DOCS = ROOT / "docs"
QA_TEMPLATES = qp.TEMPLATES
PLACEHOLDER = re.compile(r"\$\{?([a-z_]+)\}?")
EXAMPLE_TABLE = "10100108"   # a table whose saved requests are linked as worked examples
EXAMPLE_CHART = "10100108_5"


def rel(p: Path, frm: Path) -> str:
    """Relative link from the page `frm` to `p`."""
    import os

    return os.path.relpath(p, frm.parent).replace(os.sep, "/")


def escape_tags(line: str) -> str:
    """Escape < and > outside inline code, so tags in a prompt (<chart>, <question>) show instead of vanishing."""
    parts = line.split("`")
    for i in range(0, len(parts), 2):
        parts[i] = parts[i].replace("<", "&lt;").replace(">", "&gt;")
    return "`".join(parts)


def quote(text: str, demote: int = 2) -> str:
    """A prompt as a blockquote that keeps its line breaks, headings demoted below the page's own.

    Placeholders filled per request are shown as «name»."""
    out, fence = [], False
    for line in text.strip().splitlines():
        line = PLACEHOLDER.sub(r"«\1»", line.rstrip())
        if line.lstrip().startswith("```"):
            fence = not fence
        elif not fence and line:
            if line.startswith("#"):
                line = "#" * demote + line
            line = escape_tags(line) + "  "   # hard line break, as the model read it
        out.append(f"> {line}" if line else ">")
    return "\n".join(out)


def template(d: Path, name: str) -> str:
    return (d / name).read_text()


# ----------------------------------------------------------------------------- prompts


def chart_prompts_page(dst: Path) -> str:
    t = cp.TEMPLATES
    ex_table = path("charts") / "prompts" / f"{EXAMPLE_TABLE}.md"
    ex_chart = path("charts") / "prompts" / f"{EXAMPLE_CHART}.md"
    raw = path("charts") / "raw"
    guides = "\n\n".join(
        f"#### `{name}`\n\n{quote(cp.type_guide(name))}" for name in SPECIAL_TYPES)
    return f"""# Chart generation prompts

Claude Opus 5.5 wrote every chart as a Python module from the table's schema alone, without seeing any data. A
request is a system prompt, the same for every request of its kind, plus one message. There are two kinds:

- **Table charts** (`<table>_1` to `_4`): one request per table writes one chart per plotting library and picks
  each chart's type among the nine common types.
- **Planned charts** (`<table>_5` to `_9`): one request per chart, of a type assigned by the
  [plan](../../artifacts/charts/plan.json), with a guide to that type.

A chart that fails the checks gets one repair request. Below, «name» marks text filled in for each request, such
as «schema», the table's schema. Requests are saved in full, for example
[the table charts of {EXAMPLE_TABLE}]({rel(ex_table, dst)}) and [planned chart {EXAMPLE_CHART}]({rel(ex_chart, dst)}),
and responses are in [artifacts/charts/raw/]({rel(raw, dst)}).

**Contents:** [Table charts](#table-charts) · [Planned charts](#planned-charts) · [Type guides](#type-guides)

## Table charts

### System prompt

{quote(cp.table_system_prompt())}

### Message

{quote(template(t, "table.md"))}

### Repair message

{quote(template(t, "table_repair.md"))}

## Planned charts

### System prompt

{quote(cp.chart_system_prompt())}

### Message

«guide» is the chart type's guide below.

{quote(template(t, "chart.md"))}

### Repair message

{quote(template(t, "chart_repair.md"))}

## Type guides

{guides}
"""


def question_prompts_page(dst: Path) -> str:
    ex = path("qa") / "prompts" / f"{EXAMPLE_CHART}.md"
    raw = path("qa") / "raw"
    types = QA_TEMPLATES / "types"
    shared = "\n\n".join(
        f"#### {title}\n\n{quote((types / f).read_text())}" for title, f in (
            ("All special types", "_common.md"),
            ("Charts of two periods (`two_period`)", "_two_period.md"),
            ("Charts of a window of periods (`window`)", "_window.md")))
    notes = "\n\n".join(
        f"#### `{name}`\n\n{quote((types / f"{name}.md").read_text())}" for name in SPECIAL_TYPES)
    return f"""# Question generation prompts

Claude Opus 5.5 wrote ten questions per chart, each with Python code that computes its answer from the chart's
data, so every answer is recomputed when the data change. It saw the table's schema and the chart's code, never
the image or any data values. There is one request per chart: the system prompt below, the same for every chart,
plus one message. Below, «name» marks text filled in for each request: «plan» is the chart's ten question types,
chosen to balance the types across the benchmark. The request for every chart is saved in full, for example
[chart {EXAMPLE_CHART}]({rel(ex, dst)}), and every response is in [artifacts/qa/raw/]({rel(raw, dst)}).

**Contents:** [System prompt](#system-prompt) · [Message](#message) · [Notes for the special chart types](#notes-for-the-special-chart-types)

## System prompt

{quote(qp.system_prompt())}

## Message

{quote(template(QA_TEMPLATES, "chart.md"))}

## Notes for the special chart types

A chart of one of the 15 special types gets a «type_notes» section in its message: the notes for its time mode
(if any), then those for its type, then the notes shared by all special types.

{shared}

{notes}
"""


# ----------------------------------------------------------------------------- gallery


def type_name(t: str) -> str:
    return t.replace("_", " ").capitalize().replace("Multi line", "Multi-line")


def md_text(s: str) -> str:
    """Question or answer text as inline markdown: escape what markdown or GitHub's math would eat."""
    s = s.replace("\\", "\\\\").replace("&", "&amp;").replace("<", "&lt;").replace("$", "&#36;")
    s = re.sub(r"([*_`|\[\]])", r"\\\1", s)
    return s.replace("\n", "<br>")


def load_eval(ts: str = "latest") -> tuple[dict, dict, dict]:
    d = path("renders").parent / "eval"
    qs = [json.loads(ln) for ln in (d / ts / "questions.jsonl").read_text().splitlines() if ln.strip()]
    ans = {a["qid"]: a for a in map(json.loads, (d / ts / "answers.jsonl").read_text().splitlines()) if a}
    by_chart: dict[str, list] = {}
    for q in qs:
        by_chart.setdefault(q["chart_id"], []).append(q)
    return by_chart, ans, json.loads((d / "manifest.json").read_text())


def compress(src: Path, dst: Path) -> None:
    im = Image.open(src).convert("RGB")
    im.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(dst, optimize=True)


def gallery(out: Path, ts: str = "latest") -> int:
    charts = json.loads((path("charts") / "index.json").read_text())["charts"]
    by_chart, ans, manifest = load_eval(ts)
    infos = {c["chart_id"]: chart_info(ROOT / c["file"]) for c in charts}
    by_type: dict[str, list[str]] = {}
    for cid in sorted(infos):
        by_type.setdefault(infos[cid]["chart_type"], []).append(cid)
    order = [t for t in (*COMMON_TYPES, *SPECIAL_TYPES) if t in by_type]

    img = out / "img"
    img.mkdir(parents=True, exist_ok=True)
    for old in img.glob("*.png"):
        if old.stem not in infos:
            old.unlink()
    for cid in infos:
        compress(path("renders") / ts / f"{cid}.png", img / f"{cid}.png")
    for old in out.glob("*.md"):
        old.unlink()

    built = dt.datetime.fromisoformat(manifest["built_at"]).strftime("%-d %B %Y")
    for t in order:
        tabs = " · ".join(
            f"**{type_name(u)} ({len(by_type[u])})**" if u == t else f"[{type_name(u)} ({len(by_type[u])})]({u}.md)"
            for u in order)
        lines = [
            f"# Chart gallery: {type_name(t)}", "",
            tabs, "",
            f"Every {type_name(t).lower()} chart as drawn at the `{ts}` test set, built {built}. Open **Questions**"
            " under a chart for its questions and their answers at this test set.", "",
        ]
        for cid in by_type[t]:
            info, qs = infos[cid], by_chart.get(cid, [])
            items = []
            for i, q in enumerate(qs, 1):
                a = ans[q["qid"]]
                kind = f"{q['question_type'].replace('_', ' ')} · {q['answer_type'].replace('_', ' ')}"
                items.append(f"{i}. *{kind}*: {md_text(q['text'])} → **{md_text(str(a['display']))}**")
            lines += [
                "---", "",
                f"### {cid}", "",
                f"`{info['library']}` · [code](../../artifacts/charts/{cid}.py) · "
                f"[questions and answer code](../../artifacts/qa/{cid}.json)", "",
                md_text(info["idea"]), "",
                f'<img src="img/{cid}.png" alt="{cid}" width="640">', "",
                "<details>",
                f"<summary><b>Questions ({len(qs)})</b></summary>", "",
                *items, "",
                "</details>", "",
            ]
        (out / f"{t}.md").write_text("\n".join(lines))
    return len(order)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--test-set", default="latest", help="test set whose images and answers the gallery shows")
    args = ap.parse_args(argv)
    (DOCS / "prompts").mkdir(parents=True, exist_ok=True)
    for name, page in (("charts.md", chart_prompts_page), ("questions.md", question_prompts_page)):
        dst = DOCS / "prompts" / name
        dst.write_text(page(dst))
    n = gallery(DOCS / "gallery", args.test_set)
    print(f"wrote docs/prompts/charts.md, docs/prompts/questions.md and {n} gallery pages in docs/gallery/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
