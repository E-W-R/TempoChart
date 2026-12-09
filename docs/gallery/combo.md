# Chart gallery: Combo

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · **Combo (8)** · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every combo chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 10100127_9

`seaborn` · [code](../../artifacts/charts/10100127_9.py) · [questions and answer code](../../artifacts/qa/10100127_9.json)

Over the latest 18 months, bars show Canada's US-dollar currency holdings and a line shows its much smaller IMF reserve position, so the latest level of each can be read and compared with earlier months.

<img src="img/10100127_9.png" alt="10100127_9" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *trend · multiple choice*: By about how many US&#36; millions did the IMF reserve position change from the first month shown to the most recent month?<br>A) +10<br>B) +60<br>C) +110<br>D) +160 → **B) +60**
2. *comparison · binary*: True or false: US-dollar currency holdings were above 57,900 US&#36; millions in the most recent month shown. → **True**
3. *ratio · numeric*: Expressed as a percentage of their level in the first month shown, how large were US-dollar currency holdings in the most recent month? → **91.62 percent**
4. *extreme of calculation · categorical*: Focusing on the window from the first month shown to the most recent one, in which month did the IMF reserve position differ most, in either direction, from its value in the month before? → **2026-01**
5. *not applicable · categorical*: What was the value of Canada's gold reserves in the most recent month shown? → **Not Applicable**
6. *either or · categorical*: Considering all the months shown up to and including the most recent one, is the most recent level of US-dollar currency holdings closer to the highest bar or the lowest bar? → **the lowest bar**
7. *range · numeric*: Over the last 12 months shown, including the most recent, how far apart were the highest and lowest values of the IMF reserve position, in US&#36; millions? → **254 US&#36; millions**
8. *trend · multiple choice*: Compared with three months earlier, which of the two series stood at a higher level of its own in the most recent month shown?<br>A) Both US-dollar currency holdings and the IMF reserve position<br>B) Only US-dollar currency holdings<br>C) Only the IMF reserve position<br>D) Neither of them → **D) Neither of them**
9. *negated · numeric*: How many of the earlier months shown had US-dollar currency holdings that did not exceed their level in the most recent month? → **0 months**
10. *conditional · binary*: If the IMF reserve position rose by 180 US&#36; millions from its most recent level, would it be above its highest value in all the earlier months shown? → **Yes**

</details>

---

### 14100017_7

`altair` · [code](../../artifacts/charts/14100017_7.py) · [questions and answer code](../../artifacts/qa/14100017_7.json)

Bars show Ontario youth (15 to 24) employment and a line shows their unemployment rate over the last 24 months, so the latest month can be compared on both measures with earlier months through the strong seasonal swings.

<img src="img/14100017_7.png" alt="14100017_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *trend · multiple choice*: By how many thousands of persons did Employment (left axis) change from the previous month shown to the most recent month?<br>A) -56<br>B) -16<br>C) +24<br>D) +64 → **B) -16**
2. *range · numeric*: Over the last 12 months shown, ending with the most recent one, how many percentage points separate the highest and lowest points of the Unemployment rate (right axis) line? → **4.2 percentage points**
3. *trend · numeric*: Focusing on the last 12 months shown, up to and including the most recent, in how many of them did Employment (left axis) and Unemployment rate (right axis) move in opposite directions from the month before (one rising while the other fell)? → **8 months**
4. *negated · binary*: True or false: in the most recent month shown, the Unemployment rate (right axis) was higher than neither its level in the previous month nor its level in the same month a year earlier. → **False**
5. *comparison · binary*: Was Employment (left axis) above 995 thousand persons in the most recent month shown? → **No**
6. *not applicable · categorical*: What was the participation rate of Ontario youth aged 15 to 24 in the most recent month shown? → **Not Applicable**
7. *extreme of calculation · categorical*: Looking at the last 12 months shown, ending with the most recent, in which month did Employment (left axis) drop the most compared with the month before? → **2026-09**
8. *ratio · numeric*: Considering all months shown up to the most recent one, the most recent Unemployment rate (right axis) is how many times the Unemployment rate in the month with the tallest Employment (left axis) bar? → **0.9059 times**
9. *rank · multiple choice*: Counting from the highest (one plus the number of months with a strictly higher value), where does the most recent month's Unemployment rate (right axis) rank among the last 12 months shown?<br>A) 1st to 3rd<br>B) 4th to 6th<br>C) 7th to 9th<br>D) 10th to 12th → **B) 4th to 6th**
10. *conditional · numeric*: If the Unemployment rate (right axis) changes over the next 12 months by the same number of percentage points as it did from the same month a year earlier to the most recent month shown, what will it be? → **16.4 percent**

