# Chart gallery: Ridgeline

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · **Ridgeline (8)**

Every ridgeline chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 10100132_9

`plotly` · [code](../../artifacts/charts/10100132_9.py) · [questions and answer code](../../artifacts/qa/10100132_9.json)

Ridgelines of the last 120 months of five Fisher commodity price indexes, sorted by median, with the latest month and median marked so readers can see whether each group is high or low against its own recent history and how the groups rank now.

<img src="img/10100132_9.png" alt="10100132_9" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · binary*: True or false: apart from the group with the highest most recent value, no group shown has a most recent value above 753. → **True**
2. *comparison · numeric*: How many index points separate the most recent value of Metals and minerals from its own median over the last 120 months shown? → **324.1 index points**
3. *conditional · binary*: If the group with the highest most recent value fell by 310 index points while the others stayed at their most recent values, would it still have the highest value of the five groups? → **Yes**
4. *negated · numeric*: Based on the latest-month markers, how many of the five groups do not have a value above the average of the five most recent values? → **3 groups**
5. *extreme of calculation · categorical*: Which group's most recent value lies farthest, in index points and in either direction, from its own median over the last 120 months shown? → **Metals and minerals**
6. *range · numeric*: Across the five groups, what is the spread between the highest and the lowest most recent values? → **719.7 index points**
7. *either or · categorical*: Focusing on Agriculture, is its most recent value closer to its own median over the last 120 months shown or to the most recent All commodities value? Answer "its own median" or "the most recent All commodities value". → **its own median**
8. *not applicable · categorical*: What was the price index for Fish in the most recent month shown? → **Not Applicable**
9. *ratio · multiple choice*: Forestry's most recent value is what percentage of its own median over the last 120 months shown?<br>A) Less than 95%<br>B) 95% to less than 105%<br>C) 105% to less than 120%<br>D) 120% or more → **B) 95% to less than 105%**
10. *rank · multiple choice*: Which group has the second-lowest value in the most recent month shown?<br>A) All commodities<br>B) Total excl. energy<br>C) Metals and minerals<br>D) Agriculture<br>E) Forestry → **E) Forestry**

</details>

---

### 14100021_8

`altair` · [code](../../artifacts/charts/14100021_8.py) · [questions and answer code](../../artifacts/qa/14100021_8.json)

Ridgelines of each province's student employment rate over the last 96 school months, with the latest month and the median marked on every row, so readers can rank provinces now and judge whether each is high or low against its own history.

<img src="img/14100021_8.png" alt="14100021_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · binary*: True or false: in the most recent month shown, neither Manitoba nor Saskatchewan had an employment rate below its own median over the last 96 school months shown. → **False**
2. *extreme of calculation · categorical*: Looking at both markers on every row, which province's most recent employment rate lies furthest, in either direction, from its own median over the last 96 school months shown? → **Ontario**
3. *rank · multiple choice*: When the provinces are ordered by their employment rates in the most recent month shown, approximately what is the third-highest rate?<br>A) 40%<br>B) 42%<br>C) 46%<br>D) 48% → **A) 40%**
4. *range · numeric*: How many percentage points separate the highest and lowest provincial employment rates in the most recent month shown? → **18.3 percentage points**
5. *ratio · numeric*: Expressed as a percentage of Quebec's employment rate in the most recent month shown, how large is Ontario's rate in that same month? → **63.69 percent**
6. *conditional · binary*: If the province with the lowest employment rate in the most recent month shown had a rate 7 percentage points higher, would it exceed the current simple average of all ten provinces' most recent rates? → **Yes**
7. *either or · categorical*: In the most recent month shown, is New Brunswick's employment rate closer to that of Manitoba or British Columbia? → **British Columbia**
8. *not applicable · categorical*: What was the employment rate of non-students aged 15 to 24 in Alberta in the most recent month shown? → **Not Applicable**
9. *comparison · multiple choice*: How does Alberta's employment rate in the most recent month shown compare with the simple average of the Ontario and British Columbia rates in that month?<br>A) More than 2 percentage points higher<br>B) Within 2 percentage points<br>C) More than 2 percentage points lower → **B) Within 2 percentage points**
10. *rank · numeric*: Judging by the markers for the most recent month shown, how many provinces rank above Nova Scotia in employment rate? → **1 provinces**

</details>

---

### 16100011_5

