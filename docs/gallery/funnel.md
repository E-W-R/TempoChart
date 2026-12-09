# Chart gallery: Funnel

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · **Funnel (5)** · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every funnel chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 10100108_6

`altair` · [code](../../artifacts/charts/10100108_6.py) · [questions and answer code](../../artifacts/qa/10100108_6.json)

A three-stage funnel of the Bank of Canada's latest month-end balance sheet, from total assets to Government of Canada bonds to bonds over 10 years, so readers can judge how much of the portfolio is bonds and how much of those are long-dated.

<img src="img/10100108_6.png" alt="10100108_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *comparison · binary*: True or false: Total assets exceed Government of Canada bonds by more than 119 billion dollars in the chart. → **False**
2. *extreme of calculation · numeric*: Considering the drop in bar width from each stage of the funnel to the next, what is the largest single drop, in billions of dollars? → **95.23 billions of dollars**
3. *rank · multiple choice*: Suppose the Total assets bar is split into three non-overlapping parts using the stages shown. Which of these parts ranks second by size?<br>A) Assets other than Government of Canada bonds<br>B) Government of Canada bonds other than those over 10 years<br>C) Government of Canada bonds over 10 years → **B) Government of Canada bonds other than those over 10 years**
4. *extreme of calculation · multiple choice*: Express each of the two lower stages as a percentage of the stage directly above it. What is the smaller of these two percentages?<br>A) 22%<br>B) 29%<br>C) 36%<br>D) 43% → **C) 36%**
5. *conditional · binary*: If 10 billion dollars of the bonds over 10 years were sold, shrinking both that stage and Government of Canada bonds by this amount, would bonds over 10 years still make up more than 24% of Government of Canada bonds? → **Yes**
6. *range · numeric*: How many billions of dollars separate the widest and the narrowest bars of the funnel? → **182.7 billions of dollars**
7. *ratio · numeric*: Based on the chart, what percentage of Total assets is held in bonds over 10 years? → **21.37 percent**
8. *either or · categorical*: Is the share of Total assets made up by Government of Canada bonds above or below 63%? → **below**
9. *not applicable · categorical*: What was the value of the Government of Canada Treasury Bills held by the Bank of Canada in the chart? → **Not Applicable**
10. *negated · numeric*: How many of the stages shown in the funnel do not exceed 127 billion dollars? → **1 stages**

</details>

---

### 14100021_5

`plotly` · [code](../../artifacts/charts/14100021_5.py) · [questions and answer code](../../artifacts/qa/14100021_5.json)

Nested labour-market stages for Ontario residents aged 15 to 24 (population > labour force > employed > employed full-time) in the latest school month, so readers can judge each stage's size and the drop between stages.

<img src="img/14100021_5.png" alt="14100021_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: Expressed as a percentage of the bar for the population aged 15 to 24, is the Employed bar above 42% or below 42%? Answer "above" or "below". → **above**
2. *ratio · numeric*: The population aged 15 to 24 is how many times the number of people employed full-time in the chart? → **4.301 times**
3. *extreme of calculation · multiple choice*: For each of the three steps down the funnel, take the drop as a percentage of the stage before it. About how large is the biggest of these percentage drops?<br>A) 51%<br>B) 57%<br>C) 63%<br>D) 69% → **A) 51%**
4. *negated · binary*: True or false: the number of young people in the labour force did not reach 1,200 thousand. → **True**
5. *not applicable · categorical*: What was the number of employed full-time students aged 15 to 24 in Ontario in the month shown? → **Not Applicable**
6. *conditional · binary*: If 250 thousand of the people who are employed but not full-time switched to full-time work, with total employment unchanged, would the Employed full-time bar be more than two-thirds as wide as the Employed bar? → **Yes**
7. *either or · categorical*: Looking at the drop from the population aged 15 to 24 to those in the labour force, is it larger or smaller than 750 thousand persons? → **larger**
8. *comparison · numeric*: How many more young people, in thousands, were in the labour force than were employed full-time? → **653.6 thousands of persons**
9. *range · numeric*: Consider the three drops between consecutive stages of the funnel, in thousands of persons. What is the difference between the largest and the smallest of these drops? → **714 thousands of persons**
10. *rank · multiple choice*: When the absolute drops between consecutive stages are ranked from largest to smallest, approximately how big is the one in second place?<br>A) 400 thousand<br>B) 480 thousand<br>C) 560 thousand<br>D) 640 thousand → **B) 480 thousand**

</details>

---

### 14100471_6

`seaborn` · [code](../../artifacts/charts/14100471_6.py) · [questions and answer code](../../artifacts/qa/14100471_6.json)

A funnel from the population of recent immigrants in Canada (landed 5 or less years earlier) to the labour force, employment and full-time employment at the latest month, so readers can judge how large each stage is and where the biggest drop occurs.

