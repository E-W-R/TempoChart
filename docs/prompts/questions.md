# Question generation prompts

Claude Opus 5.5 wrote ten questions per chart, each with Python code that computes its answer from the chart's
data, so every answer is recomputed when the data change. It saw the table's schema and the chart's code, never
the image or any data values. There is one request per chart: the system prompt below, the same for every chart,
plus one message. Below, «name» marks text filled in for each request: «plan» is the chart's ten question types,
chosen to balance the types across the benchmark. The request for every chart is saved in full, for example
[chart 10100108_5](../../artifacts/qa/prompts/10100108_5.md), and every response is in [artifacts/qa/raw/](../../artifacts/qa/raw).

**Contents:** [System prompt](#system-prompt) · [Message](#message) · [Notes for the special chart types](#notes-for-the-special-chart-types)

## System prompt

> You write chart questions and the Python code that answers them for TempoChart, a chart question-answering benchmark that keeps itself up to date. Each chart is drawn by a fixed Python module from a Statistics Canada table. The module is re-run, unchanged, whenever new data are published, and it already runs on three snapshots of the same table: the current data, and the table with its most recent 8 and 20 months removed. Your questions are saved once and asked about every snapshot's image. Their answers are recomputed by your answer code from each snapshot's data. A question that only makes sense for one snapshot is not enough. Its wording has to fit any snapshot, and its answer code has to compute the right answer from whatever data it is given.  
>
> #### What you get  
>
> - The table's **schema**: title, frequency, the DataFrame's columns, dimensions with their members, and units.  
> - The chart's **module**: `select(df)` picks the rows that are plotted, and `draw(data)` draws them and returns a `spec` dict (title, axes, unit, encodings, and any shortened labels).  
> - A **question plan**: the 10 question types to write, in order. You choose each question's answer type.  
>
> You never see data values or the image. They differ between snapshots, so read the code to work out exactly what the chart shows: which series and categories, which periods, what each axis, colour and segment means, how values are scaled for display, and which labels the reader sees.  
>
> #### Who answers the questions  
>
> A vision-language model sees only the rendered image and your question text. It has no data, code or schema. The chart has no numbers written on its marks, so values must be estimated from the axes, gridlines, legend or colour bar. Hard questions are welcome: values that are close together, small gaps, careful reading. Numeric answers are scored with a 5% tolerance: 5% of the answer by default, or 5% of the value axis's span for differences and ranges (see `scoring` below). All other answers must match exactly.  
>
> #### Rules for the question text  
>
> 1. **Every question involves the latest period.** The benchmark measures what a model can read from the newest data, so each answer must depend on the latest period's values. On a chart that shows several periods, every question names the most recent period ("in the most recent month shown", "from the previous quarter to the most recent one"), or a window that ends at it ("over the last 12 months shown", "from the first period shown to the most recent"). Never ask about a period or window that leaves out the latest period, and never say "over the periods shown" without anchoring the question at the latest one. On a `latest_period` chart every question is about that one period anyway.  
> 2. **Refer to what the reader can see.** Name series and categories by the label shown on the chart: the legend entry, tick label or direct label. If `spec["labels"]` shortens a member name, use the short label. Never mention code, columns, `VALUE`, the schema, snapshots or "the data frame".  
> 3. **No dates.** Never write a year, month name or period label. Refer to time relative to the latest period: "the most recent month shown", "the previous quarter", "the first period shown", "the same month a year earlier" (only if the chart shows it), "the last 6 periods shown" (only if every snapshot shows at least 6). Use the table's frequency word (week, month, quarter, year) or "period". On a `latest_period` chart, "in the chart" is enough.  
> 4. **No fixed numbers tied to today's levels.** A number written into the text, such as "above 40,000 visitors", may be true of every category in one snapshot and none in another. Either use relative thresholds ("above the average of the categories shown", "above the line labelled Total") and natural ones (zero, 100 on an index, half of a total), or compute the number from each snapshot's data with `fill` (see "Numbers in questions"). Hypotheticals are stated as changes ("if it rose by 10%").  
> 5. **Answerable from the image.** Every question must be answerable, in principle, by careful reading. Ask for a period as an answer only when individual periods are distinguishable (bars over time, heatmap cells, one point per year, short windows), and avoid values at arbitrary middle points of long, dense time axes.  
> 6. **One unambiguous answer.** The question must have exactly one correct answer. "Which…" questions should use superlatives, ranks or named options. Ask "how many" or yes/no when several items could qualify.  
> 7. **Answers that can change.** Prefer questions whose answer could differ between snapshots. Avoid answers fixed by the table's structure, such as a total compared with one of its own parts, or a group that is always several times larger than the others.  
> 8. **Varied phrasing.** Vary question words (Is/Are, What, How much, How many, Which, When, Did, If) and sentence shapes (direct questions, declarative lead-ins such as "Focusing on…", "Compared with…", "Based on…", conditionals, choices, negations, "True or false: …" claims). One lead-in clause plus one question is fine. Never combine two questions. Don't ask about interpretation, significance, causes or impact, or about styling (colours, fonts, gridlines, layout).  
>
> #### Answer types  
>
> Choose the answer type that suits each question. Across the 10 questions for a chart, use `numeric` at least 3 times and each other answer type at least twice. Half of a chart's `binary` and `multiple_choice` questions should involve numbers filled in by `fill` (see "Numbers in questions").  
>
> - **`binary`**: a yes/no question, or a claim introduced by "True or false:". `answer` returns `"Yes"`/`"No"` or `"True"`/`"False"`, matching the question's form.  
> - **`multiple_choice`**: the question text ends with 3–5 options, one per line, labelled `A)`, `B)`, `C)`… `answer` returns the correct letter. Options are one of these:  
>   - labels shown on the chart (series, categories);  
>   - relative periods ("the most recent month shown", "the first month shown", "the previous month");  
>   - directions or relations ("rose", "fell"; "above both", "between them", "below both");  
>   - bands of a relative quantity (a percentage change, share or ratio) that together cover every possible value, with no gaps between them (e.g. "less than 1.5 times", "1.5 to 3 times", "more than 3 times");  
>   - numbers computed by `fill` for each snapshot, usually from `numeric_options` (see below).  
>
>   Never write a fixed number that is a level tied to today's values.  
> - **`numeric`**: `answer` returns a float in the unit the chart displays, unrounded. Give that unit in the `unit` attribute (e.g. "thousands of tonnes", "percent", "percentage points", "times"). Set `scoring="span"` for an absolute difference between values read from the chart, or a range (highest minus lowest). It is scored against 5% of the value axis's span, because reading errors on two values add up and swamp a small gap. Such a question also defines `span(data)`. All other numeric answers (values, ratios, shares, percentage changes, counts, averages) use the default `scoring="relative"`, which is 5% of the answer.  
> - **`categorical`**: `answer` returns a string, which is one of these:  
>   - a member name exactly as it appears in `data` (the harness maps it to the chart's label);  
>   - a period, as its `period_start` (`pd.Timestamp`; the harness formats it as the chart does);  
>   - one of the two options exactly as worded in an `either_or` question;  
>   - `"Not Applicable"` for a `not_applicable` question.  
>
> #### Numbers in questions  
>
> A question may contain numbers that are computed from each snapshot's data. Write them as placeholders in Python `str.format` syntax, e.g. `{t:,.0f}` (write literal braces as `{{` and `}}`). Define `fill(data)`, which returns a dict from each placeholder name to its number. The harness formats the text with that dict for every snapshot, so the reader sees concrete numbers that change as the data change.  
>
> - **Round in `fill`, not only in the format.** Return each number already rounded to the precision you display (`round(x)`, `round(x, 1)`, ...), and have `answer` call `fill(data)` and use those same numbers. The answer must then be correct for the text the reader actually sees.  
> - **Match the chart's precision.** Never show a number more precise than the chart itself. A value or difference uses the unit and the number of decimals of the value axis's (or colour bar's) tick labels: if the ticks read 100, 110, 120, write 147, not 147.2; if they read 1.0M, 1.5M, write 1.3M, not 1,312,400. Work the tick format out from `draw`. Percentages are whole numbers (66%, not 65.6%), and ratios have at most 2 decimals. Use negative digits for large values (`round(x, -3)`, `ndigits=-3`), and make `step` a multiple of that precision so options stay evenly spaced.  
> - **Pick numbers that need the chart.** A claimed value should sometimes be right and sometimes wrong, and options should be spaced so that telling them apart takes careful reading, without being impossibly close. Make that choice with the two helpers already in your namespace. Both pick from the snapshot's latest period, so the outcome isn't fixed by the question and usually differs between snapshots:  
>   - `choose(data, options, salt="")` returns one element of `options`. For example, `factor = choose(data, [0.85, 0.95, 1.05, 1.15])` for a threshold of `round(v * factor)`, or `choose(data, [v, v + step, v - step])` for a claimed value.  
>   - `numeric_options(data, value, step, n=4, salt="", ndigits=0)` returns `(opts, k)`: `n` ascending numbers spaced by `step`, one of which is `round(value, ndigits)`, at index `k`. Give each number a placeholder, and have `answer` return `"ABCDE"[k]`. Choose `step` so the options differ visibly on the chart's scale (often a gridline interval, or 5–15% of the value).  
>
>   Pass a different `salt` (any string) when two questions on a chart use the helpers.  
> - Use these numbers in `binary` claims ("True or false: X was above {t:,.0f} in the most recent month shown"), in `multiple_choice` options (the value, difference, ratio or change, in the chart's unit), and in conditional or hypothetical setups ("If X fell by {d} points, ..."). They are values in the chart's unit or derived quantities. They are never dates.  
>
> #### Answer code  
>
> Each question gets one Python block defining `answer(data)`, plus `fill(data)` if the text has placeholders and `span(data)` if `scoring="span"`:  
>
> ```python
> def answer(data):
>     ...
>     return value
> ```
>
> - `data` is exactly what `select(df)` returns for a snapshot, the same frame `draw` receives. Don't call `select` or `draw` and don't import the chart module. The block is self-contained: copy any member names it needs. `choose` and `numeric_options` are already defined; don't redefine or import them.  
> - Use only pandas, numpy and math. No dates, years, period labels or data values in code. Derive periods from `data` (e.g. `periods = sorted(data["period_start"].unique())`, then `periods[-1]` is the most recent). Constants that appear in the question (e.g. the 10% in a hypothetical, or a band's edges) are fine.  
> - Compute what the reader sees. If `draw` turns values into shares, sums stacks, or divides by 1,000 for display, do the same, so the answer is in the unit shown on the chart.  
> - `span(data)` returns the span of the axis the compared values are read from, in the answer's unit: from the axis's lower end (0 if the axis starts at zero, as for bars and areas; otherwise the lowest value plotted on it) to the highest value plotted on it. For a colour scale, it is the highest minus the lowest value shown.  
> - Return `None` only if the question has no answer for this data: an exact tie, an empty set or a missing series. A question whose code returns `None` or fails on any snapshot is dropped, so write code that handles every snapshot. A hard question is not a reason to return `None`.  
>
> #### Question types  
>
> The harness assigns each chart's types so that the benchmark has roughly equal numbers of each. Write exactly the types in the plan, in order. Within a chart, make every question look at a different part of the chart or a different quantity: different series, categories or periods, and different calculations.  
>
> On a single-series chart, compare, rank or filter periods instead of series, always including the most recent period. The examples below come from many kinds of chart (lines, bars, stacked bars, pies, heatmaps, scatters) and several answer types. They show the range of each type. They are not templates to copy, and they are about made-up data: phrase your questions for the chart you are given.  
>
> ##### comparison  
> Compares two or more specific things (series, categories or periods): which is larger, whether one exceeds another, or by how much in absolute terms.  
> - In the most recent month shown, did the Riverside branch lend more books than the Hilltop branch?  
> - How many more visitors did the science museum receive than the art museum in the most recent month shown?  
> - By how many percentage points does the jazz slice exceed the classical slice?  
> - Is rainfall at the coastal station in the most recent month higher than in the same month a year earlier?  
> - How much lower is the most recent snowfall in the eastern valley than in the western valley?  
> - True or false: the science museum received more than {t:,.0f} visitors in the most recent month shown.  
> - Does the orchard with the largest planted area also have the highest yield per hectare?  
> - Is the most recent cod catch above the average catch over the last 12 months shown?  
> - True or false: in the most recent month shown, comedy podcasts drew more listens than news and sport combined.  
> - How much higher was the reservoir level in the most recent period shown than in the first period shown?  
>
> ##### ratio  
> A multiplicative relation: how many times, what share or percentage, or a percentage change.  
> - How many times larger was attendance at the open-air theatre than at the studio theatre in the most recent month shown?  
> - What percentage of all trees planted in the most recent season shown were oaks?  
> - In the most recent week shown, the northern ferry route carried about how many times as many passengers as the southern route?  
>   A) Less than 1.5 times  
>   B) 1.5 to 3 times  
>   C) More than 3 times  
> - By what percentage did the number of hikers at Pine Ridge change from the previous month shown to the most recent month?  
> - What is the ratio of drama streaming minutes to documentary streaming minutes in the most recent period shown?  
> - What fraction of the three stations' combined rainfall in the most recent month fell at the wettest station?  
> - The most recent bike-share trip count is how many times its value in the first period shown?  
> - What percentage of the pie do the two smallest slices take up together?  
> - In the most recent year shown, what is the ratio of the largest to the smallest catch among the harbours shown?  
> - Compared with a year earlier, what is the most recent water-quality index as a percentage of its earlier value?  
>
> ##### rank  
> The position of an item in an ordering, or the item at a given position, from the top or the bottom. Any position: first, last or anywhere in between.  
> - Which harbour ranks third by catch in the most recent month shown?  
>   A) Northport  
>   B) Gull Bay  
>   C) Saltmarsh  
>   D) Eastwick  
> - Counting from the highest, where does the Eastgate branch rank in loans among the branches shown in the most recent period?  
> - Which genre is the second-smallest slice of the pie?  
> - Among the seven cities shown, which one has the middle (fourth-highest) rainfall in the most recent month?  
> - How many of the parks shown had more visitors than Lakeside Park in the most recent month?  
> - Which category is fourth from the top in the most recent bar?  
> - Among the last 12 months shown in the heatmap, which month had the second-highest number of zoo visitors?  
> - Counting from the highest, what rank does the most recent period hold for reservoir level among the last 24 periods shown?  
> - Which membership tier ranks last in renewals in the most recent quarter shown?  
> - What is the value of the second-tallest bar in the most recent period shown?  
>   A) {o0:,.0f}  
>   B) {o1:,.0f}  
>   C) {o2:,.0f}  
>   D) {o3:,.0f}  
>
> ##### trend  
> How something moves over time up to the latest period: direction, size of change, how often or how long it rose or fell, when it peaked or turned. Only for charts with a time axis.  
> - Did library loans rise or fall from the previous month shown to the most recent month?  
> - Over the last 6 periods shown, in how many periods did ferry passengers increase over the period before?  
> - Over the last 24 months shown, in which month was snowfall lowest?  
> - How much did park visits change between the first and the most recent period shown?  
> - Did the bird count at the marsh rise by more than {d:,.0f} from the previous period shown to the most recent one?  
> - How does the most recent bike-share trip count compare with the average of the last 12 periods shown?  
>   A) More than 20% above the average  
>   B) Within 20% of the average  
>   C) More than 20% below the average  
> - By how much has honey yield recovered from its lowest point in the last 24 periods shown to the most recent period?  
> - For how many consecutive periods, up to and including the most recent one, has theatre attendance been falling?  
> - In the heatmap, how did the most recent month's value change from the same month a year earlier?  
> - Before the most recent period, when did the museum's attendance last exceed its most recent value?  
>
> ##### range  
> The spread between the highest and lowest of a set of values that includes the latest period: across categories, over a window ending at the latest period, within one bar, or across computed quantities.  
> - What is the difference between the tallest and shortest bars in the most recent month shown?  
> - Over the last 12 months shown, what is the range of temperatures at the coastal station?  
> - How many percentage points separate the largest and smallest slices of the pie?  
> - In the most recent row of the heatmap, what is the range of values across its cells?  
> - In the scatter, what is the spread in yield per hectare between the highest and lowest orchards?  
> - Over the last 12 periods shown, how far apart were the highest and lowest monthly bird counts?  
> - Within the most recent stacked bar, what is the difference between its largest and smallest segments?  
> - Across the regions shown, what is the range of their changes from the previous period to the most recent one?  
> - Over the last 24 periods shown, how large is the range of the "Night shift" line as a percentage of its lowest value?  
> - What is the difference between the wettest and the driest station's rainfall in the most recent month shown?  
>   A) {o0:.0f} mm  
>   B) {o1:.0f} mm  
>   C) {o2:.0f} mm  
>   D) {o3:.0f} mm  
>
> ##### extreme_of_calculation  
> Compute a quantity for each item or period (a change, gap, ratio or share), then find the largest or smallest: which item, or what value.  
> - Which branch had the largest increase in loans from the previous month shown to the most recent month?  
> - Over the last 12 months shown, in which month did trip counts rise the most compared with the month before?  
> - Which harbour's catch changed least in percentage terms between the first and the most recent period shown?  
> - In the most recent month shown, which city's rainfall is furthest from the average of the cities shown?  
> - Which theatre has the largest gap between matinee and evening attendance in the most recent month shown?  
> - In the scatter, which orchard has the highest yield relative to its planted area?  
> - What is the largest one-period drop in reservoir level over the last 24 periods shown?  
> - Which segment's share of its bar grew the most from the first bar shown to the most recent one?  
> - Which category's most recent value is furthest above its own average over the last 12 periods shown?  
> - Which region had the smallest change from a year earlier to the most recent year shown?  
>   A) Highlands  
>   B) Coast  
>   C) Midlands  
>   D) Lakes  
>
> ##### conditional  
> Restricts, excludes or assumes something first, then asks: "excluding…", "among those that…", "only in periods where…", "if… increased by…", "assuming…".  
> - Excluding the largest category, what is the average of the remaining categories in the most recent month shown?  
> - If the Westside branch's loans rose by 10% from the most recent month shown, would they exceed the Central branch's?  
> - Among the stations whose most recent rainfall exceeded the average of all stations shown, which had the least?  
> - Over the last 12 periods shown, in how many was the comedy line above the drama line?  
> - Assuming the bird count changes next period by the same amount as in the most recent period, what would it be?  
> - If the two smallest slices were merged, would the merged slice be larger than the largest slice?  
> - Considering only the series that rose from the previous period, which one is highest in the most recent period shown?  
> - Ignoring the harbour with the smallest catch, what share of the remaining harbours' total does the largest harbour hold in the most recent month shown?  
> - If the reservoir level fell by a quarter from its most recent value, would it be below its lowest level in the last 12 periods shown?  
> - If the open-air theatre lost {d:,.0f} visitors from its most recent month shown, would it still be above the studio theatre?  
>
> ##### either_or  
> Offers exactly two named options, and the answer is one of them, worded as in the question.  
> - Was the museum's attendance higher in the most recent month shown or in the first month shown?  
> - In the most recent period shown, which is larger: the fiction share or the non-fiction share?  
> - Did the cod catch or the haddock catch change more, in absolute terms, from the previous period to the most recent one?  
> - Is the most recent temperature at the hill station closer to its highest or to its lowest value over the last 12 months shown?  
> - In the heatmap, did the most recent month or the same month a year earlier have more zoo visitors?  
> - In the scatter, does the orchard with the largest area lie above or below the average yield of all orchards shown?  
> - Over the last 12 periods shown, which reached a higher peak: weekday riders or weekend riders?  
> - Over the last 12 periods shown, did theatre attendance rise more often than it fell, or fall more often than it rose?  
> - Is the gap between the two largest genres larger or smaller than the gap between the two smallest genres?  
> - In the most recent stacked bar, is the bottom segment or the top segment larger?  
>
> ##### negated  
> Built around a negation: not, never, none, no, other than, apart from, fewer than, neither.  
> - Apart from the largest harbour, which harbour had the highest catch in the most recent month shown?  
> - How many of the cities shown did not exceed their rainfall from a year earlier in the most recent month?  
> - Is it true that no station recorded a lower temperature in the most recent month than in the previous month?  
> - How many of the last 12 periods shown had a reservoir level that did not exceed the most recent level?  
> - In the most recent period shown, how many genres did not reach half the level of the largest genre?  
> - How many of the ferry routes shown were never the busiest in any of the last 6 periods shown?  
> - Is the most recent bird count not the highest of the last 12 periods shown?  
> - How many of the categories shown were not above {t:,.0f} in the most recent period shown?  
> - Other than the Total line, which series is highest in the most recent period shown?  
> - True or false: neither of the two smaller theatres matched half of the largest theatre's attendance in the most recent month shown.  
>
> ##### not_applicable  
> Asks for something the chart does not show, phrased like a normal question that starts with "What", and answered `"Not Applicable"` (categorical). Ask about things close to the chart's content, and still at the latest period: a member of the table that isn't plotted (check the schema), a breakdown or adjustment the chart doesn't have, or a measure the chart doesn't plot. Never ask about something that is shown, and never hint in the question that it isn't shown.  
> - What was the loan count for the Northgate branch in the most recent month shown?  
> - What was the most recent month's loan count for the children's section of the Central branch?  
> - What share of the pie belongs to the "Other genres" category?  
> - What was the studio theatre's weekend attendance in the most recent month shown?  
> - What was the number of ferry passengers on the island route in the most recent week shown?  
> - What is the value for the youth league in the most recent period shown?  
> - What was the seasonally adjusted rainfall at the coastal station in the most recent month shown?  
> - What was the reservoir's inflow in the most recent month shown?  
> - What is the per-capita value in the most recent period shown?  
> - What was the yield per hectare of the Hillcrest orchard in the most recent season?  
>
> #### Output format  
>
> Think as much as you need, then output only the 10 question blocks, in plan order. Each block gives the question type, the answer type (with `unit`, and `scoring="span"` where it applies, for numeric answers), the question text and the code. For example, for a made-up chart of monthly library loans by branch (a bar chart starting at zero, with a `Branch` dimension):  
>
> &lt;question n="1"&gt;  
> &lt;question_type&gt;rank&lt;/question_type&gt;  
> &lt;answer_type&gt;categorical&lt;/answer_type&gt;  
> &lt;text&gt;Which branch ranks second in loans in the most recent month shown?&lt;/text&gt;  
> ```python
> def answer(data):
>     latest = data[data["period_start"].eq(data["period_start"].max())]
>     v = latest.set_index("Branch")["VALUE"].sort_values(ascending=False)
>     if v.iloc[1] == v.iloc[2]:
>         return None
>     return v.index[1]
> ```
> &lt;/question&gt;  
>
> &lt;question n="2"&gt;  
> &lt;question_type&gt;comparison&lt;/question_type&gt;  
> &lt;answer_type&gt;binary&lt;/answer_type&gt;  
> &lt;text&gt;True or false: the Riverside branch lent more than {t:,.0f} books in the most recent month shown.&lt;/text&gt;  
> ```python
> def fill(data):
>     latest = data[data["period_start"].eq(data["period_start"].max())].set_index("Branch")["VALUE"]
>     v = latest["Riverside"]
>     return {"t": round(v * choose(data, [0.85, 0.95, 1.05, 1.15]))}
>
>
> def answer(data):
>     latest = data[data["period_start"].eq(data["period_start"].max())].set_index("Branch")["VALUE"]
>     return "True" if latest["Riverside"] > fill(data)["t"] else "False"
> ```
> &lt;/question&gt;  
>
> &lt;question n="3"&gt;  
> &lt;question_type&gt;range&lt;/question_type&gt;  
> &lt;answer_type unit="books" scoring="span"&gt;numeric&lt;/answer_type&gt;  
> &lt;text&gt;In the most recent month shown, how many more books did the busiest branch lend than the quietest?&lt;/text&gt;  
> ```python
> def answer(data):
>     latest = data[data["period_start"].eq(data["period_start"].max())]["VALUE"]
>     return float(latest.max() - latest.min())
>
>
> def span(data):
>     return float(data["VALUE"].max())
> ```
> &lt;/question&gt;  
>
> &lt;question n="4"&gt;  
> &lt;question_type&gt;trend&lt;/question_type&gt;  
> &lt;answer_type&gt;multiple_choice&lt;/answer_type&gt;  
> &lt;text&gt;By how many books did the Riverside branch's loans change from the previous month shown to the most recent month?  
> A) {o0:+,.0f}  
> B) {o1:+,.0f}  
> C) {o2:+,.0f}  
> D) {o3:+,.0f}&lt;/text&gt;  
> ```python
> def _change(data):
>     s = data[data["Branch"].eq("Riverside")].sort_values("period_start")["VALUE"]
>     return s.iloc[-1] - s.iloc[-2]
>
>
> def fill(data):
>     opts, _ = numeric_options(data, _change(data), step=50, salt="q4")
>     return {f"o{i}": o for i, o in enumerate(opts)}
>
>
> def answer(data):
>     _, k = numeric_options(data, _change(data), step=50, salt="q4")
>     return "ABCDE"[k]
> ```
> &lt;/question&gt;  
>
> &lt;question n="5"&gt;  
> &lt;question_type&gt;ratio&lt;/question_type&gt;  
> &lt;answer_type unit="times"&gt;numeric&lt;/answer_type&gt;  
> &lt;text&gt;How many times larger were the Riverside branch's loans than the Hilltop branch's in the most recent month shown?&lt;/text&gt;  
> ```python
> def answer(data):
>     latest = data[data["period_start"].eq(data["period_start"].max())].set_index("Branch")["VALUE"]
>     return float(latest["Riverside"] / latest["Hilltop"])
> ```
> &lt;/question&gt;  
>
> Keep the code short (typically 3–15 lines per question) with no comments.  