`altair` · [code](../../artifacts/charts/16100011_5.py) · [questions and answer code](../../artifacts/qa/16100011_5.json)

Ridgeline of monthly manufacturing sales in eight mid-to-large CMAs over the last 96 months, with the latest month and the median marked, so questions can ask how cities rank now and where the latest month sits in each distribution.

<img src="img/16100011_5.png" alt="16100011_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *range · numeric*: Looking only at the markers for the most recent month, how far apart are the highest and lowest sales values among the metropolitan areas shown, in millions of dollars? → **4,556 millions of dollars**
2. *extreme of calculation · categorical*: Which metropolitan area has the widest gap, in millions of dollars and in either direction, between its most recent month's marker and its median marker? → **Edmonton**
3. *either or · categorical*: Is the gap between Vancouver's and Edmonton's sales in the most recent month larger or smaller than the gap between the two areas' medians over the window ending in that month? → **larger**
4. *ratio · numeric*: In the most recent month shown, Vancouver's manufacturing sales were how many times Calgary's? → **2.133 times**
5. *conditional · binary*: If the metropolitan area with the lowest sales in the most recent month had sold 1,630 million dollars more that month, would it have exceeded the area with the fourth-highest sales in that month? → **Yes**
6. *not applicable · categorical*: What were the manufacturing sales of Ottawa-Gatineau in the most recent month shown? → **Not Applicable**
7. *comparison · binary*: True or false: Hamilton's manufacturing sales in the most recent month shown were above 1,950 million dollars. → **True**
8. *rank · multiple choice*: Ranking the metropolitan areas by their sales in the most recent month, about how much did the third-highest area sell, in millions of dollars?<br>A) 2,310<br>B) 2,600<br>C) 2,890<br>D) 3,180 → **C) 2,890**
9. *negated · numeric*: How many of the metropolitan areas shown did not have sales above the average of all the areas' most recent values in the most recent month? → **5 metropolitan areas**
10. *ratio · multiple choice*: Focusing on Winnipeg, its sales in the most recent month were what multiple of its own median over the window ending in that month?<br>A) Less than 1 time<br>B) At least 1 but less than 1.15 times<br>C) At least 1.15 but less than 1.3 times<br>D) 1.3 times or more → **D) 1.3 times or more**

</details>

---

### 18100001_8

`matplotlib` · [code](../../artifacts/charts/18100001_8.py) · [questions and answer code](../../artifacts/qa/18100001_8.json)

Ridgeline of the last 120 months of diesel pump prices in eight cities from St. John's to Whitehorse, marking each city's latest price and its median so readers can judge how unusual the latest month is and how the cities rank.

<img src="img/18100001_8.png" alt="18100001_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: Whitehorse's diesel price in the most recent month shown is how many times its own median over the last 120 months shown? → **1.761 times**
2. *either or · categorical*: Comparing each city's price in the most recent month shown with its own median over the last 120 months shown, which city's latest price lies further from its median in cents per litre: Halifax or Calgary? → **Halifax**
3. *ratio · multiple choice*: In the most recent month shown, the diesel price in St. John's was about what percentage of the price in Winnipeg?<br>A) 110%<br>B) 118%<br>C) 126%<br>D) 134% → **A) 110%**
4. *extreme of calculation · categorical*: Take each city's price in the most recent month shown minus its median over the last 120 months shown. Which city has the highest result? → **Montréal**
5. *negated · numeric*: How many of the eight cities did not have a diesel price above the eight-city average of the prices marked for the most recent month shown? → **3 cities**
6. *not applicable · categorical*: What was the diesel price in Edmonton in the most recent month shown? → **Not Applicable**
7. *conditional · binary*: If the city with the lowest diesel price in the most recent month shown saw its price rise by 41 cents per litre while all others stayed the same, would it be above the city that currently has the second-highest price? → **No**
8. *comparison · binary*: True or false: Toronto's diesel price in the most recent month shown was higher than 235 cents per litre. → **True**
9. *rank · multiple choice*: Counting from the highest, where does Montréal rank among the eight cities by diesel price in the most recent month shown?<br>A) First or second<br>B) Third or fourth<br>C) Fifth or sixth<br>D) Seventh or eighth → **A) First or second**
10. *range · numeric*: Across the eight cities, what is the range of diesel prices (highest minus lowest) in the most recent month shown? → **61.6 cents per litre**

</details>

---

### 18100266_6