</details>

---

### 14100021_7

`seaborn` · [code](../../artifacts/charts/14100021_7.py) · [questions and answer code](../../artifacts/qa/14100021_7.json)

Unemployed non-students aged 15 to 24 in Canada (bars) against their employment rate (line) over the last 16 school months, so the latest month's job picture can be compared with earlier months on both measures.

<img src="img/14100021_7.png" alt="14100021_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *conditional · binary*: If the number shown by the Unemployed bars changed by -5 thousand from its level in the most recent month shown, would it be above the average of all 16 bars shown? → **No**
2. *trend · multiple choice*: By how many thousand did the Unemployed bars change from the first month shown to the most recent month?<br>A) -27<br>B) -2<br>C) +23<br>D) +48 → **A) -27**
3. *negated · numeric*: Counting the most recent month itself, how many of the 16 months shown had an Employment rate that was not above its most recent level? → **14 months**
4. *extreme of calculation · categorical*: Looking at the last 8 months shown, which ends with the most recent one, in which month did the Unemployed bar rise the most compared with the bar immediately before it? → **2026-01**
5. *trend · binary*: True or false: from the previous month shown to the most recent one, the Unemployed series and the Employment rate series moved in opposite directions, one rising and the other falling. → **True**
6. *range · numeric*: Over the last 12 months shown, up to and including the most recent one, how many percentage points separate the highest and lowest points of the Employment rate line? → **3.7 percentage points**
7. *comparison · multiple choice*: Compared with the Unemployed bars for the previous month shown and for the same month a year earlier, where does the bar for the most recent month stand?<br>A) Above both<br>B) Between them<br>C) Below both → **B) Between them**
8. *not applicable · categorical*: What was the participation rate of non-students aged 15 to 24 in the most recent month shown? → **Not Applicable**
9. *ratio · numeric*: Expressed as a percentage, how large is the Unemployed bar of the most recent month relative to the tallest of the 15 bars that precede it? → **81.49 percent**
10. *either or · categorical*: Is the Employment rate in the most recent month shown closer to its highest value or its lowest value among the 16 months shown? → **its highest value**

</details>

---

### 14100036_8

`seaborn` · [code](../../artifacts/charts/14100036_8.py) · [questions and answer code](../../artifacts/qa/14100036_8.json)

Bars show the number of Quebec workers with zero hours and a line shows the average hours of those at work over 24 months; holiday swings make the highlighted latest month worth comparing with earlier months on both axes.

<img src="img/14100036_8.png" alt="14100036_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *trend · multiple choice*: How did the "0 hours" bar and the "Average hours" line move from the previous month shown to the most recent month?<br>A) The 0 hours bar rose and the Average hours line fell<br>B) The 0 hours bar fell and the Average hours line rose<br>C) Both rose<br>D) Both fell<br>E) At least one of them was unchanged → **B) The 0 hours bar fell and the Average hours line rose**
2. *negated · binary*: True or false: in the most recent month shown, the number of employed persons with 0 hours (left axis) did not reach 277 thousand. → **False**
3. *conditional · categorical*: Considering only those of the last 12 months shown, up to and including the most recent one, in which the Average hours line was lower than in the month before, which month had the shortest 0 hours bar? → **2026-03**
4. *not applicable · categorical*: What was the number of employed persons in Quebec who worked 50 hours or more in the most recent month shown? → **Not Applicable**
5. *range · numeric*: Over the last 12 months shown, ending with the most recent one, what is the difference between the highest and lowest points of the Average hours line (right axis)? → **3 hours**
6. *trend · numeric*: Looking at the last 12 months shown, including the most recent one, in how many did the 0 hours bar rise from the month before while the Average hours line fell from the month before? → **3 months**
7. *comparison · binary*: Is the gap, in either direction, between the Average hours line's value in the most recent month shown and its value in the first month shown more than 1.7 hours? → **No**
8. *extreme of calculation · numeric*: Among the month-to-month changes into each of the last 12 months shown, up to and including the most recent one, how large was the biggest one-month increase in the 0 hours bars? → **405.8 thousands of persons**
9. *ratio · numeric*: The number of employed persons with 0 hours in the most recent month shown is how many times the number in the same month a year earlier? → **0.964 times**
10. *rank · multiple choice*: Counting from the tallest, where does the most recent month's 0 hours bar rank among the bars of the last 12 months shown?<br>A) 1st to 3rd<br>B) 4th to 6th<br>C) 7th to 9th<br>D) 10th to 12th → **C) 7th to 9th**

