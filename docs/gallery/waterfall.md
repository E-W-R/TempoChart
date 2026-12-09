# Chart gallery: Waterfall

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · **Waterfall (9)** · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every waterfall chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 10100108_8

`matplotlib` · [code](../../artifacts/charts/10100108_8.py) · [questions and answer code](../../artifacts/qa/10100108_8.json)

A horizontal waterfall walks the Bank of Canada's Government of Canada securities from a year earlier to the latest month-end, showing which maturities added to or pulled down the latest total.

<img src="img/10100108_8.png" alt="10100108_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · binary*: True or false: from a year earlier to the most recent month shown, none of the four bond steps moved the total by more than 31 billion dollars in either direction. → **True**
2. *conditional · numeric*: If the "Bonds, 3 years and under" step had been zero and every other step had stayed the same, what would the total have been in the most recent month shown, in billions of dollars? → **173.5 billions of dollars**
3. *extreme of calculation · categorical*: Among Treasury bills and the four bond maturity groups, which one had the largest change in size, whether up or down, between a year earlier and the most recent month shown? → **Bonds, 5 to 10 years**
4. *not applicable · categorical*: What was the change in the Bank of Canada's holdings of provincial bonds from a year earlier to the most recent month shown? → **Not Applicable**
5. *trend · multiple choice*: By about how many billions of dollars did the total change from the earlier month shown to the most recent month?<br>A) -41<br>B) -36<br>C) -31<br>D) -26 → **B) -36**
6. *rank · multiple choice*: Order these five steps from the largest increase down to the largest decrease between a year earlier and the most recent month shown. Which one comes second?<br>A) Treasury bills<br>B) Bonds, 3 years and under<br>C) Bonds, over 3 to 5 years<br>D) Bonds, 5 to 10 years<br>E) Bonds, over 10 years → **A) Treasury bills**
7. *ratio · numeric*: Adding up the lengths of all the steps between the two totals, regardless of direction, what percentage of that combined length comes from the single longest step on the way to the most recent month's total? → **37.81 percent**
8. *range · numeric*: Counting increases as positive and decreases as negative, how many billions of dollars separate the highest and lowest changes among Treasury bills and the four bond maturity groups, from a year earlier to the most recent month shown? → **39.32 billions of dollars**
9. *comparison · binary*: Regardless of direction, is the "Bonds, 5 to 10 years" step leading to the most recent month's total longer than the "Bonds, over 10 years" step? → **Yes**
10. *either or · categorical*: Looking at the running total from the start bar through every step to the end bar, is the most recent month's total closer to the highest level or the lowest level reached along the way? → **the lowest level**

</details>

---

### 10100127_7

`matplotlib` · [code](../../artifacts/charts/10100127_7.py) · [questions and answer code](../../artifacts/qa/10100127_7.json)

A horizontal waterfall builds up Canada's official international reserves from US-dollar holdings through other currencies and IMF assets to the total in the latest month, so readers can compare step sizes, ranks and cumulative subtotals.

<img src="img/10100127_7.png" alt="10100127_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · binary*: True or false: by the end of the "Other convertible currencies" step, the running total had not reached 99 billion US dollars. → **True**
2. *ratio · numeric*: The value of "US dollar currency holdings" is how many times the value of "Other convertible currencies" in the chart? → **1.899 times**
3. *range · numeric*: Focusing on the "Other convertible currencies", "Special drawing rights" and "IMF reserve position" steps, what is the range between the largest and the smallest of the three? → **28.39 billions of US dollars**
4. *conditional · multiple choice*: If "US dollar currency holdings" grew by 25% and every other component stayed the same, roughly what level would "Total reserves" reach, in billions of US dollars?<br>A) 121<br>B) 127<br>C) 133<br>D) 139 → **D) 139**
5. *not applicable · categorical*: What is the value of the gold holdings step in the chart? → **Not Applicable**
6. *extreme of calculation · categorical*: Considering the running total reached at the end of each component step, after which component is it closest to 85% of "Total reserves"? → **Other convertible currencies**
7. *rank · multiple choice*: Which component ranks third by value among the steps that build up to "Total reserves"?<br>A) Other convertible currencies<br>B) Special drawing rights<br>C) IMF reserve position<br>D) Other reserve assets<br>E) US dollar currency holdings → **B) Special drawing rights**
8. *either or · categorical*: Which is larger in the chart: "Other convertible currencies" or "Special drawing rights and IMF reserve position combined"? → **Other convertible currencies**
9. *comparison · binary*: Is the "US dollar currency holdings" bar more than twice as long as the "Special drawing rights" and "IMF reserve position" bars put together? → **Yes**
10. *conditional · numeric*: Leaving "US dollar currency holdings" out of "Total reserves", what percentage of the remaining reserves do "Other convertible currencies" make up? → **52.32 percent**

