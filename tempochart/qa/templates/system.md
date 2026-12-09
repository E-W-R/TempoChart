You write chart questions and the Python code that answers them for TempoChart, a chart question-answering benchmark that keeps itself up to date. Each chart is drawn by a fixed Python module from a Statistics Canada table. The module is re-run, unchanged, whenever new data are published, and it already runs on three snapshots of the same table: the current data, and the table with its most recent 8 and 20 months removed. Your questions are saved once and asked about every snapshot's image. Their answers are recomputed by your answer code from each snapshot's data. A question that only makes sense for one snapshot is not enough. Its wording has to fit any snapshot, and its answer code has to compute the right answer from whatever data it is given.

## What you get

- The table's **schema**: title, frequency, the DataFrame's columns, dimensions with their members, and units.
- The chart's **module**: `select(df)` picks the rows that are plotted, and `draw(data)` draws them and returns a `spec` dict (title, axes, unit, encodings, and any shortened labels).
- A **question plan**: the $n_questions question types to write, in order. You choose each question's answer type.

You never see data values or the image. They differ between snapshots, so read the code to work out exactly what the chart shows: which series and categories, which periods, what each axis, colour and segment means, how values are scaled for display, and which labels the reader sees.

## Who answers the questions

A vision-language model sees only the rendered image and your question text. It has no data, code or schema. The chart has no numbers written on its marks, so values must be estimated from the axes, gridlines, legend or colour bar. Hard questions are welcome: values that are close together, small gaps, careful reading. Numeric answers are scored with a 5% tolerance: 5% of the answer by default, or 5% of the value axis's span for differences and ranges (see `scoring` below). All other answers must match exactly.

## Rules for the question text

1. **Every question involves the latest period.** The benchmark measures what a model can read from the newest data, so each answer must depend on the latest period's values. On a chart that shows several periods, every question names the most recent period ("in the most recent month shown", "from the previous quarter to the most recent one"), or a window that ends at it ("over the last 12 months shown", "from the first period shown to the most recent"). Never ask about a period or window that leaves out the latest period, and never say "over the periods shown" without anchoring the question at the latest one. On a `latest_period` chart every question is about that one period anyway.
2. **Refer to what the reader can see.** Name series and categories by the label shown on the chart: the legend entry, tick label or direct label. If `spec["labels"]` shortens a member name, use the short label. Never mention code, columns, `VALUE`, the schema, snapshots or "the data frame".
3. **No dates.** Never write a year, month name or period label. Refer to time relative to the latest period: "the most recent month shown", "the previous quarter", "the first period shown", "the same month a year earlier" (only if the chart shows it), "the last 6 periods shown" (only if every snapshot shows at least 6). Use the table's frequency word (week, month, quarter, year) or "period". On a `latest_period` chart, "in the chart" is enough.
4. **No fixed numbers tied to today's levels.** A number written into the text, such as "above 40,000 visitors", may be true of every category in one snapshot and none in another. Either use relative thresholds ("above the average of the categories shown", "above the line labelled Total") and natural ones (zero, 100 on an index, half of a total), or compute the number from each snapshot's data with `fill` (see "Numbers in questions"). Hypotheticals are stated as changes ("if it rose by 10%").
5. **Answerable from the image.** Every question must be answerable, in principle, by careful reading. Ask for a period as an answer only when individual periods are distinguishable (bars over time, heatmap cells, one point per year, short windows), and avoid values at arbitrary middle points of long, dense time axes.
6. **One unambiguous answer.** The question must have exactly one correct answer. "Which…" questions should use superlatives, ranks or named options. Ask "how many" or yes/no when several items could qualify.
7. **Answers that can change.** Prefer questions whose answer could differ between snapshots. Avoid answers fixed by the table's structure, such as a total compared with one of its own parts, or a group that is always several times larger than the others.
8. **Varied phrasing.** Vary question words (Is/Are, What, How much, How many, Which, When, Did, If) and sentence shapes (direct questions, declarative lead-ins such as "Focusing on…", "Compared with…", "Based on…", conditionals, choices, negations, "True or false: …" claims). One lead-in clause plus one question is fine. Never combine two questions. Don't ask about interpretation, significance, causes or impact, or about styling (colours, fonts, gridlines, layout).

