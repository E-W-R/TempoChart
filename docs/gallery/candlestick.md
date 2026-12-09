# Chart gallery: Candlestick

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · **Candlestick (4)** · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every candlestick chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 10100132_6

`seaborn` · [code](../../artifacts/charts/10100132_6.py) · [questions and answer code](../../artifacts/qa/10100132_6.json)

Half-year candles of the Energy commodity price index over the last 12 years, so readers can judge whether the latest block rose or fell, how wide its range was and how its close compares with earlier candles.

<img src="img/10100132_6.png" alt="10100132_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *not applicable · categorical*: What was the closing value of the Metals and Minerals price index in the most recent candle? → **Not Applicable**
2. *rank · numeric*: Ordering the last 8 candles shown from the widest to the narrowest full range (highest to lowest point, wicks included), what position does the most recent candle hold, with 1 being the widest? → **5 rank**
3. *conditional · binary*: If the index rose by 175 points from the close of the most recent candle, would it be above the highest point reached by any of the last 8 candles shown, wicks included? → **No**
4. *trend · multiple choice*: By how many index points did the close change from the previous candle to the most recent candle?<br>A) -353<br>B) -233<br>C) -113<br>D) +7 → **B) -233**
5. *negated · numeric*: Of the 11 candles immediately before the most recent one, how many did not close above the most recent candle's close? → **7 candles**
6. *trend · binary*: True or false: more than half of the last 9 candles shown, up to and including the most recent one, were up candles. → **False**
7. *ratio · numeric*: What percentage of the highest point reached by any candle shown, wicks included, does the close of the most recent candle represent? → **65.23 percent**
8. *either or · categorical*: Looking at the last 10 candles shown, wicks included, is the most recent candle's close nearer to the highest high or the lowest low of that group? → **the lowest low**
9. *range · numeric*: Over the last 6 candles shown, ending with the most recent one, how many index points separate the highest high from the lowest low? → **572.4 index points**
10. *comparison · multiple choice*: Compared with the full range (low to high, wicks included) of the candle two places to its left, where did the most recent candle close?<br>A) Above that candle's high<br>B) Within that candle's range<br>C) Below that candle's low → **A) Above that candle's high**

</details>

---

### 18100001_7

`plotly` · [code](../../artifacts/charts/18100001_7.py) · [questions and answer code](../../artifacts/qa/18100001_7.json)

Toronto's retail diesel price as 24 six-month candles ending at the latest month, so readers can judge whether the latest half-year rose or fell, how wide its range was, and how its close compares with earlier ones.

<img src="img/18100001_7.png" alt="18100001_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *comparison · binary*: True or false: the most recent candle closed above 276 cents per litre. → **False**
2. *negated · numeric*: Of the 12 candles immediately before the most recent one, how many did not reach the most recent candle's close, even at their highest point? → **12 candles**
3. *ratio · numeric*: The most recent candle's close is how many times the lowest low reached by any candle shown, up to and including the most recent one? → **3.056 times**
4. *extreme of calculation · multiple choice*: Focusing on the last 5 candles shown, which one has the longest body (the largest gap between open and close, in either direction)?<br>A) The most recent candle<br>B) One candle before the most recent<br>C) Two candles before the most recent<br>D) Three candles before the most recent<br>E) Four candles before the most recent → **B) One candle before the most recent**
5. *conditional · binary*: If the price dropped by 141 cents per litre from the most recent candle's close, would it be below the lowest low of the last 8 candles shown? → **Yes**
6. *trend · numeric*: By how many cents per litre did the price change from the previous candle's close to the most recent candle's close (negative if it fell)? → **46 cents per litre**
7. *not applicable · categorical*: What was the price of premium unleaded gasoline in Toronto at the close of the most recent candle? → **Not Applicable**
8. *either or · categorical*: Considering the last 12 candles shown, is the most recent candle's close nearer to the highest high or the lowest low of that group? → **the highest high**
9. *rank · multiple choice*: Where does the most recent candle's high rank, counting from the highest, among the highs of the last 8 candles shown?<br>A) First<br>B) Second<br>C) Third<br>D) Fourth<br>E) Fifth or lower → **A) First**
10. *trend · multiple choice*: Between the open of the first candle shown and the close of the most recent candle, what was the change in the diesel price, in cents per litre?<br>A) +133<br>B) +154<br>C) +175<br>D) +196 → **A) +133**

