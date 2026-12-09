# Chart gallery: Box

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · **Box (9)** · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every box chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 14100017_9

`matplotlib` · [code](../../artifacts/charts/14100017_9.py) · [questions and answer code](../../artifacts/qa/14100017_9.json)

Box plots of the monthly youth (15 to 24) participation rate in each province over the last 60 months, with the latest month marked so readers can rank provinces now and see where each sits within its own seasonal range.

<img src="img/14100017_9.png" alt="14100017_9" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · numeric*: How many of the provinces shown have a most recent month's marker that does not lie above their own median line for the last 60 months shown? → **8 provinces**
2. *rank · multiple choice*: Looking only at the markers for the most recent month, what is approximately the third-highest participation rate among the provinces shown?<br>A) 60%<br>B) 62%<br>C) 64%<br>D) 66% → **B) 62%**
3. *either or · categorical*: In the most recent month shown, which is further, in absolute terms, from the median line of its own box: the Que. marker or the Man. marker? → **the Man. marker**
4. *extreme of calculation · multiple choice*: Among the four provinces listed, which one has the largest vertical distance between its most recent month's marker and the end of its own upper whisker?<br>A) N.S.<br>B) Ont.<br>C) Sask.<br>D) B.C. → **A) N.S.**
5. *conditional · binary*: If the lowest of the most recent month's markers were 6 percentage points higher and the others stayed where they are, would it be above the marker that is currently the highest? → **No**
6. *range · numeric*: Over the last 60 months shown, ending at the most recent one, how many percentage points separate the highest provincial median line from the lowest? → **8.6 percentage points**
7. *ratio · numeric*: Based on the markers for the most recent month, the youth participation rate in N.L. is what percentage of the rate in Que.? → **93.42 percent**
8. *extreme of calculation · categorical*: Which province has the longest box, measured from lower quartile to upper quartile, over the last 60 months shown up to the most recent one? → **P.E.I.**
9. *not applicable · categorical*: What was the participation rate of young women in Ont. in the most recent month shown? → **Not Applicable**
10. *comparison · binary*: True or false: the youth participation rate in Alta. was above 63% in the most recent month shown. → **False**

</details>

---

### 14100036_5

`altair` · [code](../../artifacts/charts/14100036_5.py) · [questions and answer code](../../artifacts/qa/14100036_5.json)

Horizontal boxes show 60 months of average weekly hours for ten Canadian industries, with the latest month marked on each, so readers can ask how it ranks across industries and where it falls within each industry's recent range.

<img src="img/14100036_5.png" alt="14100036_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: For Agriculture, is the marker for the most recent month closer to the lower whisker end or the upper whisker end of its box plot? → **lower whisker end**
2. *comparison · binary*: True or false: in the most recent month shown, average weekly hours in Construction were more than 7 hours higher than in Accommodation and food. → **True**
3. *negated · numeric*: How many of the ten industries have a most recent month marker that does not lie above the industry's own median over the last 60 months shown? → **9 industries**
4. *ratio · numeric*: Based on the markers for the most recent month, average weekly hours in Forestry, fishing, mining, oil, gas are how many times those in Accommodation and food? → **1.453 times**
5. *not applicable · categorical*: What was the average number of weekly hours worked in Public administration in the most recent month shown? → **Not Applicable**
6. *rank · categorical*: Looking only at the markers for the most recent month, which industry has the second-highest average weekly hours? → **Forestry, fishing, mining, oil, gas**
7. *range · numeric*: Across the ten industries, how many hours separate the highest and the lowest marker for the most recent month? → **13 hours per week**
8. *conditional · binary*: If average weekly hours in Forestry, fishing, mining, oil, gas fell by 6 from the most recent month's value, would they still be above the median for Professional, scientific, technical over the last 60 months shown? → **No**
9. *extreme of calculation · multiple choice*: For which of these industries is the most recent month's marker furthest, in either direction, from the industry's own median over the last 60 months shown?<br>A) Agriculture<br>B) Construction<br>C) Educational services<br>D) Professional, scientific, technical → **C) Educational services**
10. *ratio · multiple choice*: Focusing on Educational services, the most recent month's value is approximately what percentage of the industry's median over the last 60 months shown?<br>A) 76%<br>B) 82%<br>C) 88%<br>D) 94% → **D) 94%**

</details>

---

### 14100058_7

`seaborn` · [code](../../artifacts/charts/14100058_7.py) · [questions and answer code](../../artifacts/qa/14100058_7.json)

Box plots of the last 60 months of unemployed men and women in five mid-sized provinces, with the latest month marked so readers can ask where it sits in each distribution and how provinces and genders compare.