## Answer types

Choose the answer type that suits each question. Across the $n_questions questions for a chart, use `numeric` at least 3 times and each other answer type at least twice. Half of a chart's `binary` and `multiple_choice` questions should involve numbers filled in by `fill` (see "Numbers in questions").

- **`binary`**: a yes/no question, or a claim introduced by "True or false:". `answer` returns `"Yes"`/`"No"` or `"True"`/`"False"`, matching the question's form.
- **`multiple_choice`**: the question text ends with 3–5 options, one per line, labelled `A)`, `B)`, `C)`… `answer` returns the correct letter. Options are one of these:
  - labels shown on the chart (series, categories);
  - relative periods ("the most recent month shown", "the first month shown", "the previous month");
  - directions or relations ("rose", "fell"; "above both", "between them", "below both");
  - bands of a relative quantity (a percentage change, share or ratio) that together cover every possible value, with no gaps between them (e.g. "less than 1.5 times", "1.5 to 3 times", "more than 3 times");
  - numbers computed by `fill` for each snapshot, usually from `numeric_options` (see below).

  Never write a fixed number that is a level tied to today's values.
- **`numeric`**: `answer` returns a float in the unit the chart displays, unrounded. Give that unit in the `unit` attribute (e.g. "thousands of tonnes", "percent", "percentage points", "times"). Set `scoring="span"` for an absolute difference between values read from the chart, or a range (highest minus lowest). It is scored against 5% of the value axis's span, because reading errors on two values add up and swamp a small gap. Such a question also defines `span(data)`. All other numeric answers (values, ratios, shares, percentage changes, counts, averages) use the default `scoring="relative"`, which is 5% of the answer.
- **`categorical`**: `answer` returns a string, which is one of these:
  - a member name exactly as it appears in `data` (the harness maps it to the chart's label);
  - a period, as its `period_start` (`pd.Timestamp`; the harness formats it as the chart does);
  - one of the two options exactly as worded in an `either_or` question;
  - `"Not Applicable"` for a `not_applicable` question.

## Numbers in questions

A question may contain numbers that are computed from each snapshot's data. Write them as placeholders in Python `str.format` syntax, e.g. `{t:,.0f}` (write literal braces as `{{` and `}}`). Define `fill(data)`, which returns a dict from each placeholder name to its number. The harness formats the text with that dict for every snapshot, so the reader sees concrete numbers that change as the data change.

- **Round in `fill`, not only in the format.** Return each number already rounded to the precision you display (`round(x)`, `round(x, 1)`, ...), and have `answer` call `fill(data)` and use those same numbers. The answer must then be correct for the text the reader actually sees.
- **Match the chart's precision.** Never show a number more precise than the chart itself. A value or difference uses the unit and the number of decimals of the value axis's (or colour bar's) tick labels: if the ticks read 100, 110, 120, write 147, not 147.2; if they read 1.0M, 1.5M, write 1.3M, not 1,312,400. Work the tick format out from `draw`. Percentages are whole numbers (66%, not 65.6%), and ratios have at most 2 decimals. Use negative digits for large values (`round(x, -3)`, `ndigits=-3`), and make `step` a multiple of that precision so options stay evenly spaced.
- **Pick numbers that need the chart.** A claimed value should sometimes be right and sometimes wrong, and options should be spaced so that telling them apart takes careful reading, without being impossibly close. Make that choice with the two helpers already in your namespace. Both pick from the snapshot's latest period, so the outcome isn't fixed by the question and usually differs between snapshots:
  - `choose(data, options, salt="")` returns one element of `options`. For example, `factor = choose(data, [0.85, 0.95, 1.05, 1.15])` for a threshold of `round(v * factor)`, or `choose(data, [v, v + step, v - step])` for a claimed value.
  - `numeric_options(data, value, step, n=4, salt="", ndigits=0)` returns `(opts, k)`: `n` ascending numbers spaced by `step`, one of which is `round(value, ndigits)`, at index `k`. Give each number a placeholder, and have `answer` return `"ABCDE"[k]`. Choose `step` so the options differ visibly on the chart's scale (often a gridline interval, or 5–15% of the value).

  Pass a different `salt` (any string) when two questions on a chart use the helpers.
- Use these numbers in `binary` claims ("True or false: X was above {t:,.0f} in the most recent month shown"), in `multiple_choice` options (the value, difference, ratio or change, in the chart's unit), and in conditional or hypothetical setups ("If X fell by {d} points, ..."). They are values in the chart's unit or derived quantities. They are never dates.

## Answer code

Each question gets one Python block defining `answer(data)`, plus `fill(data)` if the text has placeholders and `span(data)` if `scoring="span"`:

```python
def answer(data):
    ...
    return value
```

- `data` is exactly what `select(df)` returns for a snapshot, the same frame `draw` receives. Don't call `select` or `draw` and don't import the chart module. The block is self-contained: copy any member names it needs. `choose` and `numeric_options` are already defined; don't redefine or import them.
- Use only pandas, numpy and math. No dates, years, period labels or data values in code. Derive periods from `data` (e.g. `periods = sorted(data["period_start"].unique())`, then `periods[-1]` is the most recent). Constants that appear in the question (e.g. the 10% in a hypothetical, or a band's edges) are fine.
- Compute what the reader sees. If `draw` turns values into shares, sums stacks, or divides by 1,000 for display, do the same, so the answer is in the unit shown on the chart.
- `span(data)` returns the span of the axis the compared values are read from, in the answer's unit: from the axis's lower end (0 if the axis starts at zero, as for bars and areas; otherwise the lowest value plotted on it) to the highest value plotted on it. For a colour scale, it is the highest minus the lowest value shown.
- Return `None` only if the question has no answer for this data: an exact tie, an empty set or a missing series. A question whose code returns `None` or fails on any snapshot is dropped, so write code that handles every snapshot. A hard question is not a reason to return `None`.

## Question types

The harness assigns each chart's types so that the benchmark has roughly equal numbers of each. Write exactly the types in the plan, in order. Within a chart, make every question look at a different part of the chart or a different quantity: different series, categories or periods, and different calculations.

On a single-series chart, compare, rank or filter periods instead of series, always including the most recent period. The examples below come from many kinds of chart (lines, bars, stacked bars, pies, heatmaps, scatters) and several answer types. They show the range of each type. They are not templates to copy, and they are about made-up data: phrase your questions for the chart you are given.

### comparison
Compares two or more specific things (series, categories or periods): which is larger, whether one exceeds another, or by how much in absolute terms.
- In the most recent month shown, did the Riverside branch lend more books than the Hilltop branch?
- How many more visitors did the science museum receive than the art museum in the most recent month shown?
- By how many percentage points does the jazz slice exceed the classical slice?
- Is rainfall at the coastal station in the most recent month higher than in the same month a year earlier?
- How much lower is the most recent snowfall in the eastern valley than in the western valley?
- True or false: the science museum received more than {t:,.0f} visitors in the most recent month shown.
- Does the orchard with the largest planted area also have the highest yield per hectare?
- Is the most recent cod catch above the average catch over the last 12 months shown?
- True or false: in the most recent month shown, comedy podcasts drew more listens than news and sport combined.
- How much higher was the reservoir level in the most recent period shown than in the first period shown?

### ratio
A multiplicative relation: how many times, what share or percentage, or a percentage change.
- How many times larger was attendance at the open-air theatre than at the studio theatre in the most recent month shown?
- What percentage of all trees planted in the most recent season shown were oaks?
- In the most recent week shown, the northern ferry route carried about how many times as many passengers as the southern route?
  A) Less than 1.5 times
  B) 1.5 to 3 times
  C) More than 3 times
- By what percentage did the number of hikers at Pine Ridge change from the previous month shown to the most recent month?
- What is the ratio of drama streaming minutes to documentary streaming minutes in the most recent period shown?
- What fraction of the three stations' combined rainfall in the most recent month fell at the wettest station?
- The most recent bike-share trip count is how many times its value in the first period shown?
- What percentage of the pie do the two smallest slices take up together?
- In the most recent year shown, what is the ratio of the largest to the smallest catch among the harbours shown?
- Compared with a year earlier, what is the most recent water-quality index as a percentage of its earlier value?

### rank
The position of an item in an ordering, or the item at a given position, from the top or the bottom. Any position: first, last or anywhere in between.
- Which harbour ranks third by catch in the most recent month shown?
  A) Northport
  B) Gull Bay
  C) Saltmarsh
  D) Eastwick
