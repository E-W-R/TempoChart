# Chart gallery: Multi-line

[Line (10)](line.md) · **Multi-line (9)** · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every multi-line chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 10100127_3

`matplotlib` · [code](../../artifacts/charts/10100127_3.py) · [questions and answer code](../../artifacts/qa/10100127_3.json)

Four main reserve components over the last three years, labelled directly at their line ends, so readers can compare their latest levels and recent direction.

<img src="img/10100127_3.png" alt="10100127_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · multiple choice*: Ranking the four lines by level in the most recent month shown, what is the approximate value of the second-highest one, in billions of US dollars?<br>A) 20<br>B) 24<br>C) 28<br>D) 32 → **D) 32**
2. *range · numeric*: Over the last 12 months shown, how far apart were the highest and lowest levels of the US dollars line? → **7.297 billions of US dollars**
3. *trend · numeric*: By how much did the gap between the US dollars line and the Other currencies line change from the first month shown to the most recent month (positive if it widened, negative if it narrowed)? → **-8.231 billions of US dollars**
4. *ratio · numeric*: What percentage of the combined value of the four components shown did US dollars make up in the most recent month? → **50.74 percent**
5. *conditional · binary*: If the US dollars component dropped by 33 billion from its level in the most recent month shown while Other currencies stayed unchanged, would it still be above Other currencies? → **No**
6. *trend · multiple choice*: Dividing the span from the first month shown to the most recent month into three equal parts, in which part did the US dollars line reach its highest point?<br>A) The earliest third<br>B) The middle third<br>C) The latest third → **B) The middle third**
7. *not applicable · categorical*: What was the value of Canada's gold reserves, in billions of US dollars, in the most recent month shown? → **Not Applicable**
8. *either or · categorical*: Considering all months from the first shown to the most recent, is the latest level of the Other currencies line closer to its highest level or its lowest level? → **its highest level**
9. *negated · binary*: True or false: neither Other currencies nor SDRs stood higher in the most recent month than in the first month shown. → **False**
10. *comparison · numeric*: Compared with Other currencies and SDRs added together, how large is the absolute difference from the US dollars component in the most recent month shown? → **5.812 billions of US dollars**

</details>

---

### 10100132_3

`altair` · [code](../../artifacts/charts/10100132_3.py) · [questions and answer code](../../artifacts/qa/10100132_3.json)

Total, energy and non-energy commodity price indexes on a log scale, taking the same month in each of the last 50 years. The latest point shows how far energy has moved from the rest of the basket compared with past decades.

<img src="img/10100132_3.png" alt="10100132_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *comparison · binary*: True or false: the "Total, all commodities" line stood above 747 at the most recent year's point. → **False**
2. *ratio · numeric*: At the most recent point shown, the Energy index is how many times the "Total excluding energy" index? → **2.725 times**
3. *extreme of calculation · categorical*: Which of the three lines had the smallest percentage change, regardless of direction, between the previous year's point and the most recent one? → **Total excluding energy**
4. *not applicable · categorical*: What was the value of the Metals and Minerals index in the most recent year shown? → **Not Applicable**
5. *range · numeric*: Looking at the Energy line over the last 10 yearly points shown, including the most recent, how many index points separate its highest value from its lowest? → **812.8 index points**
6. *trend · multiple choice*: From the first point shown to the most recent one, by approximately what percentage did the "Total excluding energy" index change?<br>A) +256%<br>B) +306%<br>C) +356%<br>D) +406% → **A) +256%**
7. *rank · multiple choice*: Among the last 10 yearly points on the "Total, all commodities" line, where does the most recent point rank, counting from the highest?<br>A) 1st or 2nd<br>B) 3rd to 5th<br>C) 6th to 8th<br>D) 9th or 10th → **A) 1st or 2nd**
8. *negated · binary*: Is it true that none of the earlier points on the "Total excluding energy" line is higher than its most recent point? → **Yes**
9. *either or · categorical*: Measured in index points, was the gap between the Energy and "Total excluding energy" lines wider in the most recent year or the previous year shown? Answer "the most recent year" or "the previous year". → **the most recent year**
10. *trend · numeric*: Focusing on the Energy line's last 12 yearly points, up to and including the most recent, how many of them are higher than the point one year before? → **6 points**

</details>

---

### 14100125_1

`matplotlib` · [code](../../artifacts/charts/14100125_1.py) · [questions and answer code](../../artifacts/qa/14100125_1.json)

Unemployed job losers by age group in Canada, shown for the same month in each of the last 40 years, with the prime-age series emphasised so its latest level can be compared with earlier years and with the other age groups.

