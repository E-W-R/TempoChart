# TempoChart pipeline

How the benchmark is built, step by step. Commands run from the repository root.

## Repository layout

```
tempochart/               the package (flat layout: run modules from the repo root)
  ingest.py wds.py periods.py tables.py     download StatCan tables and parse them to parquet
  schema.py testsets.py sanity.py phase1.py eligible series, test sets, the prompt schema, the sanity report
  charts/                 chart contract, prompts and templates, generation, plan, render harness, drawing helpers
  qa/                     question prompts and templates, generation, validation
  build.py                the evaluation set for each test set
  eval/                   query the models (run.py) and score their answers (score.py)
  analysis/               the report's figures
  docs.py                 the gallery and prompt pages (docs/gallery/, docs/prompts/)
artifacts/                generated, committed: schemas/, charts/, qa/ (with the saved prompts and raw responses)
docs/                     report/ (LaTeX), figures/, reports/ (generated summaries), gallery/, prompts/, proposal.pdf
scripts/                  update.sh, check_keys.py, build_canada_map.py (map shapes), publish_eval_images.sh
tests/
config.yaml               test sets, models, limits and paths
```

Not committed: `data/` (downloads; re-creatable), `build/` (renders, validation results, the
evaluation set) and `results/` (cached model responses), except `results/scores/`, which holds the scores behind
the report.

