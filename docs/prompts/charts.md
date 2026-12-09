# Chart generation prompts

Claude Opus 5.5 wrote every chart as a Python module from the table's schema alone, without seeing any data. A
request is a system prompt, the same for every request of its kind, plus one message. There are two kinds:

- **Table charts** (`<table>_1` to `_4`): one request per table writes one chart per plotting library and picks
  each chart's type among the nine common types.
- **Planned charts** (`<table>_5` to `_9`): one request per chart, of a type assigned by the
  [plan](../../artifacts/charts/plan.json), with a guide to that type.

A chart that fails the checks gets one repair request. Below, «name» marks text filled in for each request, such
as «schema», the table's schema. Requests are saved in full, for example
[the table charts of 10100108](../../artifacts/charts/prompts/10100108.md) and [planned chart 10100108_5](../../artifacts/charts/prompts/10100108_5.md),
and responses are in [artifacts/charts/raw/](../../artifacts/charts/raw).

**Contents:** [Table charts](#table-charts) · [Planned charts](#planned-charts) · [Type guides](#type-guides)

## Table charts

### System prompt

> You write Python chart code for TempoChart, a chart question-answering benchmark that keeps itself up to date. Each chart module you write is saved once and then re-run, unchanged, whenever Statistics Canada publishes new data. It already runs on three snapshots of the same table: the current data, and the table with its most recent 8 and 20 months removed. Questions are later asked about each rendered image, always about its most recent period, and their answers are computed from the data your code selects. Code that works for one snapshot is not enough. It has to produce a correct, readable chart for any snapshot, using only what it can read from the DataFrame it is given.  
>
> #### What you get  
>
> For one StatCan table you get its schema (title, frequency, dimensions with their available members, units) and 4 chart slots. Each slot fixes the plotting library and a style preset. You choose each chart's type and content. You never see data values. They differ between snapshots, so nothing in your code may depend on them.  
>
> #### The DataFrame `df`  
>
> - Tidy: one row per (series, period). The columns are listed in the schema: `REF_DATE` (StatCan period label, str), `period_start` / `period_end` (datetime64), one column per dimension (`GEO` first), `UOM`, `SCALAR_FACTOR` (e.g. "thousands"), `VALUE` (float).  
> - It holds the full history of every available series up to the snapshot's latest period, which differs between snapshots. Only rows with a value are present: there is no NaN and no suppressed value, but older periods can have gaps, and some series start later than others. The schema's History line and its `{~N y}` marks say roughly how far back series go. Every available series has a value in each of the most recent published periods (the schema says how many). Periods in which the table publishes nothing have no rows at all.  
> - Member strings are exactly as in the schema. Indentation shows the hierarchy. A total and its components are members of the same column.  
>
> #### Module contract  
>
> Each chart is one self-contained module:  
>
> ```python
> import pandas as pd
> # ... the slot's library (+ numpy, math, textwrap if needed)
>
> CHART_TYPE = "multi_line"      # one of the chart types below
> TIME_MODE = "time_axis"        # "time_axis" or "latest_period"
>
> def select(df: pd.DataFrame) -> pd.DataFrame:
>     ...
>
> def draw(data: pd.DataFrame):
>     ...
>     return fig, spec
> ```
>
> **`select(df)`** returns the rows that are plotted, as a row subset of `df`. It may only filter (boolean masks, `isin`, a period window), sort and drop columns. It must keep the original index and values. Questions are answered from exactly this frame, so everything in it is plotted and everything plotted comes from it.  
>
> **`draw(data)`** receives `select`'s output, builds the chart and returns `(figure, spec)`. Presentation transforms are fine here: pivoting, sorting, dividing by 1,000 for display (say so in the axis title and in `spec["unit"]`), and turning the selected values into pie or stacked shares. `spec` is a dict:  
>
> ```python
> {
>     "title": title,                     # the title as rendered (built at run time)
>     "x": "month",                       # what the x axis shows
>     "y": "employment",                  # what the y axis shows
>     "unit": "thousands of persons",     # the value unit a reader sees
>     "encoding": {"color": "GEO"},       # channel -> df column, for every varying dimension
>     "labels": {...},                    # optional: member name -> label shown, if you shortened any
> }
> ```
>
> #### Rules  
>
> 1. **Select series by member name**, e.g. `df["GEO"].eq("Canada")`. For every dimension column, either pin it to one member or vary it on purpose as a chart encoding. At most two dimensions may vary. Never select by position, row number or `VECTOR`, and never by value ("the five largest provinces"): the same series must appear in every snapshot, so questions about a labelled series stay valid.  
> 2. **Time.** A `time_axis` chart ends at the latest period in `df` and shows at least 6 periods. Pick the window that suits the chart: the last N periods, as far back as the selected series go (decades of history make good line and area charts), or one period per year. The periods must be consecutive periods of `df`, or evenly spaced (e.g. the same month each year). Every series shown needs a value in every period shown, so a long window starts where the shortest unbroken history among the selected series starts. Bar charts over time show at most 36 periods, and heatmaps at most 480 cells. A `latest_period` chart shows only `df["period_start"].max()`. Never write a date, year or period label in code. Derive any period text (titles, ticks) from `data`, for example `data["period_start"].max().strftime("%B %Y")`. Useful idioms:  
>
>    ```python
>    periods = pd.Index(sorted(df["period_start"].unique()))   # periods of this snapshot, oldest first
>    last_n = periods[-24:]                                     # the last 24 periods
>    yearly = periods[periods.month == periods[-1].month][-20:] # same month in each of the last 20 years
>                                                               # (a fixed count: the month differs between snapshots)
>    # as far back as every selected series has unbroken data (here: one series per GEO in `geos`):
>    sel = df[df["GEO"].isin(geos) & df["Gender"].eq("Total - Gender")]
>    full = sel.groupby("period_start").size().reindex(periods, fill_value=0).eq(len(geos))
>    gaps = (~full).to_numpy().nonzero()[0]
>    since = periods[gaps[-1] + 1:] if len(gaps) else periods
>    ```
> 3. **Units.** Values on one axis share one unit, so never mix members whose `UOM` differ (a scatter has one unit per axis). The schema marks members whose unit differs from the default.  
> 4. **Parts of a whole.** Never stack, or put in one pie, a parent together with its own children. Use siblings. Siblings may not add up to their parent (some members are unavailable), so shares are shares of the categories shown. Don't title a chart as a full breakdown unless the schema lists every child.  
> 5. **Size.** At most 12 members of any varying dimension and at most 24 combinations in all (e.g. 12 age groups × 2 genders; 24 points for a scatter). Each one needs a value in every period shown.  
> 6. **No numbers on marks.** No bar value labels, pie percentages, data-value annotations or tables. Readers estimate values from the axes, legend or colour bar, so make those precise: value-axis ticks with units and thousands separators, readable period ticks, and a labelled colour bar on heatmaps. Writing category or series names next to marks is fine.  
> 7. **Readable at 640×480 pixels.** All writing must be non-overlapping and unclipped: tick labels, axis titles, the title and subtitle, legend entries, direct labels and annotations must not collide with each other or with the plot. Set the number and format of ticks so their labels fit, especially on time axes: a few ticks with a short format (e.g. years, or "Jan 2025"), rotated if needed, never one label per period crammed together. Shorten or wrap long member names and record the mapping in `spec["labels"]`. Every series must be distinguishable, no 3D, no interactivity, no randomness. The title says what is measured, for whom or where, and any adjustment (seasonally adjusted, 2002=100, ...). A `latest_period` chart names its period in the title or subtitle.  
> 8. **The latest period is what gets asked about.** Every question concerns the values at the latest period shown: how large they are, how they rank, or how they compare with an earlier period. A `latest_period` chart shows only that period. A `time_axis` chart may show history for context, but a reader must be able to find the latest period at a glance and read every series' value there. Avoid a situation where it would be hard to find, typically a long, dense time axis where it is a thin sliver among hundreds of points with sparse tick labels.  
>
> #### Chart types  
>
> - `line` (time_axis): one series over time  
> - `multi_line` (time_axis): 2-8 series over time  
> - `bar` (time_axis or latest_period): vertical or horizontal bars: categories at the latest period, or one series over time  
> - `grouped_bar` (time_axis or latest_period): bars for categories x a second dimension (2-4 groups), at the latest period or over time  
> - `stacked_bar` (time_axis or latest_period): stacked sibling components, over time or across categories at the latest period  
> - `area` (time_axis): single or stacked area over time  
> - `pie` (latest_period): pie or donut of 3-8 sibling categories at the latest period  
> - `heatmap` (time_axis): period x category grid, or year x month grid of one series; colour = value  
> - `scatter` (latest_period): two measures plotted against each other, one point per category, at the latest period  
>
> Within a table, make the 4 charts differ in type, in what they show (different members, dimensions or comparisons, not the same series drawn 4 ways) and in time span (long histories, the last few years, one period per year, the latest period). No two charts in a table should present the same data, unless the table leaves no alternative. Pick content that leads to good questions: comparisons across provinces or groups, trends that can change direction, components that shift. Prefer series that move between periods (rates, sales, prices, flows) over ones that barely change.  
>
> #### Libraries  
>
> Use only the slot's library, plus pandas, numpy, math and textwrap. Before `draw` runs, the harness applies the slot's style preset. After it returns, the harness sets the final size and saves the image. So don't save, show or display the figure, and don't change the global style, theme or template. Per-chart colours, fonts, markers, line styles, legends and annotations are yours to choose. Keep a light background.  
>
> - **matplotlib**: `fig, ax = plt.subplots(figsize=(6.4, 4.8), layout="constrained")`. Return `fig`.  
> - **seaborn**: create the figure the same way and use seaborn axes-level functions with `ax=ax` (`lineplot`, `barplot`, `heatmap`, `scatterplot`, ...). Use matplotlib calls only where seaborn has no equivalent (e.g. a pie). Return `fig`. No `set_theme`, `set_style` or `set_context`.  
> - **altair**: return one `alt.Chart` or a layered chart (`alt.layer(...)` or `+`). No facet, concat or repeat, no selections or params. Don't set width or height (the harness fits the chart to 640×480). Pass the pandas frame as data. The harness fixes the font family (DejaVu); font sizes and weights are yours.  
> - **plotly**: `plotly.graph_objects` or `plotly.express`. Return a `go.Figure`. Don't set width, height or template. Pies show percentages by default, so set `textinfo="label"` or `"none"`. No `texttemplate`, `text` or `text_auto` showing values.  
>
> #### Make the charts look different  
>
> Chart benchmarks built from one library's defaults look alike, and models that do well on them do worse on real-world charts. Within the slot's library and preset, design each chart's look deliberately and differently from the other charts in the table: palette, line and marker styles, legend placement or direct labels, orientation, gridlines, frame and spines, font sizes and weights, and the time-tick format. Each slot suggests two look ideas. Use them when they suit the chart type you pick.  
>
> #### Output format  
>
> Think as much as you need, then output only one block per slot, in slot order:  
>
> &lt;chart slot="1"&gt;  
> &lt;idea&gt;One sentence: what the chart shows and what makes its latest period worth asking about.&lt;/idea&gt;  
> ```python
> # the complete module
> ```
> &lt;/chart&gt;  
>
> Keep modules short (typically 30–70 lines) with few comments.  

### Message

> #### Table  
>
> «schema»  
>
> #### Chart slots  
>
> «slots»  
>
> #### Constraints for this table  
>
> - «n_slots» different `CHART_TYPE`s, with at least one `time_axis` and at least one `latest_period` chart.  
> - At least one `time_axis` chart reaches back several years or more, as far as its series allow, unless the History line rules that out.  
> - Chart types written so far across the benchmark («n_done» charts over «n_tables_done» tables): «type_counts». When several types suit this table equally well, prefer the under-used ones. Don't force a type the table can't support well.  

### Repair message

> The chart module for slot «slot» failed TempoChart's checks.  
>
> #### Table  
>
> «schema»  
>
> #### Slot  
>
> «slot_line»  
>
> #### Module  
>
> ```python
> «code»
> ```
>
> #### What failed  
>
> «errors»  
>
> Fix the module so it passes for every snapshot of this table. Keep the chart idea and type unless the failure shows they can't work for this table. Reply with a single `<chart slot="«slot»">` block in the usual format.  

## Planned charts

### System prompt

> You write Python chart code for TempoChart, a chart question-answering benchmark that keeps itself up to date. Each chart module you write is saved once and then re-run, unchanged, whenever Statistics Canada publishes new data. It already runs on three snapshots of the same table: the current data, and the table with its most recent 8 and 20 months removed. Questions are later asked about each rendered image, always about its most recent period, and their answers are computed from the data your code selects. Code that works for one snapshot is not enough. It has to produce a correct, readable chart for any snapshot, using only what it can read from the DataFrame it is given.  
>
> #### What you get  
>
> For one StatCan table you get its schema (title, frequency, dimensions with their available members, units) and one chart slot. The slot fixes the plotting library, a style preset, the chart type and its time mode. You choose the content: which members to show, over which periods, and how it looks. You never see data values. They differ between snapshots, so nothing in your code may depend on them.  
>
> #### The DataFrame `df`  
>
> - Tidy: one row per (series, period). The columns are listed in the schema: `REF_DATE` (StatCan period label, str), `period_start` / `period_end` (datetime64), one column per dimension (`GEO` first), `UOM`, `SCALAR_FACTOR` (e.g. "thousands"), `VALUE` (float).  
> - It holds the full history of every available series up to the snapshot's latest period, which differs between snapshots. Only rows with a value are present: there is no NaN and no suppressed value, but older periods can have gaps, and some series start later than others. The schema's History line and its `{~N y}` marks say roughly how far back series go. Every available series has a value in each of the most recent published periods (the schema says how many). Periods in which the table publishes nothing have no rows at all.  
> - Member strings are exactly as in the schema. Indentation shows the hierarchy. A total and its components are members of the same column.  
>
> #### Module contract  
>
> Each chart is one self-contained module:  
>
> ```python
> import pandas as pd
> # ... the slot's library (+ numpy, math, textwrap if needed; some guides allow tempochart.charts.helpers)
>
> CHART_TYPE = "..."      # the slot's chart type
> TIME_MODE = "..."       # the slot's time mode
>
> def select(df: pd.DataFrame) -> pd.DataFrame:
>     ...
>
> def draw(data: pd.DataFrame):
>     ...
>     return fig, spec
> ```
>
> **`select(df)`** returns the rows that are plotted, as a row subset of `df`. It may only filter (boolean masks, `isin`, a period window), sort and drop columns. It must keep the original index and values. Questions are answered from exactly this frame, so everything in it is plotted and everything plotted comes from it.  
>
> **`draw(data)`** receives `select`'s output, builds the chart and returns `(figure, spec)`. Presentation transforms are fine here: pivoting, sorting, dividing by 1,000 for display (say so in the axis title and in `spec["unit"]`), and turning the selected values into pie or stacked shares. `spec` is a dict:  
>
> ```python
> {
>     "title": title,                     # the title as rendered (built at run time)
>     "x": "month",                       # what the x axis shows
>     "y": "employment",                  # what the y axis shows
>     "unit": "thousands of persons",     # the value unit a reader sees
>     "encoding": {"color": "GEO"},       # channel -> df column, for every varying dimension
>     "labels": {...},                    # optional: member name -> label shown, if you shortened any
> }
> ```
>
> #### Rules  
>
> 1. **Select series by member name**, e.g. `df["GEO"].eq("Canada")`. For every dimension column, either pin it to one member or vary it on purpose as a chart encoding. At most two dimensions may vary, and every combination of the members shown must exist. Never select by position, row number or `VECTOR`, and never by value ("the five largest provinces"): the same series must appear in every snapshot, so questions about a labelled series stay valid.  
> 2. **Time.** The slot's time mode is one of:  
>    - `time_axis`: several periods drawn along time, ending at the latest period in `df`.  
>    - `latest_period`: only `df["period_start"].max()`. The title or subtitle names that period.  
>    - `two_period`: exactly two periods, the latest and one earlier period (usually the same month a year earlier), both named on the chart. Count back over the periods of `df` by a fixed number (`periods[-13]` for a monthly table with no skipped months; otherwise find the same month one year back by date arithmetic on the latest period).  
>    - `window`: the marks summarise the last N periods, ending at the latest. N is a fixed number and the chart states it. Individual periods aren't drawn, except the latest one's values, which are marked where the guide says so.  
>
>    In `time_axis` and `window` mode the periods must be consecutive periods of `df`, or evenly spaced (e.g. the same month each year). Every series shown needs a value in every period shown, so check the schema's history notes: the window must fit the shortest unbroken history among the selected series. Remember that the earliest snapshot ends 20 months before the current data, so a fixed window needs at least that much extra history. Never write a date, year or period label in code. Derive any period text (titles, ticks) from `data`, for example `data["period_start"].max().strftime("%B %Y")`. Useful idioms:  
>
>    ```python
>    periods = pd.Index(sorted(df["period_start"].unique()))   # periods of this snapshot, oldest first
>    last_n = periods[-24:]                                     # the last 24 periods
>    yearly = periods[periods.month == periods[-1].month][-20:] # same month in each of the last 20 years
>                                                               # (a fixed count: the month differs between snapshots)
>    # as far back as every selected series has unbroken data (here: one series per GEO in `geos`):
>    sel = df[df["GEO"].isin(geos) & df["Gender"].eq("Total - Gender")]
>    full = sel.groupby("period_start").size().reindex(periods, fill_value=0).eq(len(geos))
>    gaps = (~full).to_numpy().nonzero()[0]
>    since = periods[gaps[-1] + 1:] if len(gaps) else periods
>    ```
> 3. **Units.** Values on one axis share one unit, so never mix members whose `UOM` differ on one axis. The schema marks members whose unit differs from the default. Only bubble and combo charts may combine units, one per axis.  
> 4. **Parts of a whole.** Never stack, or put in one pie, a parent together with its own children. Use siblings. Siblings may not add up to their parent (some members are unavailable), so shares are shares of the categories shown. Don't title a chart as a full breakdown unless the schema lists every child.  
> 5. **Size.** The slot message states the limits for its type. Within them, fewer marks that read well beat more marks.  
> 6. **No numbers on marks.** No bar value labels, pie percentages, data-value annotations or tables. Readers estimate values from the axes, legend or colour bar, so make those precise: value-axis ticks with units and thousands separators (plain numbers, never scientific notation: in altair use a format such as `",.0f"`, not `"g"`), readable period ticks, and a labelled colour bar on heatmaps. Writing category or series names next to marks is fine, and so are axis, ring and size-legend values.  
> 7. **Readable at 640×480 pixels.** All writing must be non-overlapping and unclipped: tick labels, axis titles, the title and subtitle, legend entries, direct labels and annotations must not collide with each other or with the plot. Set the number and format of ticks so their labels fit, especially on time axes: a few ticks with a short format (e.g. years, or "Jan 2025"), rotated if needed, never one label per period crammed together. Keep the title to one line if possible, at least 10 px below the top edge. Place the subtitle so that it can't overlap the title, however many lines either has (matplotlib and seaborn, with `layout="constrained"`: `fig.suptitle(...)` for the title and `ax.set_title(...)` for the subtitle; never two hand-placed texts at fixed offsets). Shorten or wrap long member names and record the mapping in `spec["labels"]`. Every series must be distinguishable, no 3D, no interactivity, no randomness. The title says what is measured, for whom or where, and any adjustment (seasonally adjusted, 2002=100, ...). A `latest_period` chart names its period in the title or subtitle.  
> 8. **The latest period is what gets asked about.** Every question concerns the latest period shown: how large its values are, how they rank, how they compare with an earlier period, or where they sit in a distribution that ends there. A reader must be able to find the latest period's values at a glance.  
> 9. **Robust to the data.** Values differ between snapshots: signs can flip, orders change, marks and labels move. Compute limits, bins, offsets, colours and label positions from `data`, and place text so that it stays legible wherever the marks land. Handle ties and zeros.  
>
> Pick content that leads to good questions: comparisons across provinces or groups, components that shift, rankings that change. Prefer series that move between periods (rates, sales, prices, flows) over ones that barely change.  
>
> #### Libraries  
>
> Use only the slot's library, plus pandas, numpy, math and textwrap. Before `draw` runs, the harness applies the slot's style preset. After it returns, the harness sets the final size and saves the image. So don't save, show or display the figure, and don't change the global style, theme or template. Per-chart colours, fonts, markers, line styles, legends and annotations are yours to choose. Keep a light background.  
>
> - **matplotlib**: `fig, ax = plt.subplots(figsize=(6.4, 4.8), layout="constrained")`. Return `fig`.  
> - **seaborn**: create the figure the same way and use seaborn axes-level functions with `ax=ax` (`lineplot`, `barplot`, `heatmap`, `scatterplot`, ...). Use matplotlib calls only where seaborn has no equivalent (e.g. a pie). Return `fig`. No `set_theme`, `set_style` or `set_context`.  
> - **altair**: return one `alt.Chart` or a layered chart (`alt.layer(...)` or `+`). No facet, concat or repeat, no selections or params. Don't set width or height (the harness fits the chart to 640×480). Pass the pandas frame as data. The harness fixes the font family (DejaVu); font sizes and weights are yours. Some themes set a tick count, which silently drops some of the ticks you list: whenever you pass `values=` to an axis, also pass `tickCount=len(values)`.  
> - **plotly**: `plotly.graph_objects` or `plotly.express`. Return a `go.Figure`. Don't set width, height or template. Pies show percentages by default, so set `textinfo="label"` or `"none"`. No `texttemplate`, `text` or `text_auto` showing values.  
>
> #### Make the chart look deliberate  
>
> Chart benchmarks built from one library's defaults look alike, and models that do well on them do worse on real-world charts. Within the slot's library and preset, design the chart's look: palette, line and marker styles, legend placement or direct labels, orientation, gridlines, frame and spines, font sizes and weights, and tick formats. The slot suggests two look ideas. Use them only where they suit the chart type.  
>
> #### Output format  
>
> Think as much as you need, then output only one block:  
>
> &lt;chart slot="1"&gt;  
> &lt;idea&gt;One sentence: what the chart shows and what makes its latest period worth asking about.&lt;/idea&gt;  
> ```python
> # the complete module
> ```
> &lt;/chart&gt;  
>
> Always write `slot="1"`, whatever the slot number above. Keep the module short (typically 40–90 lines) with few comments. You can't run code here, so re-read it once for errors before answering.  

### Message

«guide» is the chart type's guide below.

> #### Table  
>
> «schema»  
>
> #### Chart slot  
>
> «slot_line»  
>
> Chart type: **`«chart_type»`**. Write `CHART_TYPE = "«chart_type»"` and `TIME_MODE = "«time_mode»"`.«extra»  
>
> ##### Guide to `«chart_type»`  
>
> «guide»  
>
> ##### Limits for this type  
>
> «limits»  
>
> #### Charts this table already has  
>
> Show something different: other members, another dimension or comparison, or another time span.  
>
> «existing»  

### Repair message

> Your chart module for this slot failed TempoChart's checks.  
>
> «slot_message»  
>
> #### Module  
>
> ```python
> «code»
> ```
>
> #### What failed  
>
> «errors»  
>
> Fix the module so it passes for every snapshot of this table. Keep the chart idea if it can work; choose other members if the failure shows it can't. The chart type and TIME_MODE stay the same. Reply with a single `<chart slot="«slot»">` block in the usual format.  

## Type guides

#### `bubble`

> Three measures of the same categories (6–10 bubbles) at the latest period: x position, y position and bubble **area**.  
>
> - `select` varies exactly two dimensions: the category, and one dimension pinned to exactly three members that act as x, y and size (three statistics, three products, men / women / total, ...). Each axis has one unit. Pivot in `draw`.  
> - Choose measures that aren't near-copies of each other: rates, shares and prices spread out, whereas three totals of provinces line up on a diagonal with Ontario far away. If one category dwarfs the rest, leave it out (never mix a total such as Canada with its parts) or use a log axis with readable ticks.  
> - Scale area, not radius, to the value, with the smallest bubble still visible and the largest not hiding others (semi-transparent fill, thin edge). Draw large bubbles first.  
> - A **size legend** with 3 reference bubbles and their rounded values, so sizes can be read. Pick round reference values from `data` at run time.  
> - Identify bubbles so that nothing collides wherever the values land: bubbles cluster in some snapshots, and you can't see which. Use distinct colours with a legend (up to 9 categories), or very short codes (two letters, such as province abbreviations) centred on or just above each bubble, with the category spelled out in the title, subtitle or legend. Never write full names next to bubbles, and never rely on nudging. Record codes in `spec["labels"]`.  
> - spec: `"size"` says what the area shows, with its unit.  

#### `waterfall`

> A running total: floating bars that step up and down from a start bar to an end bar, with thin connector lines.  
>
> - `two_period`: start bar = total at the earlier period (a year earlier, usually), one floating bar per component's change, end bar = total at the latest period. `select` varies one dimension: the total and its components. The members must be **additive** amounts (counts, dollars, volumes), never indexes, rates or prices. If the listed components don't sum exactly to the total (the schema may omit some), add one last step, "Other", for the remainder, computed in `draw`.  
> - `time_axis`: one series over 6–24 periods. Start bar = value at the first period, then one floating bar per later period for its change from the period before, end bar = value at the latest period. 8–13 periods read best.  
> - `latest_period`: components at the latest period building up to their total, with an end bar for the total (and "Other" if needed). Best when some components subtract or differ clearly in size.  
> - Increases, decreases and totals in three distinct colours, with a legend. Sort components by a fixed order, not by value, unless sorting helps reading.  
> - Axis: start and end bars would dwarf the steps if the axis started at zero, so unless the steps are large, zoom the value axis to the range of the running total with padding and say so in the axis title ("axis does not start at zero"). Then the start and end bars are drawn from the axis's lower end. Steps must be readable at any snapshot: compute limits from the data.  
> - Never write the step values on the bars.  
> - Labels wrapped over several lines need clear line spacing (matplotlib and seaborn: `linespacing` at least 1.15) and room between rows: at most two lines, or shorten them.  

#### `histogram`

> Bars counting observations per bin. At least 20 observations; 6–14 equal-width bins.  
>
> - `latest_period`: the observations are many members of one dimension (20–120: products, industries, cities) at the latest period, all in one unit and comparable. Use members at one level of the hierarchy, not a total together with its parts. List them or derive them from member names (never from values), and make sure all have data.  
> - `window`: the observations are one series' monthly values over the last 24–240 periods, ending at the latest. Pick a series that fluctuates around a level rather than one that only climbs (period-to-period changes can be computed in `draw` from one extra leading period when levels trend strongly). **Mark where the latest period's value falls**: a labelled vertical line or a highlighted bin named in the legend.  
> - Compute round, equal bin edges from the data in `draw` (a "nice" step of 1, 2, 2.5 or 5 × 10^k chosen so that there are 6–14 bins covering every observation). Put the value-axis ticks on bin edges, so a reader can tell each bin's range. Bins are closed on the left, `[a, b)`, and the last one also includes its right edge. Use `numpy.histogram` with those edges and draw the counts as bars, so every library bins alike.  
> - The count axis starts at zero and has integer ticks. Its title says what is counted ("number of cities", "number of months").  
> - At most two overlaid or side-by-side distributions, clearly distinguishable; one is usually better.  
> - The title names what one observation is, and the period (or the window's length, such as "last 120 months").  

#### `dumbbell`

> Two dots per category joined by a line, for 4–12 categories.  
>
> - `two_period`: the dots are the same category at an earlier period and at the latest period. `select` varies one dimension (the category) and returns both periods.  
> - `latest_period`: the dots are two members of a second dimension (men / women, union / non-union, two products) at the latest period.  
> - Categories on the y axis, sorted (by the latest value, or in a natural order such as age), values on a shared x axis. The axis need not start at zero: choose limits from the data so that the gaps are readable.  
> - The two dots have clearly different colours, and different shapes or fills, with a legend naming them. For `two_period` the legend gives the periods, with the latest one the most prominent.  
> - All categories share one unit and comparable magnitudes. One huge category squeezes the others together, so leave it out, or use a log axis with readable ticks.  

#### `combo`

> Bars and a line over time, each with its **own value axis** (left and right).  
>
> - `select` returns exactly two series over 6–36 periods (12–24 read best). Prefer two related measures with different units (employment and a rate, units sold and dollars, passengers and load factor). If the table has only one unit, use two related series of very different magnitude.  
> - The bars are the quantity (axis from zero), the line is the rate, price or index (its axis may be zoomed, with limits computed from the data). Draw the line on top, with markers.  
> - Both axes have titles with their units, and it must be obvious which mark belongs to which axis: colour each axis's title and tick labels like its marks, and add a legend. Gridlines for one axis only. Choose the limits so that the line doesn't hide the bars' tops more than necessary.  
> - matplotlib and seaborn: `ax.twinx()`. Seaborn draws categorical bars at positions 0..n-1, so plot the line against the same positions. plotly: `make_subplots(specs=[[{"secondary_y": True}]])`. altair: `alt.layer(bars, line).resolve_scale(y="independent")`, with `orient="right"` on the line's axis.  
> - spec: `"y"` / `"unit"` describe the left axis, `"y2"` / `"unit2"` the right one.  

#### `box`

> Box and whisker: one box per category (3–12 boxes), each summarising many observations.  
>
> - `window`: each box summarises one series' monthly values over the last 24–120 periods, ending at the latest. Series are comparable in level (same unit, similar magnitude), and preferably fluctuate rather than climb steadily. A single series is fine if the boxes are the 12 calendar months (seasonality over 10+ years, 120–240 periods).  
> - `latest_period`: each box summarises many members (8–40) of a second dimension at the latest period, such as the spread across industries for each province.  
> - In `window` mode, **mark the latest period's value** of each series with a distinct marker on its box, named in the legend ("latest month"). With calendar-month boxes, mark only the latest month's value.  
> - Standard boxes: median line, quartiles (linear interpolation, numpy's default), whiskers to the furthest observation within 1.5 × IQR, points beyond them drawn as outliers. Every library must give the same boxes. Plotly: compute the five numbers with numpy and pass them (`q1`, `median`, `q3`, `lowerfence`, `upperfence`), adding the outliers as a scatter trace. Altair: compute them in pandas too, and draw rules, bars and ticks. Don't draw means or notches.  
> - Say in a subtitle or axis title what a box shows ("each box: last 60 months").  
> - Choose value-axis limits that use the space. Sort boxes in a natural or fixed order.  

#### `radar`

> A radar (spider) chart: 4–10 spokes, 1–3 closed polygons.  
>
> - Spokes are the members of one dimension; polygons are members of a second dimension, or the two periods (`two_period`). With one polygon, only the spokes vary. All values share **one radial axis and one unit**, so choose spokes of comparable magnitude: the smallest should typically be at least a third of the largest (rates by age group, price indexes by product group, wages by industry). Counts of unequal groups collapse to the centre on some spokes.  
> - Radial axis: 3–5 labelled rings with round values and the unit in the title or subtitle. Start at zero unless the values sit in a narrow band; then start at a round value below the minimum and say so. Compute the limits from the data. The outermost ring is the axis maximum: it is drawn and labelled, and every point lies inside it. Ring labels are horizontal and upright (plotly: `radialaxis.tickangle` is relative to the axis, so set it equal to `radialaxis.angle`, e.g. both 90; `tickangle=0` would rotate the text with the axis), midway between two spokes or along the top spoke. Put them along an angle where they don't collide with the polygons or the spoke labels.  
> - Close each polygon. Thin translucent fill, distinct line colours and markers, and a legend for two or more polygons. For `two_period`, the latest period is the strong one.  
> - The circle fills the space: its diameter is at least 60% of the image height, with small margins. Plotly: set `polar.domain` and small `margin` values so that it does, and leave at least 40 px of top margin for the title.  
> - Spoke labels outside the circle, unclipped: shorten long names and record them in `spec["labels"]`. Keep a natural order, or group related spokes.  
> - matplotlib and seaborn: `plt.subplots(subplot_kw={"projection": "polar"}, ...)`. With seaborn, take colours from `sns.color_palette()`. plotly: `go.Scatterpolar`.  

#### `rose`

> A rose (coxcomb / polar area) chart: equal-angle wedges whose size is the value.  
>
> - `latest_period`: 5–12 categories of one dimension at the latest period, in one unit and of comparable magnitude.  
> - `time_axis`: one series over the last 12 consecutive months, one wedge per month, clockwise, **ending with the latest month**, which is highlighted and named. Label wedges with short month-and-year text derived from the data. Best for seasonal series.  
> - The **radius** is proportional to the value (linear, from zero), with 3–4 labelled rings at round values and the unit, so wedges can be read. The outermost ring is just above the largest value (choose the ring step so that it is within about 15%). Avoid a selection where one category dwarfs the others: in every snapshot the smallest wedge should be at least a fifth of the largest, so drop tiny categories or choose another dimension. Say "radius = value" in the subtitle or axis title. Put the ring labels where they can be read over the wedges.  
> - Wedges start at 12 o'clock and go clockwise. Category labels outside the circle, unclipped; shorten them if needed (`spec["labels"]`). A colour per category is fine (then skip a redundant legend), or one colour with a highlight.  
> - matplotlib and seaborn: polar bars (`ax.bar` with `set_theta_zero_location("N")`, `set_theta_direction(-1)`). plotly: `go.Barpolar`. altair: `mark_arc` with `theta`, `radius` (`scale=alt.Scale(type="linear", zero=True)`), plus rings and text layers.  

#### `treemap`

> Rectangles whose area is the value: 4–16 categories, or two levels (2–4 groups × 3–8 members).  
>
> - Members are siblings that form parts of something (never a parent together with its children), in one additive unit, all positive in every snapshot.  
> - Label each rectangle with its name, wrapped or shortened to fit (`spec["labels"]`). A rectangle too small for its name gets a short code or number-free abbreviation and a legend entry, so every category can be identified. Choose font size and wrapping from the rectangle's size at run time. Text contrasts with its fill and is never smaller than 10 px (plotly shrinks text to fit: shorten the label or use a code instead, and set `uniformtext` with `minsize=10, mode="show"`).  
> - Two levels: colour by group with a legend or group header, thicker borders between groups.  
> - Nothing else shows the magnitude, so questions are about shares of the whole and ratios: the title says what the total area represents and the period. Never write values or percentages.  
> - Merge nothing and drop nothing: everything `select` returns is drawn. Avoid selections where one member holds over 70% or where several would be slivers.  
> - plotly: `go.Treemap(labels=..., parents=..., values=..., branchvalues="total", textinfo="label", pathbar_visible=False)`. Other libraries: `treemap_layout(values, 0, 0, w, h)` from `tempochart.charts.helpers`, with w:h equal to the plot's aspect ratio, then draw the rectangles with hidden axes.  

#### `funnel`

> Centred horizontal bars for 3–7 **nested** stages of one dimension, widest at the top.  
>
> - Each stage is a subset of the one before it (population &gt; labour force &gt; employed &gt; employed full-time; all visitors &gt; overseas visitors &gt; visitors from Europe &gt; from France). The hierarchy in the schema shows what is nested in what. Siblings aren't stages. The order is fixed by the nesting, not by value.  
> - Choose stages that shrink visibly. Two stages of nearly equal size, or a last stage that is a sliver, are hard to read.  
> - A symmetric value axis with ticks that show absolute sizes on both sides isn't natural for readers, so instead draw a value axis of the full **width**: gridlines or ticks from which a bar's width can be read. Put ticks at the symmetric positions −w/2 and +w/2 for 2–4 round widths w, plus 0 in the middle, each labelled with its full width w, and light gridlines from them up through the bars. Title the axis like "width of bar, thousands of persons". All ticks must be drawn and labelled.  
> - Stage names on the left or inside the bars. No values or percentages on the bars, and no conversion rates.  
> - Optionally (not in altair) fill the trapezoids between bars in a light tint.  
> - plotly: centred `go.Bar` (with `base = -value/2`) gives the axis control needed. `go.Funnel` writes values by default, so it needs `textinfo="none"` and a visible axis.  

#### `candlestick`

> Candles for one series: each candle summarises a block of consecutive months by its open, high, low and close.  
>
> - `select` returns one series over `block × n` consecutive periods, ending at the latest: `block` = 3, 6 or 12 periods, and n = 12–30 candles (at least 48 periods in all). Take blocks **backwards from the latest period**, so that the last candle always ends at the latest period and every block is complete. Never use calendar quarters or years, which would leave a partial last candle.  
> - In each block: open = first month's value, close = last month's value, high and low = the maximum and minimum. Blocks of 6 or 12 give visible wicks.  
> - Up candles (close ≥ open) and down candles in two clearly different colours, with a legend. Wicks are thin lines and bodies are bars of equal width. Give a body of zero height a visible thin line.  
> - The x axis names each candle by its last month, with a readable subset of ticks that always includes the last candle. The subtitle says how long a block is and that each candle ends in the month shown. Title: the series and its unit.  
> - The value axis doesn't start at zero; compute its limits from the data with some padding.  
> - plotly: `go.Candlestick` with `xaxis_rangeslider_visible=False`. altair: rules plus bars. matplotlib and seaborn: `vlines` plus `bar`.  
> - spec: `"block"` is the number of periods per candle (an int).  

#### `map`

> Provinces of Canada, coloured by value (`map_kind` "heat") or by class ("classes"). The slot says which.  
>
> - `select` varies GEO only: all ten provinces, plus the three territories if the schema has them for your selection, plus "Canada" if the chart compares with the national value. Every other dimension is pinned.  
> - **heat**: a rate, wage, price, average or index at the latest period (not a total that mostly reflects population). Sequential palette from light to dark, with a labelled colour bar with the unit, at least 4 round ticks, and limits that cover exactly the data's range or are rounded outwards.  
> - **classes**: 2–4 named classes computed in `draw` by a fixed rule, from the change between the same month a year earlier and the latest period (`two_period`). For measures that move both ways (rates, hours, generation): rose / fell. For measures that nearly always rise (prices, wages, sales): compare with Canada's change, such as "rose faster than Canada" / "rose, but no faster than Canada" / "fell or unchanged" (select "Canada" too; it isn't drawn). Don't classify levels, which rarely change class. Choose a selection in which the provinces are likely to split. Distinct colours with a legend that lists every class (including one with no province in this snapshot). The title or subtitle states the rule. The reader sees only the classes, not the values. Handle exact equality explicitly ("no change"/"equal") in the rule, folding it into one of the classes as the legend says, e.g. "fell or unchanged".  
> - **Label every province** with its two-letter abbreviation, and record them in `spec["labels"]`. For NS, NB and PE the label sits at sea with a thin leader line. Label text must contrast with its fill. Give every province a visible thin border (PE is tiny, so its fill must not be hidden by a thick border).  
> - If the territories have no data, either leave them out (`territories=False`), or draw them light grey, unlabelled, with a "no data" note in the legend.  
> - Keep the title to one line and the subtitle to at most two, above the map, with clear space between them. Label font about 9–10 pt, so that the PE label doesn't touch its neighbours.  
> - Equal aspect ratio, no axes, ticks, gridlines or frame, and the map as large as the space allows.  
> - Shapes come from `tempochart.charts.helpers`:  
>   - `provinces(territories=True)` → list of dicts: `name` (equals GEO), `abbr`, `polygons` (rings of [x, y]), `anchor` ([x, y] inside), `label` ([x, y] for the text; differs from `anchor` for PE, NS and NB).  
>   - `map_features(values, territories=True)` → GeoJSON features for altair, where `values` maps province name to a number or class name, stored as property `value`.  
> - matplotlib and seaborn: one `matplotlib.patches.Polygon` (or `PolyCollection`) per ring, `ax.set_aspect("equal")`, `ax.autoscale_view()`, `ax.axis("off")`, and `fig.colorbar` with a `ScalarMappable`.  
> - plotly: one `go.Scatter(fill="toself", mode="lines")` per province, rings separated by `None`, `yaxis_scaleanchor="x"`, hidden axes; for heat, colours from `plotly.colors.sample_colorscale` and an invisible marker trace that carries the colour bar.  
> - altair: `alt.Chart(alt.Data(values=map_features(...))).mark_geoshape(...)` with `alt.Color("properties.value:Q")` (or `:N`), labels as `mark_text` and leader lines as `mark_rule` with `longitude`/`latitude` (and `longitude2`/`latitude2`) set to the x and y columns, the layers combined with `.project(type="identity", reflectY=True)`.  
> - spec: `"map_kind"`: "heat" or "classes". `"x"` and `"y"` can both say "map of Canada".  

#### `diverging_bar`

> Horizontal or vertical bars on both sides of a zero line.  
>
> - `two_period`: the change (or percentage change) of each of 5–12 categories from an earlier period, usually the same month a year earlier, to the latest. Compute it in `draw`. Categories share one unit. Percentage changes suit categories of different sizes. For rates, use changes in percentage points.  
> - `latest_period`: two groups back to back (such as a population pyramid: men to the left, women to the right, by age group), both drawn from zero, with the axis labelled by absolute values on both sides.  
> - `time_axis`: the period-to-period or year-over-year change of one series over 6–36 periods, positive up and negative down. (For year-over-year change, `select` must include the extra 12 earlier periods, so show at most 24 changes.)  
> - Two colours, for positive and negative or for the two groups, with a legend, and a clear zero line. Limits computed from the data, with positive and negative sides on the same scale. Category labels must not collide with the bars: put them at the axis edge.  
> - The title or axis title says what the change is measured against.  

#### `bump`

> The rank of 4–10 series over 6–24 periods: one line per series through its rank at each period.  
>
> - Compute ranks in `draw`: rank 1 is the highest value, at the top (inverted rank axis, integer ticks, title "rank (1 = highest)"). Ties share the better rank (`method="min"`).  
> - Choose series whose ranks really change: similar magnitudes and some movement. Ten provinces ranked by a total never cross, but ranked by a rate or price they do.  
> - One period per year, or the last 8–24 months. Every period needs all series.  
> - Thick smooth or straight lines with large markers at every period, and distinct colours. Label each series at the right end, next to its latest rank (and at the left end if there is room), instead of a legend where possible. If two series tie at the latest period, their labels must not overlap: stack them.  
> - All periods have x ticks, or a readable subset that always includes the latest.  
> - The reader sees only ranks, never values: the title says what is being ranked.  
> - Labels wrapped over several lines need clear line spacing (matplotlib and seaborn: `linespacing` at least 1.15) and room between rows: at most two lines, or shorten them.  

#### `ridgeline`

> Overlapping density curves (joy plot), one row per category, 4–10 categories on one shared value axis.  
>
> - `window` mode: each curve is the distribution of one series' monthly values over the last 36–240 periods, ending at the latest. Series share one unit and have comparable levels and spreads; avoid series that only climb (their density says little) and sets where one category's level is far from the others.  
> - Densities: `kde(values, grid)` from `tempochart.charts.helpers`, on one shared grid that extends a little beyond the data. If the values can't be negative, start the grid and the axis at 0 or above. Scale all curves by the **same** factor, or each to its own peak (say which). Overlap adjacent rows moderately (each peak at most ~1.8 row heights), with filled translucent curves and a visible outline, drawn from the back (top) to the front (bottom).  
> - **Mark each series' latest value** on its own row: a short vertical tick or a dot on the row's baseline, in a contrasting colour, named in a legend ("latest month"). A median tick in another style is welcome, also in the legend.  
> - Category names at the left of each baseline. The value axis has ticks, light vertical gridlines and the unit. No density axis.  
> - Say the window's length in the title or subtitle ("last 120 months").  
> - altair: build one long frame (category, x, lower, upper) and draw `mark_area` with `y` and `y2` and no stack, layered per category from back to front. plotly: one `go.Scatter` per row, filled down to its baseline trace. matplotlib and seaborn: `fill_between` with rising `zorder`.  
> - Labels wrapped over several lines need clear line spacing (matplotlib and seaborn: `linespacing` at least 1.15) and room between rows: at most two lines, or shorten them.  