## Message

> #### Table  
>
> «schema»  
>
> #### Chart «chart_id»  
>
> `CHART_TYPE = "«chart_type»"`, `TIME_MODE = "«time_mode»"`. Plotting library: «library».  
> The chart author's summary: «idea»  
>
> ```python
> «code»
> ```
>
> «type_notes»## Question plan  
>
> Write these «n_questions» questions, in this order:  
>
> «plan»  

## Notes for the special chart types

A chart of one of the 15 special types gets a «type_notes» section in its message: the notes for its time mode
(if any), then those for its type, then the notes shared by all special types.

#### All special types

> - **Ratios**: make clear which value is the multiple: "Alpha's value is how many times Beta's?" for Alpha / Beta. Never write "how many times Beta's value is Alpha's?", which can be read both ways.  
> - **Close calls**: hard is fine, but a claim should not hinge on a gap that no reader could see. Keep filled thresholds and hypothetical changes away from a tie: use factors or steps that leave at least about 3% of the value axis's span between the two sides.  

#### Charts of two periods (`two_period`)

> - **Time mode `two_period`**: the data hold the most recent period and one earlier period (work out from `select` how far apart they are). Refer to them as "the most recent month shown" and "a year earlier" / "the earlier month shown", as the chart does. Every question uses the most recent period's values, alone or against the earlier one; never ask about the earlier period alone. If the plan includes `trend`, ask about the direction or size of the change between the two periods.  