</details>

---

### 18100266_9

`altair` · [code](../../artifacts/charts/18100266_9.py) · [questions and answer code](../../artifacts/qa/18100266_9.json)

Half-year candles of the Canadian price index for aluminum and aluminum alloy basic products over 24 blocks, with the latest candle shaded so readers can judge its open, close, range and direction against earlier swings.

<img src="img/18100266_9.png" alt="18100266_9" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · binary*: True or false: none of the last 4 candles shown, up to and including the most recent one, had a low below 162. → **False**
2. *range · numeric*: Over the last 6 candles shown, ending with the most recent one, how many index points separate the highest high from the lowest low? → **59.6 index points**
3. *comparison · categorical*: Which had the wider full range, measured from its highest to its lowest point: the most recent candle or the candle immediately before it? → **the candle immediately before it**
4. *ratio · numeric*: The close of the most recent candle is how many times the open of the first candle shown? → **1.993 times**
5. *rank · multiple choice*: Ranking the closes of the last 8 candles shown, including the most recent one, what is the second-highest close, approximately?<br>A) 189<br>B) 198<br>C) 207<br>D) 216 → **A) 189**
6. *not applicable · categorical*: What was the close of the most recent candle for basic and semi-finished iron or steel products? → **Not Applicable**
7. *trend · numeric*: Focusing on the last 10 candles shown, up to and including the most recent one, how many are up candles? → **5 candles**
8. *extreme of calculation · multiple choice*: Among the last 4 candles shown, which one has the longest body, meaning the largest gap between its open and its close in either direction?<br>A) The most recent candle<br>B) One candle before the most recent<br>C) Two candles before the most recent<br>D) Three candles before the most recent → **C) Two candles before the most recent**
9. *conditional · binary*: If the index fell by 59 points from the close of the most recent candle, would it be below the lowest low of the last 8 candles shown? → **Yes**
10. *trend · multiple choice*: By about how many index points did the close change from the previous candle to the most recent candle?<br>A) +1<br>B) +10<br>C) +19<br>D) +28 → **A) +1**

</details>

---

### 33100163_8

`altair` · [code](../../artifacts/charts/33100163_8.py) · [questions and answer code](../../artifacts/qa/33100163_8.json)

Six-month candles of the Swiss franc's value in Canadian dollars over 90 months, with the latest candle shaded and its close carried across as a dashed line, so readers can compare the latest rate with its open, its range and earlier closes.

<img src="img/33100163_8.png" alt="33100163_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · numeric*: How many of the earlier candles shown do not overlap at all with the most recent candle's full range (the span from its lowest to its highest rate)? → **12 candles**
2. *not applicable · categorical*: What was the Norwegian krone's closing rate in Canadian dollars for the most recent candle? → **Not Applicable**
3. *either or · categorical*: Looking at the most recent candle, is its close nearer to its highest point or its lowest point? → **its lowest point**
4. *conditional · binary*: If the most recent candle's close were changed by +3%, would it be above the open of the previous candle? → **Yes**
5. *trend · numeric*: Of the last 8 candles shown, counting the most recent one, how many were up candles? → **6 candles**
6. *trend · multiple choice*: By about what percentage did the close change from the previous candle to the most recent candle?<br>A) -9%<br>B) -6%<br>C) -3%<br>D) +0% → **C) -3%**
7. *range · numeric*: Focusing on the last 5 candles shown, up to and including the most recent one, how far apart are the highest high and the lowest low? → **0.2318 Canadian dollars per Swiss franc**
8. *comparison · binary*: True or false: the most recent candle's close was higher than 111% of the close of the candle four candles earlier. → **False**
9. *extreme of calculation · multiple choice*: Among the last 5 candles shown, which one has the largest full range (highest to lowest rate)?<br>A) The most recent candle<br>B) One candle before the most recent<br>C) Two candles before the most recent<br>D) Three candles before the most recent<br>E) Four candles before the most recent → **D) Three candles before the most recent**
10. *rank · numeric*: Comparing body sizes (the gap between open and close, whether up or down) across the last 8 candles shown, what rank does the most recent candle hold, counting from the largest body as 1? → **6 rank**

</details>