<img src="img/14100058_7.png" alt="14100058_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *conditional · binary*: If the number of unemployed men (Men+) in Manitoba changed by +6 thousand from its marked latest-month value, would it be above the median line of its own box? → **Yes**
2. *not applicable · categorical*: What was the number of unemployed women aged 15 to 24 in Nova Scotia in the latest month marked? → **Not Applicable**
3. *either or · categorical*: Looking at Men+ in Newfoundland and Labrador, is the latest-month marker closer to the top edge or the bottom edge of its box? → **the bottom edge**
4. *ratio · numeric*: In the latest month marked, the number of unemployed women (Women+) in Nova Scotia was how many times the number of unemployed women in New Brunswick? → **1.054 times**
5. *either or · categorical*: Based on the latest-month markers, which province has the larger gap between its Men+ and Women+ values: New Brunswick or Saskatchewan? → **New Brunswick**
6. *extreme of calculation · multiple choice*: Considering only Women+, in which province is the latest-month marker furthest, whether above or below, from the median line of its own box?<br>A) Newfoundland and Labrador<br>B) Nova Scotia<br>C) New Brunswick<br>D) Manitoba<br>E) Saskatchewan → **E) Saskatchewan**
7. *negated · numeric*: How many of the ten latest-month markers do not lie within their own box, that is, between its lower and upper quartiles? → **4 markers**
8. *rank · multiple choice*: Ranking all ten latest-month markers from highest to lowest, approximately what is the value of the third-highest, in thousands of persons?<br>A) 18<br>B) 20<br>C) 22<br>D) 24 → **A) 18**
9. *comparison · binary*: True or false: in the latest month marked, there were more than 20 thousand unemployed women (Women+) in Saskatchewan. → **False**
10. *range · numeric*: Across the five Men+ boxes, which summarise the 60 months ending at the most recent one, what is the difference between the highest and the lowest median? → **5.1 thousands of persons**

</details>

---

### 14100065_8

`matplotlib` · [code](../../artifacts/charts/14100065_8.py) · [questions and answer code](../../artifacts/qa/14100065_8.json)

Boxes of average weekly wages of employees aged 15 to 24 in each province over the last 36 months; the latest month's diamond shows the current ranking and whether each province sits high or low in its recent seasonal range.

<img src="img/14100065_8.png" alt="14100065_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · multiple choice*: Based on the diamonds for the most recent month, Alberta's average weekly wage is about what percentage of Nova Scotia's?<br>A) 83%<br>B) 91%<br>C) 99%<br>D) 107% → **D) 107%**
2. *comparison · binary*: True or false: in the most recent month shown, Ontario's average weekly wage was higher than 634 dollars. → **True**
3. *extreme of calculation · numeric*: For each province, consider the distance, in either direction, between the most recent month's diamond and the median line of its box. How many dollars is the largest such distance? → **41.06 dollars**
4. *not applicable · categorical*: What was the average weekly wage of employees aged 15 to 24 in Canada as a whole in the most recent month shown? → **Not Applicable**
5. *negated · numeric*: How many provinces did not have a most recent value above the upper quartile (right edge) of their box? → **7 provinces**
6. *rank · multiple choice*: Considering only the four provinces listed below, which one had the second-highest average weekly wage in the most recent month shown?<br>A) Manitoba<br>B) Quebec<br>C) New Brunswick<br>D) British Columbia → **C) New Brunswick**
7. *range · numeric*: Over the last 36 months shown, ending at the most recent month, how many dollars separate the highest provincial median from the lowest provincial median? → **112.5 dollars**
8. *conditional · binary*: If the province with the highest wage in the most recent month shown had earned 97 dollars less that month, would its wage still be above that of the province with the lowest most recent wage? → **Yes**
9. *either or · categorical*: Focusing on Prince Edward Island, is the diamond for the most recent month closer to the left edge or the right edge of its box? → **the right edge**
10. *not applicable · categorical*: What was the average weekly wage of women aged 15 to 24 in Saskatchewan in the most recent month shown? → **Not Applicable**

</details>

---

### 14100223_6

`altair` · [code](../../artifacts/charts/14100223_6.py) · [questions and answer code](../../artifacts/qa/14100223_6.json)

Horizontal boxes of monthly average weekly earnings over the last 36 months for ten Canadian industries with similar pay, with a bold diamond for the latest month so readers can rank industries and judge where the newest value sits in its recent distribution.