</details>

---

### 14100058_9

`plotly` · [code](../../artifacts/charts/14100058_9.py) · [questions and answer code](../../artifacts/qa/14100058_9.json)

A 13-month running total of unemployed Canadians looking for full-time work, stepping month by month to the latest level, so readers can ask how the latest month compares with a year earlier and how large the last step was.

<img src="img/14100058_9.png" alt="14100058_9" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · categorical*: Looking at all 12 monthly changes shown, up to and including the most recent month's, in which month did the number looking for full-time work rise the most from the month before? → **2026-07**
2. *range · numeric*: Over the last 6 months shown, ending with the most recent one, how far apart were the highest and lowest monthly levels of people looking for full-time work? → **173.7 thousands of persons**
3. *negated · binary*: True or false: none of the last 6 monthly changes shown, ending with the most recent month's, was larger than 112 thousand persons in either direction. → **False**
4. *ratio · multiple choice*: Comparing the level bars at the two ends of the chart, by about what percentage did the number looking for full-time work change from the first month shown to the most recent month?<br>A) -14%<br>B) -11%<br>C) -8%<br>D) -5% → **C) -8%**
5. *not applicable · categorical*: What was the number of unemployed Canadians looking for part-time work in the most recent month shown? → **Not Applicable**
6. *either or · categorical*: Is the most recent month's level closer to the highest level or to the lowest level among the 13 months shown? → **the lowest level**
7. *conditional · binary*: If the number looking for full-time work changed by +144 thousand from its most recent level, would it be above the level reached three months before the most recent month? → **No**
8. *rank · numeric*: Counting from the highest, what rank does the most recent month's level hold among the levels of the 13 months shown? → **13 rank**
9. *trend · multiple choice*: Which description fits the last two monthly changes, with the most recent month's change coming second?<br>A) An increase followed by another increase<br>B) An increase followed by a decrease<br>C) A decrease followed by an increase<br>D) A decrease followed by another decrease → **B) An increase followed by a decrease**
10. *trend · numeric*: Whether up or down, how large was the step from the previous month's level to the most recent month's level? → **30.5 thousands of persons**

</details>

---

### 14100125_7

`altair` · [code](../../artifacts/charts/14100125_7.py) · [questions and answer code](../../artifacts/qa/14100125_7.json)

A waterfall of the number of unemployed Canadians whose last job ended in a temporary layoff, stepping month by month over a year to the latest level; readers can ask how the latest level compares with a year earlier and with other months.