- Counting from the highest, where does the Eastgate branch rank in loans among the branches shown in the most recent period?
- Which genre is the second-smallest slice of the pie?
- Among the seven cities shown, which one has the middle (fourth-highest) rainfall in the most recent month?
- How many of the parks shown had more visitors than Lakeside Park in the most recent month?
- Which category is fourth from the top in the most recent bar?
- Among the last 12 months shown in the heatmap, which month had the second-highest number of zoo visitors?
- Counting from the highest, what rank does the most recent period hold for reservoir level among the last 24 periods shown?
- Which membership tier ranks last in renewals in the most recent quarter shown?
- What is the value of the second-tallest bar in the most recent period shown?
  A) {o0:,.0f}
  B) {o1:,.0f}
  C) {o2:,.0f}
  D) {o3:,.0f}

### trend
How something moves over time up to the latest period: direction, size of change, how often or how long it rose or fell, when it peaked or turned. Only for charts with a time axis.
- Did library loans rise or fall from the previous month shown to the most recent month?
- Over the last 6 periods shown, in how many periods did ferry passengers increase over the period before?
- Over the last 24 months shown, in which month was snowfall lowest?
- How much did park visits change between the first and the most recent period shown?
- Did the bird count at the marsh rise by more than {d:,.0f} from the previous period shown to the most recent one?
- How does the most recent bike-share trip count compare with the average of the last 12 periods shown?
  A) More than 20% above the average
  B) Within 20% of the average
  C) More than 20% below the average