<img src="img/14100471_6.png" alt="14100471_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · numeric*: Express each bar below the top one as a percentage of the bar directly above it. What is the lowest of these percentages in the chart? → **76.89 percent**
2. *not applicable · categorical*: What is the number of women among the recent immigrants employed full-time in the chart? → **Not Applicable**
3. *rank · multiple choice*: Of the three drops in number of persons between one stage and the next, about how large is the second-largest drop?<br>A) 50 thousand<br>B) 90 thousand<br>C) 130 thousand<br>D) 170 thousand → **D) 170 thousand**
4. *range · numeric*: How many thousand persons separate the widest bar from the narrowest bar in the funnel? → **687.7 thousands of persons**
5. *rank · numeric*: For each of the three steps down the funnel, consider the percentage of the upper stage that remains in the stage directly below. Ranking these three percentages from highest to lowest, what is the one in second place? → **85.21 percent**
6. *negated · binary*: True or false: the number of persons in the "Employed" stage does not exceed 1,280 thousand. → **True**
7. *either or · categorical*: Compared with 51% of the "Population aged 15+" bar, is the width of the "Employed full-time" bar above or below that level? → **above**
8. *ratio · numeric*: What percentage of the recent immigrants in the labour force are employed full-time, based on the chart? → **77.31 percent**
9. *comparison · multiple choice*: Focusing on numbers of persons, how does the drop from "Population aged 15+" to "In the labour force" compare with the drop from "In the labour force" to "Employed"?<br>A) The first drop is less than 2.5 times the second<br>B) The first drop is 2.5 to 3.5 times the second<br>C) The first drop is more than 3.5 times the second → **B) The first drop is 2.5 to 3.5 times the second**
10. *conditional · binary*: If the "Employed full-time" stage gained 90 thousand persons while the "Employed" stage stayed as shown, would the "Employed full-time" bar become wider than the "Employed" bar? → **No**

</details>

---

### 24100050_9

`matplotlib` · [code](../../artifacts/charts/24100050_9.py) · [questions and answer code](../../artifacts/qa/24100050_9.json)

A funnel of visitors entering via Quebec narrows from all non-residents to those from outside the US, from Europe and from Western Europe, so the latest month's nested sizes and the drops between them can be compared.

<img src="img/24100050_9.png" alt="24100050_9" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · multiple choice*: Consider the percentage drop from each bar to the one directly below it in the chart. Which step has the second-largest percentage drop?<br>A) From "All non-resident visitors" to "From outside the US"<br>B) From "From outside the US" to "From Europe"<br>C) From "From Europe" to "From Western Europe" → **B) From "From outside the US" to "From Europe"**
2. *extreme of calculation · numeric*: If each bar below the top one is expressed as a percentage of the bar directly above it, what is the highest of these percentages in the chart? → **73.99 percent**
3. *negated · binary*: True or false: the number of visitors in the "From outside the US" bar was not above 188 thousand. → **True**
4. *comparison · numeric*: How many fewer visitors, in thousands, are in the "From Western Europe" bar than in the "From outside the US" bar? → **76.25 thousands of visitors**
5. *either or · categorical*: Compared with the "From outside the US" bar, does the "From Europe" bar represent more than half or less than half as many visitors? → **more than half**
6. *not applicable · categorical*: What was the number of visitors from Northern Europe entering via Quebec in the month shown in the chart? → **Not Applicable**
7. *conditional · binary*: If the "From outside the US" bar shrank by 69 thousand visitors while the other bars stayed as drawn, would it still be wider than the "From Europe" bar? → **No**
8. *ratio · numeric*: What percentage of all non-resident visitors in the chart came from Western Europe? → **19.43 percent**
9. *range · multiple choice*: Focusing on the full widths of the bars, what is the difference in visitors between the widest and the narrowest bar in the chart?<br>A) 329 thousand<br>B) 362 thousand<br>C) 395 thousand<br>D) 428 thousand → **A) 329 thousand**
10. *not applicable · categorical*: What was the number of visitors from Western Europe entering Canada via Ontario in the month shown in the chart? → **Not Applicable**

</details>

---

### 36100639_6

`altair` · [code](../../artifacts/charts/36100639_6.py) · [questions and answer code](../../artifacts/qa/36100639_6.json)

A three-stage funnel narrows Canadian households' non-mortgage loans to chartered-bank lines of credit, then to lines excluding home equity lines, so the latest month's balances can be read and compared by bar width.

<img src="img/36100639_6.png" alt="36100639_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · multiple choice*: Rank these three amounts in billions of dollars from largest to smallest, as read from the chart. Which one comes second?<br>A) The drop from the top bar to the middle bar<br>B) The drop from the middle bar to the bottom bar<br>C) The full width of the bottom bar → **B) The drop from the middle bar to the bottom bar**
2. *rank · numeric*: Of the two stage-to-stage drops in the funnel, what is the size, in billions of dollars, of the one that ranks second by absolute amount? → **176.4 billions of dollars**
3. *not applicable · categorical*: What was the outstanding balance on chartered banks' credit cards in the most recent month shown? → **Not Applicable**
4. *either or · categorical*: Judging by full widths, is the value of the middle bar closer to that of the top bar or the bottom bar? → **the bottom bar**
5. *extreme of calculation · multiple choice*: Express each of the two lower bars as a percentage of the bar directly above it. About how large is the higher of these two percentages?<br>A) 31%<br>B) 39%<br>C) 47%<br>D) 55% → **A) 31%**
6. *ratio · numeric*: The balance for "Lines of credit excl. home equity (chartered banks)" is what percentage of the balance for "Non-mortgage loans" in the chart? → **9.364 percent**
7. *comparison · binary*: True or false: in the chart, the balance for "Lines of credit (chartered banks)" is greater than 289 billion dollars. → **False**
8. *range · numeric*: How many billions of dollars separate the widest bar from the narrowest bar in the funnel? → **763.5 billions of dollars**
9. *conditional · binary*: If the balance in the bottom bar increased by 117 billion dollars while the middle bar stayed unchanged, would the bottom bar become wider than the middle bar? → **No**
10. *negated · numeric*: Based on the two upper bars, what percentage of the "Non-mortgage loans" balance is not part of "Lines of credit (chartered banks)"? → **69.7 percent**

</details>
