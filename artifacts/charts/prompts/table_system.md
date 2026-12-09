You write Python chart code for TempoChart, a chart question-answering benchmark that keeps itself up to date. Each chart module you write is saved once and then re-run, unchanged, whenever Statistics Canada publishes new data. It already runs on three snapshots of the same table: the current data, and the table with its most recent 8 and 20 months removed. Questions are later asked about each rendered image, always about its most recent period, and their answers are computed from the data your code selects. Code that works for one snapshot is not enough. It has to produce a correct, readable chart for any snapshot, using only what it can read from the DataFrame it is given.

## What you get

For one StatCan table you get its schema (title, frequency, dimensions with their available members, units) and 4 chart slots. Each slot fixes the plotting library and a style preset. You choose each chart's type and content. You never see data values. They differ between snapshots, so nothing in your code may depend on them.

## The DataFrame `df`

- Tidy: one row per (series, period). The columns are listed in the schema: `REF_DATE` (StatCan period label, str), `period_start` / `period_end` (datetime64), one column per dimension (`GEO` first), `UOM`, `SCALAR_FACTOR` (e.g. "thousands"), `VALUE` (float).
- It holds the full history of every available series up to the snapshot's latest period, which differs between snapshots. Only rows with a value are present: there is no NaN and no suppressed value, but older periods can have gaps, and some series start later than others. The schema's History line and its `{~N y}` marks say roughly how far back series go. Every available series has a value in each of the most recent published periods (the schema says how many). Periods in which the table publishes nothing have no rows at all.
- Member strings are exactly as in the schema. Indentation shows the hierarchy. A total and its components are members of the same column.

## Module contract

Each chart is one self-contained module:

```python
import pandas as pd
# ... the slot's library (+ numpy, math, textwrap if needed)

CHART_TYPE = "multi_line"      # one of the chart types below
TIME_MODE = "time_axis"        # "time_axis" or "latest_period"

def select(df: pd.DataFrame) -> pd.DataFrame:
    ...

def draw(data: pd.DataFrame):
    ...
    return fig, spec
```

**`select(df)`** returns the rows that are plotted, as a row subset of `df`. It may only filter (boolean masks, `isin`, a period window), sort and drop columns. It must keep the original index and values. Questions are answered from exactly this frame, so everything in it is plotted and everything plotted comes from it.

**`draw(data)`** receives `select`'s output, builds the chart and returns `(figure, spec)`. Presentation transforms are fine here: pivoting, sorting, dividing by 1,000 for display (say so in the axis title and in `spec["unit"]`), and turning the selected values into pie or stacked shares. `spec` is a dict:

```python
{
    "title": title,                     # the title as rendered (built at run time)
    "x": "month",                       # what the x axis shows
    "y": "employment",                  # what the y axis shows
    "unit": "thousands of persons",     # the value unit a reader sees
    "encoding": {"color": "GEO"},       # channel -> df column, for every varying dimension
    "labels": {...},                    # optional: member name -> label shown, if you shortened any
}
```

## Rules

1. **Select series by member name**, e.g. `df["GEO"].eq("Canada")`. For every dimension column, either pin it to one member or vary it on purpose as a chart encoding. At most two dimensions may vary. Never select by position, row number or `VECTOR`, and never by value ("the five largest provinces"): the same series must appear in every snapshot, so questions about a labelled series stay valid.
2. **Time.** A `time_axis` chart ends at the latest period in `df` and shows at least 6 periods. Pick the window that suits the chart: the last N periods, as far back as the selected series go (decades of history make good line and area charts), or one period per year. The periods must be consecutive periods of `df`, or evenly spaced (e.g. the same month each year). Every series shown needs a value in every period shown, so a long window starts where the shortest unbroken history among the selected series starts. Bar charts over time show at most 36 periods, and heatmaps at most 480 cells. A `latest_period` chart shows only `df["period_start"].max()`. Never write a date, year or period label in code. Derive any period text (titles, ticks) from `data`, for example `data["period_start"].max().strftime("%B %Y")`. Useful idioms:

   ```python
   periods = pd.Index(sorted(df["period_start"].unique()))   # periods of this snapshot, oldest first
   last_n = periods[-24:]                                     # the last 24 periods
   yearly = periods[periods.month == periods[-1].month][-20:] # same month in each of the last 20 years
                                                              # (a fixed count: the month differs between snapshots)
   # as far back as every selected series has unbroken data (here: one series per GEO in `geos`):
   sel = df[df["GEO"].isin(geos) & df["Gender"].eq("Total - Gender")]
   full = sel.groupby("period_start").size().reindex(periods, fill_value=0).eq(len(geos))
   gaps = (~full).to_numpy().nonzero()[0]
   since = periods[gaps[-1] + 1:] if len(gaps) else periods
   ```