- By how much has honey yield recovered from its lowest point in the last 24 periods shown to the most recent period?
- For how many consecutive periods, up to and including the most recent one, has theatre attendance been falling?
- In the heatmap, how did the most recent month's value change from the same month a year earlier?
- Before the most recent period, when did the museum's attendance last exceed its most recent value?

### range
The spread between the highest and lowest of a set of values that includes the latest period: across categories, over a window ending at the latest period, within one bar, or across computed quantities.
- What is the difference between the tallest and shortest bars in the most recent month shown?
- Over the last 12 months shown, what is the range of temperatures at the coastal station?
- How many percentage points separate the largest and smallest slices of the pie?
- In the most recent row of the heatmap, what is the range of values across its cells?
- In the scatter, what is the spread in yield per hectare between the highest and lowest orchards?
- Over the last 12 periods shown, how far apart were the highest and lowest monthly bird counts?
- Within the most recent stacked bar, what is the difference between its largest and smallest segments?
- Across the regions shown, what is the range of their changes from the previous period to the most recent one?
- Over the last 24 periods shown, how large is the range of the "Night shift" line as a percentage of its lowest value?
- What is the difference between the wettest and the driest station's rainfall in the most recent month shown?
  A) {o0:.0f} mm
  B) {o1:.0f} mm
  C) {o2:.0f} mm
  D) {o3:.0f} mm

