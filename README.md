# TempoChart

A chart question-answering benchmark that keeps itself up to date. Claude Opus 5.5 wrote 200 charts and 2,000
questions once, as code, over 25 monthly Statistics Canada tables. When new data are published, the charts are
re-rendered and every answer is recomputed, while the questions stay the same. A model can't score well by
remembering the benchmark, and models tested months apart still answer the same questions. Details are in the
[report](docs/report/main.pdf).

- **[Chart generation prompts](docs/prompts/charts.md)**: the prompts that had Claude write each chart's code.
- **[Question generation prompts](docs/prompts/questions.md)**: the prompts that had Claude write each chart's
  questions and the code that answers them.
- **[Chart gallery](docs/gallery/line.md)**: one tab per chart type. Scroll through the charts and open
  **Questions** under any chart to see its questions and current answers.
- **[Update script](scripts/update.sh)**: moves the benchmark to the newest data.

  ```bash
  uv sync                # once; needs uv (https://docs.astral.sh/uv/)
  scripts/update.sh      # or: scripts/update.sh --offline to rebuild from the tables already downloaded
  ```

  It downloads the tables again (a few GB), re-runs every chart and answer at the three test sets (the current
  data, and the data minus its most recent 8 and 20 months), and refreshes the gallery. It calls no model and
  needs no API key. The evaluation set is written to `build/eval/`. Questions whose answer code fails
  on the new data are left out. Plotly export needs Chrome (`plotly_get_chrome`). For each step of the
  pipeline, from generation to scoring, see [docs/pipeline.md](docs/pipeline.md).