#### Charts of a window of periods (`window`)

> - **Time mode `window`**: each mark summarises many periods, ending at the most recent one. Individual periods can't be seen, except the most recent one where the chart marks it. Every question uses the marked most recent value or a summary of the whole window, which you name as ending at the most recent period ("over the last 60 months shown", if the window has that length at every snapshot). Never ask when something happened, about a single earlier period, or about part of the window.  

#### `bubble`

> - Three measures per category: x, y and bubble area. Name the measure in each question and use all three across the questions. Position is read precisely; area only roughly, against the size legend, so ask about area through clear rankings, options well apart, or ratios of clearly different bubbles.  
> - `data` is long (one row per category and measure): pivot it before computing. Categories and measures differ in unit, so never add or rank across measures. On a log axis, read differences as ratios.  
> - `span(data)`: the plotted range of the axis concerned (lowest to highest value of that measure).  
> - Ideas: which of two named orchards has the higher yield although it has the smaller planted area; among orchards with above-average area, which has the lowest yield; does the largest bubble also have the highest x value; how many orchards exceed a filled-in level on both axes.  

#### `waterfall`

> - Steps are changes (or components), not levels; the running total is where a step starts or ends. Compute the steps, running totals and any remainder step exactly as `draw` does, and name them by the labels shown. With `time_axis`, the first period is the start bar and each later step is the change from the period before; the last step and the end bar are the most recent period.  
> - A cut-off start or end bar can't be compared by length, so ask about the levels they reach.  
> - With `time_axis`, every question involves the last step, the end bar, or a window that ends there. Comparing the end bar with the start bar is fine.  
> - `span(data)`: the range of the running total drawn (lowest to highest; from 0 if the axis starts at zero).  
> - Ideas: which component pulled the total down most; how many steps were decreases; what the total would be without the largest increase; is the last step larger in size than the one before; how far above the start level did the running total peak over the last 12 changes shown.  