</details>

---

### 14100223_8

`matplotlib` · [code](../../artifacts/charts/14100223_8.py) · [questions and answer code](../../artifacts/qa/14100223_8.json)

Canadian mining, quarrying, and oil and gas payroll employment (bars) against average weekly earnings (line) over the last 24 months, with the latest month highlighted so readers can judge its level on both axes and compare it with earlier months.

<img src="img/14100223_8.png" alt="14100223_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · categorical*: Over the last 12 months shown, ending with the most recent one, in which month did average weekly earnings rise the most in dollars compared with the month before? → **2026-01**
2. *trend · multiple choice*: By about how many dollars did average weekly earnings change from the first month shown to the most recent month?<br>A) +119 dollars<br>B) +151 dollars<br>C) +183 dollars<br>D) +215 dollars → **C) +183 dollars**
3. *range · numeric*: Focusing on the last 12 months shown, up to and including the most recent one, how many dollars separate the highest and lowest average weekly earnings? → **181.7 dollars**
4. *conditional · binary*: If average weekly earnings dropped by &#36;207 from their level in the most recent month shown, would they be lower than in every one of the 11 months before it? → **Yes**
5. *either or · categorical*: From the same month a year earlier to the most recent month shown, which changed by the larger percentage, in either direction: employment or average weekly earnings? → **employment**
6. *comparison · binary*: True or false: employment in mining, oil and gas was above 205 thousand persons in the most recent month shown. → **True**
7. *trend · numeric*: Looking at the last 8 months shown, the most recent one included, in how many of them were average weekly earnings higher than in the month immediately before? → **5 months**
8. *ratio · multiple choice*: Compared with the same month a year earlier, by what percentage did average weekly earnings change in the most recent month shown?<br>A) They fell or did not change<br>B) They rose by less than 2.5%<br>C) They rose by 2.5% to 5%<br>D) They rose by more than 5% → **C) They rose by 2.5% to 5%**
9. *negated · numeric*: Of all the earlier months shown, how many had average weekly earnings that were not lower than in the most recent month? → **0 months**
10. *not applicable · categorical*: What was the level of mining, oil and gas employment in Alberta in the most recent month shown? → **Not Applicable**

</details>

---

### 14100471_7

`altair` · [code](../../artifacts/charts/14100471_7.py) · [questions and answer code](../../artifacts/qa/14100471_7.json)

Two years of Ontario's unemployed landed immigrants (muted bars) against their employment rate (strong line), so readers can ask how high the latest month's unemployment and employment rate are and how they compare with earlier months.

<img src="img/14100471_7.png" alt="14100471_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: Looking at the "Unemployed (left axis)" bars, the most recent month's value is how many times the value of the same month a year earlier? → **0.9177 times**
2. *trend · multiple choice*: By about how many thousands of persons did the "Unemployed (left axis)" series change from the first month shown to the most recent month?<br>A) -58<br>B) -33<br>C) -8<br>D) +17 → **C) -8**
3. *either or · categorical*: Is the most recent value of the "Employment rate (right axis)" line above or below that line's average over all the months shown? → **above**
4. *comparison · binary*: True or false: in the most recent month shown, the "Unemployed (left axis)" bar stood at more than 239 thousand persons. → **False**
5. *rank · numeric*: Counting from the highest (rank 1), what rank does the most recent month hold for the "Employment rate (right axis)" line among the last 12 months shown? → **1 rank**
6. *extreme of calculation · categorical*: Within the last 8 months shown, up to and including the most recent one, which month's "Unemployed (left axis)" bar differs most, in either direction, from the bar of the month just before it? → **2026-11**
7. *not applicable · categorical*: What was the participation rate of Ontario's landed immigrants in the most recent month shown? → **Not Applicable**
8. *range · numeric*: Over the last 12 months shown, how many percentage points separate the highest and lowest points of the "Employment rate (right axis)" line? → **1.5 percentage points**
9. *conditional · binary*: If the "Unemployed (left axis)" value fell by 16 thousand persons from its most recent level, would it be lower than every bar currently shown? → **Yes**
10. *trend · multiple choice*: Comparing the most recent month with the month three months before it, which series rose?<br>A) Both "Unemployed (left axis)" and "Employment rate (right axis)"<br>B) Only "Unemployed (left axis)"<br>C) Only "Employment rate (right axis)"<br>D) Neither series → **C) Only "Employment rate (right axis)"**