## Setup

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh    # or: brew install uv
uv sync
cp .env.example .env                  # ANTHROPIC_API_KEY (generation), OPENROUTER_API_KEY (evaluation), OPENAI_API_KEY
uv run python scripts/check_keys.py   # one tiny call per provider
uv run pytest
```

Plotly export needs Chrome: kaleido finds a local install, or run `plotly_get_chrome`.

## Pipeline

### 1. Data

```bash
uv run python -m tempochart.phase1     # download + parse every table, build the schemas, write the sanity report
```

Each test set cuts every table relative to its own latest period (`config.yaml: test_sets`):

| test set | months dropped | ≈ data up to |
|---|---|---|
| `latest` (TS1) | 0 | current data |
| `post_cutoff` (TS2) | 8 | April 2026 |
| `pre_cutoff` (TS3) | 20 | April 2025 |

A series is **eligible** if it is not terminated and has a non-null, non-suppressed value in every published period
of the last 32 months (largest offset 20 + `eligibility.lookback_months` 12), so its last 12 months are clean at
every test set. Periods in which a table publishes nothing (14100021 skips May–August) don't count. Chart and
answer code see only eligible series, with their full history. The eligible series and the prompt schema are
frozen in `artifacts/schemas/<id>.json`.

- Nothing about a table is hardcoded. Dimension columns come from each CSV header and are checked against the
  metadata file. Periods are parsed from `REF_DATE` and the table's frequency, and new periods, members and
  dimensions are picked up on re-download.
- CSVs are read straight out of the zip with pyarrow (the largest is 2.3 GB) and written as zstd parquet.
- The prompt schema lists each dimension's members in hierarchy order, pruned to 60 per dimension, with units and
  how far back the data goes. It never shows values or dates.
- Suppressed rows (`STATUS` in `x, F, .., ..., <LOD`) are kept with `suppressed=True` and left out of chart data.

Report: [docs/reports/phase1_sanity.md](reports/phase1_sanity.md).

### 2. Charts

A chart is one Python module, `artifacts/charts/<table>_<n>.py`. It defines `select(df)`, the rows it plots (a
row subset of `df`), and `draw(data) -> (figure, spec)`. `df` is the full history of the table's eligible series at
a test set, so the same code draws every test set. The chart chooses its own window, which ends at the latest
period. The harness owns the style preset, the 640×480 size and saving. The contract and its checks are in
[tempochart/charts/contract.py](../tempochart/charts/contract.py). Among other rules, no data values may be written
on marks, the latest period must be identifiable, and series are chosen by name, never by value.

Each table gets eight charts from two kinds of request. Both see only the table's schema, never its data:

- **Table charts** (`<table>_1` to `_4`): one request per table writes one chart per library. The model picks
  each chart's type among the nine common types (line, multi-line, bar, grouped bar, stacked bar, area, pie,
  heatmap, scatter), steered towards under-used types by running counts across the tables.
- **Planned charts** (`<table>_5` to `_9`): [tempochart/charts/plan.py](../tempochart/charts/plan.py) assigns the
  15 special types (map, waterfall, histogram, box, radar, treemap, …) with an integer program that balances types
  and libraries and gives each type only tables that can support it. Each planned chart is its own request, with
  a guide to its type, its limits, and the table's other charts so it shows something different.

Most tables have four charts of each kind; 20 have three table charts and five planned charts. Libraries rotate
over each table's charts, so each library draws 50. The plan is [artifacts/charts/plan.json](../artifacts/charts/plan.json).

```bash
uv run python -m tempochart.charts.gen plan            # artifacts/charts/plan.json
uv run python -m tempochart.charts.gen tables          # table charts, one request per table
uv run python -m tempochart.charts.gen charts --jobs 4 # planned charts; each failing chart gets one repair at once
uv run python -m tempochart.charts.render --repair     # render and check at every test set; one repair on failure
#   contact sheet: build/renders/contact_sheet.html; record decisions in artifacts/charts/review.yaml
uv run python -m tempochart.charts.render --freeze     # artifacts/charts/index.json
```

`--dry-run` writes the prompts without calling Claude. `--backend api` uses the Anthropic SDK; `--backend cli`
sends the same request through a headless Claude Code session with no tools, settings or memory, run from an
empty directory. Prompts are saved in `artifacts/charts/prompts/` and responses in `artifacts/charts/raw/`.
Report: [docs/reports/phase2_render.md](reports/phase2_render.md).

### 3. Questions

```bash
uv run python -m tempochart.qa.gen --jobs 4     # one request per chart
uv run python -m tempochart.qa.validate         # run every answer at every test set; drop or flag questions
```

Each request gets the table schema, the chart's code (no image) and a plan of ten question types, balanced across
the benchmark (`trend` only on charts with a time axis). Every question comes with `answer(data)`, which reads the
chart's own `select(df)`, so its answer is recomputed for each test set. Questions about a special chart type
also get notes on asking about that type. Validation drops a question if its text names a year or month or
mentions code, if its code does more than compute an answer, or if it fails or returns no answer at any test set.
It flags questions whose answer never changes. Prompts and responses are in `artifacts/qa/`.

### 4. Evaluation set

```bash
uv run python -m tempochart.build --jobs 8      # render + validate + export each test set
```

This writes `build/eval/<test_set>/questions.jsonl` (what the model sees) and `answers.jsonl` (what the
scorer reads), plus `manifest.json`. A question is exported only if its chart is frozen and it passes validation
at every test set, so all test sets have the same question ids. To move the benchmark to newer data, run
[scripts/update.sh](../scripts/update.sh): step 1 again (it downloads the tables again), this step, and the docs
(`python -m tempochart.docs`). No chart or question changes.

### 5. Evaluation and scoring

```bash
scripts/publish_eval_images.sh                  # images for the Batch API, which needs public URLs
uv run python -m tempochart.eval.run batch --model gpt-5.6-luna-batch --image-base-url <url printed above>
uv run python -m tempochart.eval.run sync  --model <model> --concurrency 10
uv run python -m tempochart.eval.run status     # what is cached, and what it cost
uv run python -m tempochart.eval.score          # results/scores/: scores.jsonl, summary.md, intervals.csv
```

Each question is one request: the PNG, the question, a unit hint and the answer format, with the final answer in
`<answer>` tags. Models and their settings are in `config.yaml: eval_models`. Every response is cached under
`results/<model>/<test_set>/`, so a rerun only asks what is missing, and `--budget` stops a run at a spending
limit. The scorer reads only local files and needs no API calls. The rules for each answer type are in its
docstring ([tempochart/eval/score.py](../tempochart/eval/score.py)).

### 6. Figures and report

```bash
uv run python -m tempochart.analysis.composition   # docs/figures/chart_types, qa_types
uv run python -m tempochart.analysis.results       # docs/figures/results_* (needs results/scores/)
uv run python -m tempochart.docs                   # docs/gallery/ and docs/prompts/ (needs the evaluation set)
cd docs/report && latexmk -pdf main.tex
```