<img src="img/14100223_6.png" alt="14100223_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: Looking only at the latest-month markers, the highest industry's average weekly earnings are how many times the lowest industry's? → **1.422 times**
2. *range · multiple choice*: For the 36 months ending at the most recent one, what is the difference between the highest and the lowest median among the industries shown?<br>A) &#36;307<br>B) &#36;387<br>C) &#36;467<br>D) &#36;547 → **D) &#36;547**
3. *negated · numeric*: How many of the industries have a latest-month marker that does not lie to the right of the upper-quartile edge of their own box? → **1 industries**
4. *ratio · binary*: True or false: in the most recent month, average weekly earnings in Construction were more than 93% of those in Public administration. → **True**
5. *conditional · binary*: If Manufacturing's average weekly earnings rose by &#36;630 from the level of its latest-month marker, would they exceed the latest-month value for Information &amp; culture? → **Yes**
6. *not applicable · categorical*: What were average weekly earnings in the Utilities industry in the most recent month? → **Not Applicable**
7. *extreme of calculation · categorical*: Measured in dollars, which industry's latest-month marker is furthest above the median of its own box? → **Management of companies**
8. *either or · categorical*: Over the 36 months ending at the most recent one, which industry has the longer box (the larger interquartile range): Management of companies or Information &amp; culture? → **Information &amp; culture**
9. *rank · multiple choice*: Considering just the four industries listed below, which one has the second-highest average weekly earnings in the most recent month?<br>A) Construction<br>B) Finance &amp; insurance<br>C) Professional &amp; technical<br>D) Public administration → **B) Finance &amp; insurance**
10. *comparison · numeric*: Based on the latest-month markers, by how many dollars do average weekly earnings in Wholesale trade and Finance &amp; insurance differ? → **351 dollars**

</details>

---

### 18100001_6

`altair` · [code](../../artifacts/charts/18100001_6.py) · [questions and answer code](../../artifacts/qa/18100001_6.json)

Spread of pump and heating-fuel prices across Canadian cities in the latest month, one box per fuel, inviting questions on which fuel has the highest median, the widest spread or outlying cities.

<img src="img/18100001_6.png" alt="18100001_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: The median price of Heating fuel is how many times the median price of Regular gasoline in the chart? → **1.313 times**
2. *extreme of calculation · categorical*: Leaving the circles aside, which fuel has the greatest distance from the end of its left whisker to the end of its right whisker? → **Heating fuel**
3. *not applicable · categorical*: What was the average retail price of Regular gasoline in Toronto in the month shown? → **Not Applicable**
4. *either or · categorical*: Looking at the Diesel box, is its median line closer to the left edge or the right edge of the box? → **the right edge**
5. *rank · multiple choice*: Ordering the four fuels by median price, roughly what is the second-highest median, in cents per litre?<br>A) 218<br>B) 228<br>C) 238<br>D) 248 → **D) 248**
6. *rank · multiple choice*: Which fuel has the second-longest box (from lower to upper quartile) in the chart?<br>A) Regular gasoline<br>B) Premium gasoline<br>C) Diesel<br>D) Heating fuel → **C) Diesel**
7. *comparison · binary*: True or false: the upper quartile of the Heating fuel box lies above 260 cents per litre. → **True**
8. *range · numeric*: Counting any circles as well as the whiskers, how far apart are the cheapest and the most expensive city for Premium gasoline? → **33.8 cents per litre**
9. *negated · numeric*: How many of the four fuels have no outlying cities marked by circles in the chart? → **4 fuels**
10. *conditional · binary*: If the median price of Regular gasoline rose by 33 cents per litre while the other fuels stayed the same, would it be above the median price of Premium gasoline shown in the chart? → **Yes**

</details>

---

### 18100004_6

`plotly` · [code](../../artifacts/charts/18100004_6.py) · [questions and answer code](../../artifacts/qa/18100004_6.json)

Horizontal boxes show how the ten provinces' price indexes are spread within ten detailed consumer groups in the latest month, so readers can compare medians, spreads and outlying provinces.

<img src="img/18100004_6.png" alt="18100004_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *comparison · binary*: True or false: the median index for Private transportation across the provinces is higher than 175. → **True**
2. *range · numeric*: Looking only at the median lines of the ten boxes, what is the difference in index points between the highest median and the lowest median in the chart? → **74.95 index points**
3. *rank · categorical*: Ignoring the outlier dots, which product group's right-hand whisker ends at the third-highest index value? → **Food from restaurants**
4. *conditional · multiple choice*: Excluding the product group with the highest median, approximately what is the highest median index among the remaining groups?<br>A) 210<br>B) 224<br>C) 238<br>D) 252 → **A) 210**
5. *either or · categorical*: Which has the longer box (the larger interquartile range) in the chart: Rented accommodation or Owned accommodation? → **Owned accommodation**
6. *ratio · numeric*: Based on the median lines, the Food from restaurants index is how many times the Health care index? → **1.401 times**
7. *negated · numeric*: How many of the ten product groups do not have any outlying province marked with a dot? → **7 product groups**
8. *not applicable · categorical*: What is the median index across the ten provinces for Public transportation in the chart? → **Not Applicable**
9. *extreme of calculation · multiple choice*: Of the four product groups listed here, which has the shortest box, meaning the smallest gap between its lower and upper quartiles?<br>A) Food from stores<br>B) Personal care<br>C) Health care<br>D) Alcoholic beverages → **B) Personal care**
10. *extreme of calculation · binary*: Does the longest box in the chart cover more than 88 index points from its lower quartile to its upper quartile? → **No**