<img src="img/14100125_1.png" alt="14100125_1" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *trend · multiple choice*: By about how many thousand persons did the "25 to 54 years" line change from the previous year shown to the most recent year shown?<br>A) -139<br>B) -99<br>C) -59<br>D) -19 → **D) -19**
2. *range · numeric*: At the most recent year shown, how many thousand persons separate the highest of the three age-group lines from the lowest? → **194.5 thousands of persons**
3. *either or · categorical*: Looking at the "15 to 24 years" line from the first year shown to the most recent, is its most recent value closer to its highest value or its lowest value? → **its lowest value**
4. *trend · binary*: Did the "15 to 24 years" line and the "55 years and over" line move in the same direction from the previous year shown to the most recent one? → **No**
5. *ratio · numeric*: In the most recent year shown, the number of unemployed job losers aged 25 to 54 years was how many times the number aged 15 to 24 years? → **2.928 times**
6. *extreme of calculation · multiple choice*: Which age group's most recent value is the largest relative to its own average over the last 10 years shown (including the most recent year)?<br>A) 15 to 24 years<br>B) 25 to 54 years<br>C) 55 years and over → **B) 25 to 54 years**
7. *negated · numeric*: Of the last 10 years shown, counting the most recent one, how many had a "25 to 54 years" value that did not exceed the most recent value? → **7 years**
8. *conditional · binary*: If the "25 to 54 years" line fell by 224 thousand persons from its most recent value while the other lines stayed put, would it still be above the most recent value of the "15 to 24 years" line? → **No**
9. *not applicable · categorical*: What was the number of unemployed job losers on temporary layoff among those aged 25 to 54 years in the most recent year shown? → **Not Applicable**
10. *comparison · numeric*: Focusing on the "55 years and over" line, what is the absolute difference, in thousands of persons, between its value in the most recent year shown and its value in the first year shown? → **65.5 thousands of persons**

</details>

---

### 14100223_4

`matplotlib` · [code](../../artifacts/charts/14100223_4.py) · [questions and answer code](../../artifacts/qa/14100223_4.json)

Average weekly earnings for the industrial aggregate in Canada (emphasised) and four large provinces, shown for the same month in each of the last 20 years, so readers can rank the provinces at the latest period and compare it with earlier years.

<img src="img/14100223_4.png" alt="14100223_4" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *not applicable · categorical*: What were average weekly earnings in Manitoba in the most recent year shown? → **Not Applicable**
2. *range · numeric*: Looking only at the four provinces, how many dollars per week separate the highest and lowest average weekly earnings in the most recent year shown? → **107.4 dollars per week**
3. *extreme of calculation · categorical*: Which of the four provinces had the largest percentage increase in average weekly earnings between the first year shown and the most recent one? → **British Columbia**
4. *conditional · binary*: If Quebec's average weekly earnings were &#36;50 higher than they are in the most recent year shown, and Ontario's stayed the same, would Quebec be above Ontario? → **No**
5. *trend · multiple choice*: By about how many dollars per week did British Columbia's average weekly earnings change from the previous year shown to the most recent one?<br>A) +5<br>B) +35<br>C) +65<br>D) +95 → **C) +65**
6. *either or · categorical*: In the most recent year shown, is the Canada line closer to the line for Ontario or British Columbia? → **British Columbia**
7. *trend · numeric*: Focusing on Alberta, by how many dollars per week did average weekly earnings change from the first year shown to the most recent one? → **523.9 dollars per week**
8. *ratio · numeric*: Canada's average weekly earnings in the most recent year shown are how many times their level in the first year shown? → **1.716 times**
9. *comparison · binary*: True or false: the dollar gap between the Alberta and Canada lines is wider in the most recent year shown than it was in the first year shown. → **False**
10. *rank · multiple choice*: Among the five lines, which one ranks third from the top in the most recent year shown?<br>A) Canada<br>B) Quebec<br>C) Ontario<br>D) Alberta<br>E) British Columbia → **E) British Columbia**

</details>

---

### 16100011_2

`plotly` · [code](../../artifacts/charts/16100011_2.py) · [questions and answer code](../../artifacts/qa/16100011_2.json)

Long-run seasonally adjusted manufacturing sales for the five largest CMAs, labelled directly at the line ends, so questions can compare their latest values and how far each has moved from earlier years.