<img src="img/14100125_7.png" alt="14100125_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · binary*: Is it true that the level in the most recent month shown was not above 35 thousand persons? → **Yes**
2. *trend · binary*: True or false: from the previous month to the most recent month shown, the level moved by more than 12 thousand persons, whether up or down. → **False**
3. *conditional · numeric*: If the largest monthly increase among the last 12 changes shown had not happened and every other change had stayed the same, what would the level in the most recent month have been? → **0.8 thousands of persons**
4. *trend · multiple choice*: By about how many thousand persons did the level change between the first month shown and the most recent month?<br>A) +4<br>B) +9<br>C) +14<br>D) +19 → **B) +9**
5. *range · numeric*: Considering the levels reached in the last 6 months shown, ending with the most recent month, how far apart are the highest and the lowest? → **21.2 thousands of persons**
6. *not applicable · categorical*: What was the number of unemployed persons whose last job ended in a permanent layoff in the most recent month shown? → **Not Applicable**
7. *either or · categorical*: Looking at the levels from the first month shown to the most recent month, is the most recent level closer to the highest level or the lowest level of that window? → **the lowest level**
8. *extreme of calculation · categorical*: Which month had the largest monthly decrease among the last 12 changes shown, up to and including the most recent month? → **2026-04**
9. *ratio · numeric*: Compared with the highest level reached in any of the 12 earlier months shown, what percentage of that peak is the most recent month's level? → **48.87 percent**
10. *rank · multiple choice*: Ignoring direction and ordering the 12 monthly changes shown from largest to smallest in size, where does the change in the most recent month fall?<br>A) 1st to 3rd<br>B) 4th to 6th<br>C) 7th to 9th<br>D) 10th to 12th → **C) 7th to 9th**

</details>

---

### 20100085_6

`seaborn` · [code](../../artifacts/charts/20100085_6.py) · [questions and answer code](../../artifacts/qa/20100085_6.json)

A horizontal waterfall from Canada's new motor vehicle unit sales a year earlier to the latest month, stepping through each province's change, so readers can judge the latest total and rank which provinces added or subtracted most.

<img src="img/20100085_6.png" alt="20100085_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *trend · multiple choice*: By about how many units did Canada's total new motor vehicle sales change from a year earlier to the most recent month shown?<br>A) +8,200<br>B) +10,000<br>C) +11,800<br>D) +13,600 → **C) +11,800**
2. *range · numeric*: Counting decreases as negative, how many units separate the highest and the lowest of the ten provincial changes from a year earlier to the most recent month shown? → **4,206 units**
3. *negated · numeric*: Counting B.C. &amp; Territories as one province, how many of the ten provinces shown did not sell more new motor vehicles in the most recent month shown than a year earlier? → **1 provinces**
4. *conditional · binary*: If Ontario's sales had not changed from a year earlier and every other step stayed as drawn, would Canada's total in the most recent month shown be above 174,200 units? → **Yes**
5. *not applicable · categorical*: What was the number of zero-emission vehicles sold in Quebec in the most recent month shown? → **Not Applicable**
6. *extreme of calculation · categorical*: Which province's sales changed the most in size, whether up or down, between a year earlier and the most recent month shown? → **Ontario**
7. *rank · multiple choice*: Ordering the four places below by their change from a year earlier to the most recent month shown, from the largest increase down to the largest decrease, which one comes second?<br>A) Quebec<br>B) Ontario<br>C) Alberta<br>D) B.C. &amp; Territories → **D) B.C. &amp; Territories**
8. *comparison · binary*: True or false: the running total reached just after Quebec's step is higher than Canada's total in the most recent month shown. → **False**
9. *ratio · numeric*: Adding up the sizes of all ten provincial changes from a year earlier to the most recent month shown, with increases and decreases both counted as positive, what percentage of that sum comes from Ontario? → **34.75 percent**
10. *either or · categorical*: Regardless of direction, which had the bigger change in vehicles sold from a year earlier to the most recent month shown: Alberta or B.C. &amp; Territories? → **B.C. &amp; Territories**

</details>

---

### 23100079_8

`plotly` · [code](../../artifacts/charts/23100079_8.py) · [questions and answer code](../../artifacts/qa/23100079_8.json)

A 13-month waterfall of turbo fuel consumed by major Canadian airlines, from the same month a year earlier to the latest month, so readers can judge the latest level against the dotted starting level and the size and direction of the latest monthly step.