</details>

---

### 18100205_5

`plotly` · [code](../../artifacts/charts/18100205_5.py) · [questions and answer code](../../artifacts/qa/18100205_5.json)

Box plots of the total, house-only and land-only new housing price indexes across 27 urban areas in the latest month, so questions can compare medians, spreads, whisker ends and outliers between components.

<img src="img/18100205_5.png" alt="18100205_5" width="640">

<details>
<summary><b>Questions (9)</b></summary>

1. *range · numeric*: For the "Land only" box plot, how many index points separate its upper whisker end from its lower whisker end? → **36.7 index points**
2. *ratio · numeric*: Focusing on the "House only" box plot, the index at its upper whisker end is how many times the index at its lower whisker end? → **1.684 times**
3. *extreme of calculation · categorical*: Measuring each upper whisker from the upper quartile to the whisker's end, which of the three indexes in the chart has the longest upper whisker? → **House only**
4. *range · multiple choice*: Approximately how many index points is the interquartile range (the box length) of the "Total (house and land)" index?<br>A) 5<br>B) 10<br>C) 15<br>D) 20 → **D) 20**
5. *negated · binary*: True or false: the upper quartile of the "House only" box is not above 144 in the chart. → **True**
6. *conditional · numeric*: Considering only the index with the longest box (widest interquartile range) in the chart, what is its median value? → **121.7 index points**
7. *not applicable · categorical*: What is the median index for condominium apartments across the urban areas in the chart? → **Not Applicable**
8. *rank · multiple choice*: Ranked by the distance from the lower whisker end to the upper whisker end, leaving outliers aside, which index comes second-widest in the chart?<br>A) Total (house and land)<br>B) House only<br>C) Land only → **A) Total (house and land)**
9. *comparison · binary*: Does the highest value plotted for "Land only", counting any outliers, exceed the upper whisker end of "Total (house and land)"? → **No**

</details>

---

### 33100163_5

`plotly` · [code](../../artifacts/charts/33100163_5.py) · [questions and answer code](../../artifacts/qa/33100163_5.json)

Boxes of the last 60 monthly exchange rates for six low-priced currencies, with the latest month marked on each, so readers can judge where each rate now sits in its five-year distribution and how close pairs such as the two Nordic currencies rank.

<img src="img/33100163_5.png" alt="33100163_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *conditional · binary*: If the Chinese renminbi's rate fell by 19% from its marked most recent value while the Hong Kong dollar's stayed at its own marked value, would the renminbi be below the Hong Kong dollar? → **Yes**
2. *rank · multiple choice*: Based on the last 60 months shown, ending at the most recent month, where does the Norwegian krone's box rank among the six boxes when ordered from longest to shortest interquartile range?<br>A) First or second<br>B) Third or fourth<br>C) Fifth or sixth → **A) First or second**
3. *ratio · numeric*: In the most recent month marked, the Swedish krona's exchange rate is how many times the Mexican peso's? → **1.883 times**
4. *range · multiple choice*: Looking only at the most recent month's markers, about how far apart are the highest and the lowest of the six exchange rates?<br>A) &#36;0.10<br>B) &#36;0.12<br>C) &#36;0.14<br>D) &#36;0.16 → **C) &#36;0.14**
5. *either or · categorical*: Is the Hong Kong dollar's most recent marked value closer to the left edge of its box or the right edge of its box? → **the right edge of its box**
6. *not applicable · categorical*: What was the Japanese yen's exchange rate in Canadian dollars in the most recent month marked? → **Not Applicable**
7. *extreme of calculation · numeric*: For each currency, take the distance between its two whisker ends over the last 60 months shown, ending at the most recent month. How large is the greatest of these distances? → **0.0297 Canadian dollars per unit of foreign currency**
8. *comparison · binary*: True or false: in the most recent month marked, the Norwegian krone's exchange rate was more than &#36;0.05 above the South African rand's. → **True**
9. *not applicable · categorical*: What was the lowest daily exchange rate of the Swedish krona within the most recent month marked? → **Not Applicable**
10. *negated · numeric*: How many of the six currencies have a most recent marked value that does not lie above the upper quartile (right edge) of their own box? → **2 currencies**

</details>