<img src="img/16100011_2.png" alt="16100011_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · binary*: True or false: in the most recent month shown, Vancouver's manufacturing sales were not above 3.2 billion dollars. → **False**
2. *range · multiple choice*: What is the spread, in billions of dollars, between the highest and the lowest of the five cities' sales in the most recent month shown?<br>A) 10.7<br>B) 11.7<br>C) 12.7<br>D) 13.7 → **A) 10.7**
3. *conditional · numeric*: Excluding the city with the highest sales, what is the average of the remaining four cities' manufacturing sales in the most recent month shown, in billions of dollars? → **5.275 billions of dollars**
4. *trend · binary*: From the first month shown to the most recent one, did Montréal's manufacturing sales change by more than 3.7 billion dollars? → **Yes**
5. *not applicable · categorical*: What was the level of durable goods sales in Toronto in the most recent month shown? → **Not Applicable**
6. *rank · categorical*: Judging by the end points of the lines, which city has the third-highest manufacturing sales in the most recent month shown? → **Edmonton**
7. *comparison · numeric*: How many billions of dollars separate Montréal's and Vancouver's manufacturing sales in the most recent month shown? → **5.881 billions of dollars**
8. *ratio · numeric*: Toronto's manufacturing sales in the most recent month shown are how many times their level in the first month shown? → **1.82 times**
9. *either or · categorical*: Based on the most recent month shown, which had the larger manufacturing sales: "Montréal alone" or "Vancouver, Calgary and Edmonton combined"? → **Vancouver, Calgary and Edmonton combined**
10. *extreme of calculation · multiple choice*: Compare each city's most recent value with the highest point its own line reaches anywhere on the chart. Which city is furthest below its peak in percentage terms?<br>A) Toronto<br>B) Montréal<br>C) Vancouver<br>D) Calgary<br>E) Edmonton → **A) Toronto**

</details>

---

### 18100245_1

`plotly` · [code](../../artifacts/charts/18100245_1.py) · [questions and answer code](../../artifacts/qa/18100245_1.json)

Long-run Canadian average prices of four everyday meat cuts, with the latest month marked so readers can rank and compare the cuts' current prices against their history.

<img src="img/18100245_1.png" alt="18100245_1" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *range · numeric*: In the most recent month shown, how many dollars per kilogram separate the most expensive of the four cuts from the cheapest? → **14.59 dollars per kilogram**
2. *not applicable · categorical*: What was the average retail price of pork rib cuts in the most recent month shown? → **Not Applicable**
3. *rank · multiple choice*: Ranking the four cuts by the percentage change in their price from the first month shown to the most recent one, from the largest increase down, which cut comes second?<br>A) Ground beef<br>B) Beef stewing cuts<br>C) Pork loin cuts<br>D) Whole chicken → **B) Beef stewing cuts**
4. *trend · binary*: True or false: the price of ground beef rose by more than &#36;6.82 per kilogram between the first month shown and the most recent month. → **True**
5. *either or · categorical*: Comparing the first month shown with the most recent one, which price changed by more dollars per kilogram: Pork loin cuts or Whole chicken? → **Whole chicken**
6. *negated · binary*: Is it true that the whole chicken price was not above &#36;7.55 per kilogram in the most recent month shown? → **No**
7. *ratio · numeric*: At the dotted line marking the most recent month, the price of beef stewing cuts was how many times the price of pork loin cuts? → **2.468 times**
8. *comparison · multiple choice*: How much more did a kilogram of beef stewing cuts cost than a kilogram of ground beef in the most recent month shown?<br>A) &#36;6.21<br>B) &#36;6.81<br>C) &#36;7.41<br>D) &#36;8.01 → **A) &#36;6.21**
9. *extreme of calculation · categorical*: Based on the percentage change from the same month a year earlier to the most recent month shown, which cut's price had the greatest increase (or the smallest decrease, if all fell)? → **Whole chicken**
10. *conditional · numeric*: Leaving out whichever cut is the most expensive in the most recent month shown, what is the average price of the other three cuts in that month? → **11.64 dollars per kilogram**

</details>

---

### 18100266_1

`matplotlib` · [code](../../artifacts/charts/18100266_1.py) · [questions and answer code](../../artifacts/qa/18100266_1.json)

The total IPPI, drawn in a strong colour, against four muted major commodity groups over the last five years, so readers can compare where each index stands now relative to the total and to its recent path.

<img src="img/18100266_1.png" alt="18100266_1" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: Is the most recent Animal feed index closer to its highest value or its lowest value over the whole period shown, up to and including the most recent month? → **its highest value**
2. *comparison · binary*: In the most recent month shown, is the Basic chemicals index higher than the average of the Iron &amp; steel products and Animal feed indexes? → **No**
3. *extreme of calculation · categorical*: Compared with the Total IPPI line, which of the four commodity groups has the smallest gap to it, in either direction, in the most recent month shown? → **Iron &amp; steel products**
4. *not applicable · categorical*: What was the index value for Chicken and turkey feed in the most recent month shown? → **Not Applicable**
5. *range · numeric*: How many index points separate the highest and lowest of the five lines in the most recent month shown? → **57.7 index points**
6. *conditional · numeric*: Excluding whichever of the five lines is highest in the most recent month shown, what is the average index value of the remaining four lines in that month? → **140.9 index, 202001=100**
7. *negated · binary*: True or false: apart from the Total IPPI line, no line stood above 204 in the most recent month shown. → **True**
8. *rank · multiple choice*: Counting from the highest, which line ranks third in the most recent month shown?<br>A) Total IPPI<br>B) Basic chemicals<br>C) Iron &amp; steel products<br>D) Aluminum products<br>E) Animal feed → **C) Iron &amp; steel products**
9. *trend · multiple choice*: By about how many index points did the Aluminum products line change from the first month shown to the most recent month?<br>A) +42<br>B) +49<br>C) +56<br>D) +63 → **A) +42**
10. *trend · numeric*: Focusing on the Iron &amp; steel products line, how many index points below its highest value over the whole period shown is its value in the most recent month? → **26.4 index points**