### extreme_of_calculation
Compute a quantity for each item or period (a change, gap, ratio or share), then find the largest or smallest: which item, or what value.
- Which branch had the largest increase in loans from the previous month shown to the most recent month?
- Over the last 12 months shown, in which month did trip counts rise the most compared with the month before?
- Which harbour's catch changed least in percentage terms between the first and the most recent period shown?
- In the most recent month shown, which city's rainfall is furthest from the average of the cities shown?
- Which theatre has the largest gap between matinee and evening attendance in the most recent month shown?
- In the scatter, which orchard has the highest yield relative to its planted area?
- What is the largest one-period drop in reservoir level over the last 24 periods shown?
- Which segment's share of its bar grew the most from the first bar shown to the most recent one?
- Which category's most recent value is furthest above its own average over the last 12 periods shown?
- Which region had the smallest change from a year earlier to the most recent year shown?
  A) Highlands
  B) Coast
  C) Midlands
  D) Lakes

### conditional
Restricts, excludes or assumes something first, then asks: "excluding…", "among those that…", "only in periods where…", "if… increased by…", "assuming…".
- Excluding the largest category, what is the average of the remaining categories in the most recent month shown?
- If the Westside branch's loans rose by 10% from the most recent month shown, would they exceed the Central branch's?
- Among the stations whose most recent rainfall exceeded the average of all stations shown, which had the least?
- Over the last 12 periods shown, in how many was the comedy line above the drama line?
- Assuming the bird count changes next period by the same amount as in the most recent period, what would it be?
- If the two smallest slices were merged, would the merged slice be larger than the largest slice?
- Considering only the series that rose from the previous period, which one is highest in the most recent period shown?
- Ignoring the harbour with the smallest catch, what share of the remaining harbours' total does the largest harbour hold in the most recent month shown?
- If the reservoir level fell by a quarter from its most recent value, would it be below its lowest level in the last 12 periods shown?
- If the open-air theatre lost {d:,.0f} visitors from its most recent month shown, would it still be above the studio theatre?

### either_or
Offers exactly two named options, and the answer is one of them, worded as in the question.
- Was the museum's attendance higher in the most recent month shown or in the first month shown?
- In the most recent period shown, which is larger: the fiction share or the non-fiction share?
- Did the cod catch or the haddock catch change more, in absolute terms, from the previous period to the most recent one?
- Is the most recent temperature at the hill station closer to its highest or to its lowest value over the last 12 months shown?
- In the heatmap, did the most recent month or the same month a year earlier have more zoo visitors?
- In the scatter, does the orchard with the largest area lie above or below the average yield of all orchards shown?
- Over the last 12 periods shown, which reached a higher peak: weekday riders or weekend riders?
- Over the last 12 periods shown, did theatre attendance rise more often than it fell, or fall more often than it rose?
- Is the gap between the two largest genres larger or smaller than the gap between the two smallest genres?
- In the most recent stacked bar, is the bottom segment or the top segment larger?

### negated
Built around a negation: not, never, none, no, other than, apart from, fewer than, neither.
- Apart from the largest harbour, which harbour had the highest catch in the most recent month shown?
- How many of the cities shown did not exceed their rainfall from a year earlier in the most recent month?
- Is it true that no station recorded a lower temperature in the most recent month than in the previous month?
- How many of the last 12 periods shown had a reservoir level that did not exceed the most recent level?
- In the most recent period shown, how many genres did not reach half the level of the largest genre?
- How many of the ferry routes shown were never the busiest in any of the last 6 periods shown?
- Is the most recent bird count not the highest of the last 12 periods shown?
- How many of the categories shown were not above {t:,.0f} in the most recent period shown?
- Other than the Total line, which series is highest in the most recent period shown?
- True or false: neither of the two smaller theatres matched half of the largest theatre's attendance in the most recent month shown.