`seaborn` · [code](../../artifacts/charts/18100266_6.py) · [questions and answer code](../../artifacts/qa/18100266_6.json)

Ridgeline of seven cyclical basic-material price indexes over the last 120 months, with the latest month and the median marked on each row, so readers can judge where today's level sits in each product's ten-year distribution and how the products rank.

<img src="img/18100266_6.png" alt="18100266_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: Looking only at the latest-month markers, is the gap between the two highest values larger or smaller than the gap between the two lowest values? → **larger**
2. *range · numeric*: How many index points separate the highest and the lowest most recent values among the seven products shown? → **89.6 index points**
3. *extreme of calculation · categorical*: Which product's most recent value lies closest, in index points, to its own median over the last 120 months shown? → **Iron and steel basic products**
4. *negated · numeric*: How many of the seven products do not have a most recent value above the average of all seven most recent values? → **5 products**
5. *not applicable · categorical*: What was the most recent month's price index for basic and semi-finished products of gold, silver and platinum group metals? → **Not Applicable**
6. *rank · multiple choice*: Of the five products listed below, which one ranks third from the highest by most recent value?<br>A) Animal feed<br>B) Asphalt products<br>C) Basic chemicals<br>D) Iron and steel basic products<br>E) Artificial and synthetic fibres → **A) Animal feed**
7. *comparison · binary*: True or false: the most recent values for Aluminum basic products and Artificial and synthetic fibres are more than 53 index points apart. → **True**
8. *conditional · binary*: If the Animal feed index fell by 24% from its most recent value, would it be below its own median over the last 120 months shown? → **Yes**
9. *conditional · multiple choice*: Considering only the three products with the highest medians over the last 120 months shown, the average of their most recent values is how many times the average of their medians?<br>A) Less than 1.1 times<br>B) 1.1 to 1.3 times<br>C) More than 1.3 times → **C) More than 1.3 times**
10. *ratio · numeric*: Based on the latest-month markers, the value for Other non-ferrous base metals is how many times the value for Asphalt products? → **1.488 times**

</details>

---

### 20100056_9

`seaborn` · [code](../../artifacts/charts/20100056_9.py) · [questions and answer code](../../artifacts/qa/20100056_9.json)

Ridgeline of monthly unadjusted Canadian sales over the last 60 months for six store types of similar size, with the latest month marked on each row so readers can rank the types and see where the latest month falls against each type's median and spread.

<img src="img/20100056_9.png" alt="20100056_9" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: In the most recent month shown, was the sales value of "Furniture, home, electronics" closer to that of "Sports, hobby, books &amp; miscellaneous" or to that of "Beer, wine &amp; liquor"? → **Sports, hobby, books &amp; miscellaneous**
2. *negated · binary*: True or false: in the most recent month shown, neither "Furniture, home, electronics" nor "Beer, wine &amp; liquor" had sales above 3.8 billion dollars. → **True**
3. *rank · multiple choice*: Counting from the highest, what is the third-ranked store type's sales value in the most recent month shown?<br>A) 4.2 billion dollars<br>B) 4.5 billion dollars<br>C) 4.8 billion dollars<br>D) 5.1 billion dollars → **A) 4.2 billion dollars**
4. *not applicable · categorical*: What was the sales value for general merchandise retailers in the most recent month shown? → **Not Applicable**
5. *comparison · numeric*: How many billions of dollars separate the most recent month's sales of "Gasoline stations &amp; fuel vendors" from those of "Clothing, shoes, jewellery, luggage"? → **4.252 billions of dollars**
6. *ratio · numeric*: Adding up the most recent month's sales of all six store types shown, what percentage of that sum comes from "Building material &amp; garden"? → **16.28 percent**
7. *negated · numeric*: For how many of the store types shown did the most recent month's sales not exceed that type's own median over the last 60 months shown? → **2 store types**
8. *extreme of calculation · multiple choice*: Of the four store types listed, which one's most recent sales differ most, in percentage terms and in either direction, from its own median over the last 60 months shown?<br>A) Building material &amp; garden<br>B) Clothing, shoes, jewellery, luggage<br>C) Furniture, home, electronics<br>D) Sports, hobby, books &amp; miscellaneous → **B) Clothing, shoes, jewellery, luggage**
9. *range · numeric*: Looking only at the markers for the most recent month, what is the spread, in billions of dollars, between the highest and lowest sales values across the store types shown? → **6.213 billions of dollars**
10. *conditional · binary*: If the store type with the lowest sales in the most recent month shown had sold 2.5 billion dollars more that month, would it have exceeded the store type with the second-highest sales? → **Yes**