</details>

---

### 25100015_2

`matplotlib` · [code](../../artifacts/charts/25100015_2.py) · [questions and answer code](../../artifacts/qa/25100015_2.json)

Total monthly electricity generation in six provinces over their full unbroken history, with Alberta emphasised. Readers can compare provincial levels and seasonal swings at the latest month.

<img src="img/25100015_2.png" alt="25100015_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *conditional · numeric*: Excluding Quebec and Ontario, what is the average generation of the remaining provinces shown in the most recent month? → **4.526 million MWh**
2. *trend · multiple choice*: By how many million MWh did Ontario's monthly generation change between the first month shown and the most recent month shown?<br>A) -4.2<br>B) -3.2<br>C) -2.2<br>D) -1.2 → **D) -1.2**
3. *not applicable · categorical*: What was New Brunswick's electricity generation in the most recent month shown? → **Not Applicable**
4. *rank · multiple choice*: Counting from the highest, which province ranks fifth of the six lines in the most recent month shown?<br>A) Alberta<br>B) British Columbia<br>C) Manitoba<br>D) Saskatchewan → **C) Manitoba**
5. *either or · categorical*: Looking at the last 24 months shown, is Quebec's most recent generation closer to its highest value or its lowest value of that window? → **its lowest value**
6. *negated · binary*: True or false: neither Alberta nor British Columbia generated more than 6.2 million MWh in the most recent month shown. → **False**
7. *trend · binary*: Did Quebec's electricity generation rise from the previous month shown to the most recent month? → **No**
8. *range · numeric*: How wide is the spread, in million MWh, between the highest and lowest of the six provinces' end points in the most recent month shown? → **11.69 million MWh**
9. *comparison · numeric*: Focusing on the most recent month shown, what is the absolute difference in million MWh between Ontario's generation and the combined generation of Alberta and British Columbia? → **0.2796 million MWh**
10. *extreme of calculation · categorical*: For which province is generation in the most recent month shown the smallest percentage of that province's own highest value on the chart? → **Quebec**

</details>

---

### 33100163_2

`matplotlib` · [code](../../artifacts/charts/33100163_2.py) · [questions and answer code](../../artifacts/qa/33100163_2.json)

Four major currencies traced over the table's full history in Canadian dollars, with the latest month marked, so readers can compare current levels and long-run moves.

<img src="img/33100163_2.png" alt="33100163_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *range · numeric*: In the most recent month shown, what is the difference, in Canadian dollars, between the highest and the lowest of the four lines? → **0.4589 Canadian dollars**
2. *rank · multiple choice*: Which of these is closest to the value of the second-highest line in the most recent month shown?<br>A) &#36;1.71<br>B) &#36;1.77<br>C) &#36;1.83<br>D) &#36;1.89 → **A) &#36;1.71**
3. *trend · binary*: True or false: from the first month shown to the most recent one, the Euro rose by more than &#36;0.13. → **True**
4. *conditional · numeric*: Excluding whichever currency is highest in the most recent month shown, what is the average value of the remaining three in that month? → **1.566 Canadian dollars per unit of currency**
5. *comparison · numeric*: Compare the Swiss franc's value in the most recent month shown with the U.K. pound's value in the first month shown: by how many Canadian dollars do they differ, in absolute terms? → **0.0786 Canadian dollars**
6. *negated · binary*: Is it true that the U.K. pound's value in the most recent month shown is not more than &#36;0.32 above its lowest value between the first month shown and the most recent one? → **No**
7. *ratio · multiple choice*: Focusing on the most recent month shown, the U.S. dollar's value is about what percentage of the U.K. pound's value?<br>A) 71%<br>B) 76%<br>C) 81%<br>D) 86% → **B) 76%**
8. *not applicable · categorical*: What was the value of the Australian dollar, in Canadian dollars per unit, in the most recent month shown? → **Not Applicable**
9. *extreme of calculation · categorical*: Measured in Canadian dollars, which currency's value in the most recent month shown is furthest below its own highest value from the first month shown to the most recent one? → **Euro**
10. *either or · categorical*: In the most recent month shown, is the Swiss franc closer in value to the U.K. pound line or the Euro line? → **the Euro line**

</details>