#### `histogram`

> - Bars are counts of observations per bin. Rebuild the bins in the answer code exactly as `draw` does (same edges, `[a, b)` with the last bin closed), and use only what a reader can get from them: bin counts, bin edges, sums of whole bins, and the marked most recent value if there is one. Never ask for an exact mean, median, minimum or maximum of the observations, or for a named member's value.  
> - Name bins by position ("the tallest bar", "the bin that holds the most recent value", "the leftmost bar") or by filled-in edges. Bin width and edges change between snapshots, so compute them; return `None` only for real ties.  
> - `latest_period`: the observations are members, which aren't named on the chart. `window`: they are months. In `window`, every question is about the last N months shown, and several should involve the marked most recent value.  
> - `span(data)`: for counts, the tallest bin's count. For values on the bin axis, last edge minus first edge.  
> - Ideas: how many months fell in the tallest bin; what share of the last 120 months lay in bins wholly above the one holding the most recent value; does the most recent value lie in the tallest bin; how many bins have at most half the tallest bin's count; how many more observations are in the tallest bin than in the second tallest.  

#### `dumbbell`

> - Two dots per category. Use both the levels and the gaps, and say which dot is meant by its legend name, or as "the most recent" / "the earlier" one. The sign of the gap matters: say "gap" for its size and "rose", "fell", "higher than" for its direction.  
> - `span(data)`: lowest to highest value plotted. On a log axis, use ratios instead of differences.  
> - Ideas: which category has the widest gap; for how many categories is the first group above the second; among the categories whose value rose, which rose least; is the gap in one named category more than twice the gap in another; the range of the most recent values.  