</details>

---

### 23100312_9

`matplotlib` · [code](../../artifacts/charts/23100312_9.py) · [questions and answer code](../../artifacts/qa/23100312_9.json)

Ridgelines of monthly domestic passengers over the last 36 months at five mid-sized and smaller hubs, with the latest month marked against each airport's median, so questions can ask how airports rank and whether the latest month is high or low for each.

<img src="img/23100312_9.png" alt="23100312_9" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: In thousands of passengers, is the gap between the latest-month marker and the 36-month median larger for Edmonton or Ottawa? → **Edmonton**
2. *extreme of calculation · multiple choice*: Which airport's most recent monthly value is the highest when expressed as a percentage of its own 36-month median?<br>A) Montréal (Trudeau)<br>B) Edmonton<br>C) Ottawa<br>D) Halifax<br>E) Winnipeg → **D) Halifax**
3. *ratio · numeric*: Based on the latest-month markers, what percentage of the five airports' combined domestic passengers was screened at Halifax? → **16.67 percent**
4. *comparison · binary*: True or false: Edmonton screened more than 215 thousand domestic passengers in the most recent month shown. → **True**
5. *rank · numeric*: Taking all ten markers together (the five latest-month values and the five 36-month medians), what rank does Ottawa's latest-month value hold, counting from the highest? → **7 rank**
6. *range · numeric*: How far apart, in thousands of passengers, are the highest and lowest of the five airports' values for the most recent month shown? → **92.85 thousands of passengers**
7. *conditional · binary*: If Halifax had screened 45 thousand more domestic passengers in the most recent month shown, would its value have exceeded Edmonton's 36-month median? → **No**
8. *negated · numeric*: How many of the five airports did not have a most recent monthly value above their own 36-month median? → **0 airports**
9. *not applicable · categorical*: What was the number of domestic passengers screened at Calgary in the most recent month shown? → **Not Applicable**
10. *rank · multiple choice*: Focusing on the latest-month markers, what is the third-highest value among the five airports, in thousands of passengers?<br>A) 65<br>B) 100<br>C) 135<br>D) 170 → **D) 170**

</details>

---

### 24100050_5

`altair` · [code](../../artifacts/charts/24100050_5.py) · [questions and answer code](../../artifacts/qa/24100050_5.json)

Ridgeline of monthly visitors to Canada from six overseas regions over the last 36 months, with each region's latest month marked against its own distribution and median, so the latest values can be ranked and judged as high or low.

<img src="img/24100050_5.png" alt="24100050_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · numeric*: Looking at how far each region's latest-month marker lies from its own median marker for the 36 months ending at the latest month, in either direction, how many visitors is the largest such gap? → **7.898e+04 visitors**
2. *not applicable · categorical*: What was the number of visitors to Canada from Southern Europe in the latest month marked? → **Not Applicable**
3. *comparison · multiple choice*: Subtracting Southern Asia's latest-month number of visitors from Northeast Asia's, which difference (in visitors) is closest to what the chart shows?<br>A) +62,000<br>B) +72,000<br>C) +82,000<br>D) +92,000 → **C) +82,000**
4. *range · numeric*: How wide, in visitors, is the spread between the highest and the lowest latest-month values among the six regions? → **1.445e+05 visitors**
5. *ratio · numeric*: Western Europe's latest-month number of visitors is how many times its median over the last 36 months shown? → **1.772 times**
6. *either or · categorical*: Is Northern Europe's latest-month value closer to the latest-month value of Western Europe or of Northeast Asia? → **Northeast Asia**
7. *either or · categorical*: Taken together, is the average of the six regions' latest-month values above or below the average of their six medians over the last 36 months shown? → **above**
8. *rank · multiple choice*: Counting from the highest latest-month value, where does North America (excl. U.S.) stand among the six regions?<br>A) First or second<br>B) Third<br>C) Fourth<br>D) Fifth or sixth → **D) Fifth or sixth**
9. *negated · binary*: True or false: neither Southern Asia nor Australasia had a latest-month value above its own median over the last 36 months shown. → **False**
10. *conditional · binary*: If the number of visitors from Northeast Asia rose by 10% from its latest-month value, would it be above 164,000? → **No**

</details>