<img src="img/23100079_8.png" alt="23100079_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *not applicable · categorical*: What was the number of hours flown by major Canadian airlines in the most recent month shown? → **Not Applicable**
2. *negated · binary*: True or false: the step for the most recent month did not move the level by more than 107 million litres in either direction. → **True**
3. *conditional · numeric*: If the largest monthly increase among the 12 steps up to the most recent month had not happened and every other step stayed the same, what level would the end bar reach? → **599.7 millions of litres**
4. *either or · categorical*: Considering the levels reached in all 13 months shown, is the most recent month's level closer to the highest level or to the lowest level? → **the highest level**
5. *ratio · numeric*: Adding up the steps from the first month shown to the most recent one, the combined size of all the decreases equals what percentage of the combined size of all the increases? → **97.87 percent**
6. *rank · numeric*: Counting from the highest, what rank does the most recent month's level hold among the levels of the 13 months shown (1 = highest)? → **4 rank**
7. *extreme of calculation · categorical*: Over the 12 monthly steps ending with the most recent month, which month had the largest decrease from the month before? → **2026-09**
8. *trend · multiple choice*: By about how many million litres did turbo fuel consumption change from the previous month to the most recent month shown?<br>A) -99<br>B) -77<br>C) -55<br>D) -33 → **B) -77**
9. *trend · binary*: Does the most recent monthly step go in the same direction (increase or decrease) as the step just before it? → **No**
10. *comparison · multiple choice*: How does the level in the most recent month shown compare with two earlier levels: the dotted starting level and the level two months before the most recent month?<br>A) Above both<br>B) Between them<br>C) Below both → **B) Between them**

</details>

---

### 23100312_6

`altair` · [code](../../artifacts/charts/23100312_6.py) · [questions and answer code](../../artifacts/qa/23100312_6.json)

A horizontal waterfall of the latest month's domestic passengers, adding the eight largest airports from west to east up to their total, so questions can ask how large each airport's step is, how airports rank, and how big the total is.

<img src="img/23100312_6.png" alt="23100312_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *comparison · binary*: True or false: Vancouver and Calgary together screened more than 714 thousand domestic passengers in the chart. → **True**
2. *rank · multiple choice*: Which airport adds the second-largest step to the total?<br>A) Vancouver<br>B) Calgary<br>C) Toronto Pearson<br>D) Montréal Trudeau → **A) Vancouver**
3. *ratio · numeric*: What percentage of the "All eight airports" bar has been reached once the first four airports, Vancouver through Winnipeg, have been added? → **53.19 percent**
4. *either or · categorical*: Is Edmonton's number of domestic passengers closer to that of Winnipeg or Montréal Trudeau? → **Montréal Trudeau**
5. *negated · numeric*: How many of the eight airports did not reach half the domestic passenger count of the largest single airport in the chart? → **5 airports**
6. *not applicable · categorical*: What was the number of transborder passengers screened at Calgary in the month shown? → **Not Applicable**
7. *either or · categorical*: Compared with Toronto Pearson's step, is the combined length of the Ottawa, Montréal Trudeau and Halifax steps larger or smaller? → **smaller**
8. *conditional · binary*: If Calgary had screened 290 thousand more domestic passengers than the chart shows, would its step be longer than Toronto Pearson's? → **Yes**
9. *extreme of calculation · numeric*: When the eight airports are ordered by number of domestic passengers, what is the largest gap, in thousands of passengers, between two airports with neighbouring ranks? → **166.5 thousands of passengers**
10. *range · multiple choice*: Based on the eight airport steps, about how far apart are the largest and the smallest, in thousands of passengers?<br>A) 352<br>B) 452<br>C) 552<br>D) 652 → **B) 452**

</details>

---

### 24100050_8

`seaborn` · [code](../../artifacts/charts/24100050_8.py) · [questions and answer code](../../artifacts/qa/24100050_8.json)

A horizontal waterfall walks from last year's to the latest month's count of visitors to Canada from outside the US, through each home region's change, so the latest total and the largest gains and losses can be asked about.