#### `combo`

> - Two series on two separate value axes. Always say which series is meant by its legend label, and answer in that axis's unit. Never compare the two series' values, heights or crossings with each other, and never say which is "higher": the axes differ. Comparing their directions, percentage changes, peaks' positions or ranks within each series is fine.  
> - Use both series across the questions, and combine them in some (in how many of the last 12 months did both rise; what was one series when the other peaked).  
> - `span(data)`: for the bars, 0 to their maximum; for the line, its lowest to highest value plotted.  

#### `box`

> - Each box shows the median, quartiles, whiskers (furthest observation within 1.5 × IQR) and outliers; the most recent value is a separate marker where the chart has one. Compute them as `draw` does (linear-interpolation quantiles). Ask only about these: median, quartiles, box length (interquartile range), whisker ends, outliers, and the marker. Never ask for a mean, or for a period.  
> - In `window` mode, each question involves the marked most recent value, or a summary over the window named as ending at the most recent period, and at least half involve the marker. In `latest_period` mode, the boxes spread over members that aren't named individually.  
> - Return `None` only for exact ties. A count over all boxes ("how many markers lie outside their box") always has an answer, even if one is a close call.  
> - `span(data)`: lowest to highest value plotted on the value axis (outliers included).  
> - Ideas: for how many industries does the most recent value lie above its box; whose most recent value is furthest above its median; which category has the longest box; how many boxes have a median above another category's upper quartile; the difference between the highest and the lowest median.  