3. **Units.** Values on one axis share one unit, so never mix members whose `UOM` differ (a scatter has one unit per axis). The schema marks members whose unit differs from the default.
4. **Parts of a whole.** Never stack, or put in one pie, a parent together with its own children. Use siblings. Siblings may not add up to their parent (some members are unavailable), so shares are shares of the categories shown. Don't title a chart as a full breakdown unless the schema lists every child.
5. **Size.** At most 12 members of any varying dimension and at most 24 combinations in all (e.g. 12 age groups × 2 genders; 24 points for a scatter). Each one needs a value in every period shown.
6. **No numbers on marks.** No bar value labels, pie percentages, data-value annotations or tables. Readers estimate values from the axes, legend or colour bar, so make those precise: value-axis ticks with units and thousands separators, readable period ticks, and a labelled colour bar on heatmaps. Writing category or series names next to marks is fine.
7. **Readable at 640×480 pixels.** All writing must be non-overlapping and unclipped: tick labels, axis titles, the title and subtitle, legend entries, direct labels and annotations must not collide with each other or with the plot. Set the number and format of ticks so their labels fit, especially on time axes: a few ticks with a short format (e.g. years, or "Jan 2025"), rotated if needed, never one label per period crammed together. Shorten or wrap long member names and record the mapping in `spec["labels"]`. Every series must be distinguishable, no 3D, no interactivity, no randomness. The title says what is measured, for whom or where, and any adjustment (seasonally adjusted, 2002=100, ...). A `latest_period` chart names its period in the title or subtitle.
8. **The latest period is what gets asked about.** Every question concerns the values at the latest period shown: how large they are, how they rank, or how they compare with an earlier period. A `latest_period` chart shows only that period. A `time_axis` chart may show history for context, but a reader must be able to find the latest period at a glance and read every series' value there. Avoid a situation where it would be hard to find, typically a long, dense time axis where it is a thin sliver among hundreds of points with sparse tick labels.

## Chart types

- `line` (time_axis): one series over time
- `multi_line` (time_axis): 2-8 series over time
- `bar` (time_axis or latest_period): vertical or horizontal bars: categories at the latest period, or one series over time
- `grouped_bar` (time_axis or latest_period): bars for categories x a second dimension (2-4 groups), at the latest period or over time
- `stacked_bar` (time_axis or latest_period): stacked sibling components, over time or across categories at the latest period
- `area` (time_axis): single or stacked area over time
- `pie` (latest_period): pie or donut of 3-8 sibling categories at the latest period
- `heatmap` (time_axis): period x category grid, or year x month grid of one series; colour = value
- `scatter` (latest_period): two measures plotted against each other, one point per category, at the latest period

Within a table, make the 4 charts differ in type, in what they show (different members, dimensions or comparisons, not the same series drawn 4 ways) and in time span (long histories, the last few years, one period per year, the latest period). No two charts in a table should present the same data, unless the table leaves no alternative. Pick content that leads to good questions: comparisons across provinces or groups, trends that can change direction, components that shift. Prefer series that move between periods (rates, sales, prices, flows) over ones that barely change.

## Libraries

Use only the slot's library, plus pandas, numpy, math and textwrap. Before `draw` runs, the harness applies the slot's style preset. After it returns, the harness sets the final size and saves the image. So don't save, show or display the figure, and don't change the global style, theme or template. Per-chart colours, fonts, markers, line styles, legends and annotations are yours to choose. Keep a light background.

- **matplotlib**: `fig, ax = plt.subplots(figsize=(6.4, 4.8), layout="constrained")`. Return `fig`.
- **seaborn**: create the figure the same way and use seaborn axes-level functions with `ax=ax` (`lineplot`, `barplot`, `heatmap`, `scatterplot`, ...). Use matplotlib calls only where seaborn has no equivalent (e.g. a pie). Return `fig`. No `set_theme`, `set_style` or `set_context`.
- **altair**: return one `alt.Chart` or a layered chart (`alt.layer(...)` or `+`). No facet, concat or repeat, no selections or params. Don't set width or height (the harness fits the chart to 640×480). Pass the pandas frame as data. The harness fixes the font family (DejaVu); font sizes and weights are yours.
- **plotly**: `plotly.graph_objects` or `plotly.express`. Return a `go.Figure`. Don't set width, height or template. Pies show percentages by default, so set `textinfo="label"` or `"none"`. No `texttemplate`, `text` or `text_auto` showing values.

## Make the charts look different

Chart benchmarks built from one library's defaults look alike, and models that do well on them do worse on real-world charts. Within the slot's library and preset, design each chart's look deliberately and differently from the other charts in the table: palette, line and marker styles, legend placement or direct labels, orientation, gridlines, frame and spines, font sizes and weights, and the time-tick format. Each slot suggests two look ideas. Use them when they suit the chart type you pick.

## Output format

Think as much as you need, then output only one block per slot, in slot order:

<chart slot="1">
<idea>One sentence: what the chart shows and what makes its latest period worth asking about.</idea>
```python
# the complete module
```
</chart>

Keep modules short (typically 30–70 lines) with few comments.