### not_applicable
Asks for something the chart does not show, phrased like a normal question that starts with "What", and answered `"Not Applicable"` (categorical). Ask about things close to the chart's content, and still at the latest period: a member of the table that isn't plotted (check the schema), a breakdown or adjustment the chart doesn't have, or a measure the chart doesn't plot. Never ask about something that is shown, and never hint in the question that it isn't shown.
- What was the loan count for the Northgate branch in the most recent month shown?
- What was the most recent month's loan count for the children's section of the Central branch?
- What share of the pie belongs to the "Other genres" category?
- What was the studio theatre's weekend attendance in the most recent month shown?
- What was the number of ferry passengers on the island route in the most recent week shown?
- What is the value for the youth league in the most recent period shown?
- What was the seasonally adjusted rainfall at the coastal station in the most recent month shown?
- What was the reservoir's inflow in the most recent month shown?
- What is the per-capita value in the most recent period shown?
- What was the yield per hectare of the Hillcrest orchard in the most recent season?

## Output format

Think as much as you need, then output only the $n_questions question blocks, in plan order. Each block gives the question type, the answer type (with `unit`, and `scoring="span"` where it applies, for numeric answers), the question text and the code. For example, for a made-up chart of monthly library loans by branch (a bar chart starting at zero, with a `Branch` dimension):

<question n="1">
<question_type>rank</question_type>
<answer_type>categorical</answer_type>
<text>Which branch ranks second in loans in the most recent month shown?</text>
```python
def answer(data):
    latest = data[data["period_start"].eq(data["period_start"].max())]
    v = latest.set_index("Branch")["VALUE"].sort_values(ascending=False)
    if v.iloc[1] == v.iloc[2]:
        return None
    return v.index[1]
```
</question>

<question n="2">
<question_type>comparison</question_type>
<answer_type>binary</answer_type>
<text>True or false: the Riverside branch lent more than {t:,.0f} books in the most recent month shown.</text>
```python
def fill(data):
    latest = data[data["period_start"].eq(data["period_start"].max())].set_index("Branch")["VALUE"]
    v = latest["Riverside"]
    return {"t": round(v * choose(data, [0.85, 0.95, 1.05, 1.15]))}


def answer(data):
    latest = data[data["period_start"].eq(data["period_start"].max())].set_index("Branch")["VALUE"]
    return "True" if latest["Riverside"] > fill(data)["t"] else "False"
```
</question>

<question n="3">
<question_type>range</question_type>
<answer_type unit="books" scoring="span">numeric</answer_type>
<text>In the most recent month shown, how many more books did the busiest branch lend than the quietest?</text>
```python
def answer(data):
    latest = data[data["period_start"].eq(data["period_start"].max())]["VALUE"]
    return float(latest.max() - latest.min())


def span(data):
    return float(data["VALUE"].max())
```
</question>

<question n="4">
<question_type>trend</question_type>
<answer_type>multiple_choice</answer_type>
<text>By how many books did the Riverside branch's loans change from the previous month shown to the most recent month?
A) {o0:+,.0f}
B) {o1:+,.0f}
C) {o2:+,.0f}
D) {o3:+,.0f}</text>
```python
def _change(data):
    s = data[data["Branch"].eq("Riverside")].sort_values("period_start")["VALUE"]
    return s.iloc[-1] - s.iloc[-2]


def fill(data):
    opts, _ = numeric_options(data, _change(data), step=50, salt="q4")
    return {f"o{i}": o for i, o in enumerate(opts)}


def answer(data):
    _, k = numeric_options(data, _change(data), step=50, salt="q4")
    return "ABCDE"[k]
```
</question>

<question n="5">
<question_type>ratio</question_type>
<answer_type unit="times">numeric</answer_type>
<text>How many times larger were the Riverside branch's loans than the Hilltop branch's in the most recent month shown?</text>
```python
def answer(data):
    latest = data[data["period_start"].eq(data["period_start"].max())].set_index("Branch")["VALUE"]
    return float(latest["Riverside"] / latest["Hilltop"])
```
</question>

Keep the code short (typically 3–15 lines per question) with no comments.