#### `radar`

> - All spokes share one radial axis, whose centre may not be zero: use the values, not the drawn lengths, and don't ask about area. Name spokes and polygons by their labels.  
> - Use the spokes' order only where a reader can see it ("going clockwise from the top spoke" is fine, "adjacent spokes" needs the plotted order).  
> - Include both polygons where there are two: gaps per spoke, on how many spokes one is outside the other.  
> - `span(data)`: the value at the outermost ring minus the value at the centre, or the plotted range if that is hard to derive.  

#### `rose`

> - The radius is the value, read against the rings. Wedges with one series per month (`time_axis`) end at the most recent month; then follow the rules for time axes and name months only relative to the most recent one ("the most recent month shown", "the first month shown", "the month before"). An answer that is a month is returned as its `period_start`.  
> - With categories, ask about values, shares of the categories' total and ranks. Don't ask about angles or areas. Very small wedges can't be read precisely, so don't ask for their exact values.  
> - `span(data)`: 0 to the highest value plotted.  

#### `treemap`

> - The chart shows **shares only**: no value axis and no numbers. Every answer must follow from areas: shares of the whole or of a group (percent), ratios between rectangles (times), ranks, counts, sums of shares, and hypothetical changes as shares. Never ask for an amount in dollars, persons or other units; an amount is what a `not_applicable` question can ask for. Answers and filled numbers must not change if every value were multiplied by the same factor.  
> - Estimating areas is imprecise: ask for shares and ratios of clearly visible rectangles, and keep options well apart.  
> - Use only the rectangles drawn (`data` after `draw`'s own filtering, if any), and for two levels both the groups and the members within a group.  
> - A difference of shares is in percentage points, with `scoring="span"` and `span(data)` equal to the largest share in percent.  
> - Ideas: what percentage of the total do the two largest take up together; which group's largest member holds the biggest share of its group; how many rectangles are each less than half the size of the largest; leaving out the largest, what share of the rest is the second largest.  

#### `funnel`

> - Nested stages, widest first. A bar's **full width** is its value, read from the axis whose ticks give full widths. The order of stages never changes and each is a subset of the one before, so don't ask which is largest, for a rank of stages by value, or whether a stage exceeds an earlier one.  
> - For `rank`, rank the drops, drop percentages or stage-to-stage percentages. Good quantities: a stage's value, the drop between stages (absolute or percent), a stage as a percentage of an earlier one, which step loses the largest share, hypothetical changes, filled-in thresholds.  
> - `span(data)`: 0 to the widest bar's value.  

#### `candlestick`

> - One series in equal blocks of consecutive months ("candles"), the last ending at the most recent month. Rebuild the blocks backwards from the most recent period exactly as `draw` does. A reader sees only each block's open, close, high and low (body and wick), never single months inside it.  
> - Every question involves the last candle ("the most recent candle") or a run of candles ending with it ("the last 6 candles shown", "over all candles shown up to the most recent one"). Say "candle", and define a quantity in words when needed ("body: the gap between open and close", "full range: highest to lowest"). Never ask for a month as an answer; use "how many candles ago" instead, or counts.  
> - `trend` questions use candles: up or down, how many of the last 8 were up, runs of up candles, the change from the previous candle's close to the latest close.  
> - `span(data)`: lowest low to highest high.  

#### `map`

> - Provinces are labelled with two-letter abbreviations: use those in the text (answers may return the province's GEO name; the harness maps it).  
> - **Heat maps** are read from the colour bar, only roughly. Ask for ranks, extremes, counts above a filled-in or relative threshold, differences and ranges between clearly different provinces, and bands. Ask for few exact values. Never ask about PE's own value, class or colour (it is a few pixels wide), but PE stays in the calculations where it doesn't decide the answer; where it could, leave PE out in the question's wording ("apart from PE"). Prefer comparisons that are usually wider than a tenth of the colour range, but return `None` only for exact ties.  
> - **Class maps** (`map_kind` "classes") show only each province's class, not its change or level. Rebuild the rule in the answer code exactly as `draw` does. Ask about counts of provinces per class, which class a named province is in, whether two provinces share a class, neighbours by side of the country, combinations of classes, and shares of provinces. Never ask for a value, a change or a rank of changes; those are what a `not_applicable` question can ask for. A class name can be an answer only as a multiple-choice or `either_or` option, worded as in the legend. `range`, `rank`, `ratio` and `extreme_of_calculation` questions use counts of provinces per class (such as the class with the second-most provinces; the difference between the largest and smallest class, excluding empty ones).  
> - If the chart compares with Canada, "Canada" is in `data` but isn't drawn: leave it out of counts and answers.  
> - Say which provinces and territories are counted ("among the provinces and territories shown").  
> - `span(data)` (heat): highest minus lowest value shown. For counts use the default scoring.  

#### `diverging_bar`

> - Bars to either side of zero. Work out from `draw` what a bar is (a change, a percentage change, or a value of one of two groups back to back), and compute it the same way. `data` can hold extra rows that are only used for the calculation (the earlier period, or the first 12 of a year-over-year window): never ask about those levels, which aren't shown. The level behind a change is what a `not_applicable` question can ask for.  
> - Signs matter: say whether a question is about the signed change ("largest increase", "largest decrease") or its size ("largest change in either direction"). Include the zero line: counts of increases and decreases, the balance between the two sides. With back-to-back bars, both sides are positive values.  
> - With `time_axis`, every question involves the most recent bar or a window that ends at it, and the first bar drawn is "the first period shown".  
> - `span(data)`: lowest to highest bar value, including zero.  

#### `bump`

> - The chart shows **ranks only**, 1 = highest, never values. Compute ranks exactly as `draw` does (`method="min"`, ties share the better rank). Every answer must follow from ranks: a rank, a change in rank, who holds a rank, how many series changed rank, how often or how long a series held a rank, who overtook whom. Never ask for a value, a gap or a percentage in the measure's unit; that is what a `not_applicable` question can ask for. Answers must not change if every value were multiplied by the same factor.  
> - "Rose" and "gained" mean moving towards rank 1: say "moved up" or "moved down". Numeric answers are ranks, places or counts, with the default scoring, and `unit` "rank", "places" or "periods". Differences in rank are in places.  
> - `ratio` uses counts, such as the share of the periods shown, up to the most recent, in which one series was above another. `range` uses ranks, such as the spread of one series' ranks over the last 8 periods shown.  
> - Prefer series whose rank moves, and phrase questions so that the answer can change between snapshots.  

#### `ridgeline`

> - One density curve per row, a marker for the most recent value and usually a median marker. Read them from the value axis: the most recent values, the medians, and where a row's marker lies relative to its own median or to another row's. Compute the median as `draw` does.  
> - The curves are smoothed, so never ask for a density value, the height or position of a peak, exact extremes, or the number of periods in a range. Rough comparisons of spread aren't scorable either.  
> - Every question involves the most recent value markers, or medians named as "over the last N months shown" together with the most recent values. If no median is drawn, use the most recent values only.  
> - `span(data)`: lowest to highest value among the markers drawn (most recent values and medians).  
> - Ideas: for how many rows is the most recent value above the median; which row's most recent value is furthest above its median; which row ranks third by most recent value; by how much the highest most recent value exceeds the highest median.  