</details>

---

### 23100079_5

`matplotlib` · [code](../../artifacts/charts/23100079_5.py) · [questions and answer code](../../artifacts/qa/23100079_5.json)

Hours flown (bars) against load factor (line with markers) over the last 24 months, so readers can judge how the latest month's flying activity and seat occupancy compare with the previous months and the same month a year earlier.

<img src="img/23100079_5.png" alt="23100079_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *range · numeric*: Over the last 12 months shown, ending with the most recent one, how many percentage points separate the highest and lowest points of the Load factor line? → **5.9 percentage points**
2. *negated · binary*: True or false: neither in the most recent month shown nor in the same month a year earlier did the Load factor line exceed 83 percent. → **False**
3. *trend · multiple choice*: By how many thousand hours did Hours flown change from the previous month shown to the most recent month?<br>A) -43<br>B) -32<br>C) -21<br>D) -10 → **C) -21**
4. *comparison · binary*: Is the most recent month's load factor above the average load factor of the last 12 months shown (including the most recent one)? → **Yes**
5. *conditional · numeric*: Among the last 12 months shown, consider only those whose load factor was at or below that of the most recent month, counting the most recent month itself. What is the average of Hours flown over those months, in thousands of hours? → **189.4 thousands of hours**
6. *either or · categorical*: Looking at all the Hours flown bars, is the most recent month's value closer to that of the tallest bar or the shortest bar shown? → **the tallest bar**
7. *rank · multiple choice*: Counting from the highest, where does the most recent month rank for load factor among the 24 months shown?<br>A) 1st to 6th<br>B) 7th to 12th<br>C) 13th to 18th<br>D) 19th to 24th → **A) 1st to 6th**
8. *trend · numeric*: In how many of the last 12 months shown, up to and including the most recent one, did Hours flown and Load factor both rise from the month before? → **2 months**
9. *ratio · numeric*: Find the month with the highest load factor among the last 12 months shown. What percentage of that month's Hours flown does the most recent month's Hours flown represent? → **90.19 percent**
10. *not applicable · categorical*: What was the amount of turbo fuel consumed by major Canadian airlines in the most recent month shown? → **Not Applicable**

</details>

---

### 36100639_7

`plotly` · [code](../../artifacts/charts/36100639_7.py) · [questions and answer code](../../artifacts/qa/36100639_7.json)

Bars show mortgage loans and a line on its own axis shows home equity lines of credit, in the same month of each of the last 16 years, so the latest month can be read and compared with earlier years for two linked forms of borrowing with different paths.

<img src="img/36100639_7.png" alt="36100639_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *comparison · binary*: True or false: mortgage loans in the most recent month shown were more than 630 billion dollars above their level five bars earlier. → **False**
2. *negated · numeric*: Leaving aside the most recent point itself, how many of the points on the home equity lines of credit line are not above the level of the most recent one? → **8 points**
3. *conditional · multiple choice*: Suppose mortgage loans grow over the next three years by the same dollar amount as they did over the three years up to the most recent month shown. About what level, in billions of dollars, would they reach?<br>A) 2,740<br>B) 2,900<br>C) 3,060<br>D) 3,220 → **A) 2,740**
4. *trend · numeric*: Looking at the last 10 months shown, ending with the most recent one, in how many were both mortgage loans and home equity lines of credit higher than in the same month a year earlier? → **5 months**
5. *ratio · numeric*: The most recent mortgage loans bar is how many times the height of the first bar shown? → **2.305 times**
6. *either or · categorical*: Considering every point on the home equity lines of credit line, is the most recent value closer to the line's highest value or to the line's lowest value? → **the line's highest value**
7. *range · multiple choice*: Across the last 10 months shown, including the most recent, what is the gap in billions of dollars between the highest and lowest values of home equity lines of credit?<br>A) 18<br>B) 23<br>C) 28<br>D) 33 → **B) 23**
8. *trend · binary*: Have home equity lines of credit climbed by more than 25 billion dollars from their lowest point among the last 6 months shown to the most recent month? → **No**
9. *extreme of calculation · categorical*: Among the last 8 bars, up to and including the most recent, which month shows the largest dollar increase in mortgage loans over the bar just before it? → **2021-09**
10. *not applicable · categorical*: What was the balance of mortgage loans held by chartered banks in the most recent month shown? → **Not Applicable**

</details>