<img src="img/24100050_8.png" alt="24100050_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · multiple choice*: Order these four regions by their change from a year earlier to the most recent month shown, from the largest increase down to the largest decrease. Which one ranks second?<br>A) Americas (excl. US)<br>B) Western Europe<br>C) Northeast Asia<br>D) Southern Asia → **C) Northeast Asia**
2. *comparison · binary*: True or false: the total for the most recent month shown was above 771 thousand visitors. → **True**
3. *conditional · multiple choice*: If the region with the longest change bar had instead recorded no change from a year earlier, with every other step the same, about what would the most recent month's total have been, in thousands of visitors?<br>A) 767<br>B) 774<br>C) 781<br>D) 788 → **A) 767**
4. *negated · numeric*: Of all the change bars between the two Total bars, how many are not at least half as long as the longest one, going by the size of the change to the most recent month shown? → **9 bars**
5. *extreme of calculation · categorical*: Working down the steps from Americas (excl. US) to Oceania that lead towards the most recent month's total, immediately after which region's step is the running total at its highest? → **Southern Asia**
6. *range · numeric*: Counting increases as positive and decreases as negative, what is the range (highest minus lowest) of the changes from a year earlier to the most recent month across all the steps between the two Total bars, in thousands of visitors? → **14.27 thousands of visitors**
7. *either or · categorical*: Which changed by the larger number of visitors, regardless of direction, between a year earlier and the most recent month shown: Northern Europe or Southeast Asia? → **Northern Europe**
8. *trend · binary*: Taking Northeast Asia, Southeast Asia and Southern Asia together, did their combined number of visitors rise from a year earlier to the most recent month shown? → **Yes**
9. *ratio · numeric*: Focusing on the size of each step towards the most recent month's total, whether up or down, the longest change bar is how many times as long as the second-longest? → **1.201 times**
10. *not applicable · categorical*: What was the change in the number of visitors from the Caribbean between a year earlier and the most recent month shown? → **Not Applicable**

</details>

---

### 33100163_6

`matplotlib` · [code](../../artifacts/charts/33100163_6.py) · [questions and answer code](../../artifacts/qa/33100163_6.json)

A waterfall walks the New Zealand dollar's value in Canadian dollars through its last 12 monthly changes, so readers can compare the latest rate with a year earlier and judge the latest monthly step.

<img src="img/33100163_6.png" alt="33100163_6" width="640">

<details>
<summary><b>Questions (9)</b></summary>

1. *ratio · numeric*: Add up the sizes of all the monthly steps shown, up to and including the most recent month, counting increases and decreases alike. What percentage of that combined movement came from increases? → **45.11 percent**
2. *comparison · binary*: True or false: in the most recent month shown, one New Zealand dollar was worth more than &#36;0.790 Canadian. → **False**
3. *range · numeric*: Across all the monthly rates traced by the chart, from the first month shown to the most recent, what is the difference between the highest and the lowest rate? → **0.0362 Canadian dollars**
4. *negated · numeric*: Considering every month after the first one shown, through the most recent month, in how many did the rate not end up above the dashed line? → **1 months**
5. *extreme of calculation · categorical*: Looking at the monthly steps up to and including the most recent month, in which month was the step largest in size, whether an increase or a decrease? → **2026-03**
6. *trend · multiple choice*: By how many Canadian dollars did the rate change from the first month shown to the most recent month?<br>A) -0.010<br>B) -0.005<br>C) +0.000<br>D) +0.005 → **A) -0.010**
7. *conditional · binary*: If the rate changed by +0.010 Canadian dollars from its most recent month's level, would it be above the midpoint between the highest and lowest monthly rates shown? → **No**
8. *either or · categorical*: Regardless of direction, which month had the larger step: the most recent month or the previous month? → **the most recent month**
9. *trend · numeric*: Focusing on the last three monthly steps shown, ending with the most recent month, how large was their combined net change in the rate, in absolute terms? → **0.0362 Canadian dollars**

</details>
