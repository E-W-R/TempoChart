# Chart gallery: Dumbbell

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · **Dumbbell (9)** · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every dumbbell chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 10100127_8

`seaborn` · [code](../../artifacts/charts/10100127_8.py) · [questions and answer code](../../artifacts/qa/10100127_8.json)

Dumbbells compare four of Canada's reserve assets in the latest month with the same month ten years earlier, inviting questions on current rank, level and how far each holding has moved.

<img src="img/10100127_8.png" alt="10100127_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · categorical*: Which reserve asset shows the smallest percentage change, in either direction, between the earlier month shown and the most recent month? → **US dollars**
2. *ratio · numeric*: In the most recent month shown, the value for "Other foreign currencies" was how many times the value for "Special drawing rights"? → **1.39 times**
3. *trend · multiple choice*: Focusing on the "US dollars" row, by about what percentage did holdings change from the earlier month shown to the most recent month?<br>A) +16%<br>B) +36%<br>C) +56%<br>D) +76% → **A) +16%**
4. *range · numeric*: How wide is the spread of the most recent values across the four reserve assets, expressed as the highest value divided by the lowest? → **15.29 times**
5. *either or · categorical*: Between the earlier month shown and the most recent month, which changed by the larger percentage, regardless of direction: Other foreign currencies or Reserve position in the IMF? → **Reserve position in the IMF**
6. *rank · multiple choice*: When the four assets are ranked by their most recent values, approximately how large is the second-highest holding, in billions of US dollars?<br>A) 17<br>B) 22<br>C) 27<br>D) 32 → **D) 32**
7. *negated · binary*: True or false: the most recent value for "Reserve position in the IMF" was not above 212% of its value in the earlier month shown. → **True**
8. *conditional · binary*: If the "US dollars" holding fell by 61% from its most recent value while the other assets stayed the same, would it still be above the most recent value for "Other foreign currencies"? → **No**
9. *not applicable · categorical*: What was the value of Canada's gold holdings in the most recent month shown? → **Not Applicable**
10. *comparison · numeric*: Compared with the "US dollars" holding in the most recent month shown, how large were "Special drawing rights" and "Reserve position in the IMF" combined, as a percentage of that holding? → **44.44 percent**

</details>

---

### 14100036_6

`plotly` · [code](../../artifacts/charts/14100036_6.py) · [questions and answer code](../../artifacts/qa/14100036_6.json)

Compares men's and women's average actual weekly hours (people at work in the reference week) across 12 Canadian industries at the latest month, where the industry ranking and the size of the gender gap shift with season and holidays.

<img src="img/14100036_6.png" alt="14100036_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: Which has the wider gap between its Men+ and Women+ dots in the chart: Manufacturing or Transportation &amp; warehousing? → **Transportation &amp; warehousing**
2. *either or · categorical*: Looking only at the Women+ dots, were average weekly hours higher in Education or in Professional &amp; technical? → **Professional &amp; technical**
3. *extreme of calculation · numeric*: Across the industries in the chart, how large is the widest gap between the Men+ and Women+ dots? → **10.6 hours per week**
4. *comparison · binary*: True or false: in Construction, the Men+ average exceeds the Women+ average by more than 5 h per week. → **True**
5. *range · numeric*: What is the difference in average weekly hours between the industries with the highest and the lowest Women+ values in the chart? → **10.1 hours per week**
6. *conditional · binary*: If the Women+ average in Wholesale &amp; retail trade rose by 3 h per week and nothing else changed, would it exceed the Women+ average in Health &amp; social assistance? → **Yes**
7. *ratio · numeric*: Focusing on the Men+ dots, the lowest average weekly hours of any industry are what percentage of the highest? → **65.7 percent**
8. *not applicable · categorical*: What is the average number of weekly hours for Women+ in Utilities in the chart? → **Not Applicable**
9. *negated · multiple choice*: In how many of the industries shown did the Women+ average not reach 32 hours per week?<br>A) Fewer than 3<br>B) 3 to 5<br>C) 6 to 8<br>D) 9 or more → **B) 3 to 5**
10. *rank · multiple choice*: Counting from the lowest, approximately what is the third-lowest Women+ value among the industries in the chart?<br>A) 23 hours per week<br>B) 25 hours per week<br>C) 27 hours per week<br>D) 29 hours per week → **D) 29 hours per week**

</details>

---

### 14100471_8

`plotly` · [code](../../artifacts/charts/14100471_8.py) · [questions and answer code](../../artifacts/qa/14100471_8.json)

A dumbbell of landed immigrants' unemployment rate in Canada, five provinces and three metro areas, comparing the latest month with the same month a year earlier, so readers can ask who ranks highest now and where the rate rose or fell most.

<img src="img/14100471_8.png" alt="14100471_8" width="640">

<details>
<summary><b>Questions (9)</b></summary>

1. *negated · numeric*: Other than Canada itself, how many of the places shown did not have an unemployment rate above Canada's in the most recent month shown? → **5 places**
2. *range · numeric*: Looking only at the dots for the most recent month shown, how many percentage points separate the highest unemployment rate from the lowest across all the places? → **4.1 percentage points**
3. *comparison · binary*: True or false: the unemployment rate in Toronto (metro) was above 7% in the most recent month shown. → **False**
4. *not applicable · categorical*: What was the unemployment rate of landed immigrants in Saskatchewan in the most recent month shown? → **Not Applicable**
5. *ratio · multiple choice*: Relative to its level a year earlier, by about what percentage had Alberta's unemployment rate changed in the most recent month shown?<br>A) -20%<br>B) -12%<br>C) -4%<br>D) +4% → **C) -4%**
6. *either or · categorical*: Considering only the most recent month shown, is Canada's unemployment rate closer to the highest rate or the lowest rate among the places in the chart? → **the highest rate**
7. *conditional · binary*: If the lowest unemployment rate among the places in the most recent month shown were 35% higher than it is (a relative increase, not percentage points), would it be above Canada's rate for that same month? → **No**
8. *extreme of calculation · numeric*: For the place whose two dots are furthest apart, how wide is the gap between the most recent unemployment rate and the rate a year earlier? → **2.5 percentage points**
9. *trend · multiple choice*: Counting Canada along with the provinces and metro areas, in how many of the places shown did the unemployment rate rise from a year earlier to the most recent month shown?<br>A) Fewer than three<br>B) Three or four<br>C) Five or six<br>D) More than six → **B) Three or four**

</details>

---

### 16100011_9

`altair` · [code](../../artifacts/charts/16100011_9.py) · [questions and answer code](../../artifacts/qa/16100011_9.json)

A dumbbell of latest-month manufacturing sales in seven industries for Toronto and Montréal, so questions can ask which city leads in each industry, where the gap is widest and how the industries rank.

<img src="img/16100011_9.png" alt="16100011_9" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · categorical*: Dividing Toronto's sales by Montréal's within each industry in the chart, which industry gives the highest ratio? → **Fabricated metals**
2. *either or · categorical*: Is the gap between the Toronto and Montréal markers wider for Chemicals or for Fabricated metals? → **Fabricated metals**
3. *comparison · binary*: True or false: in the chart, Toronto's Food sales exceed Montréal's Food sales by more than 1,500 million dollars. → **False**
4. *range · numeric*: Looking at the size of the gap between Toronto and Montréal in each industry, how many million dollars larger is the widest gap than the narrowest one? → **1,068 millions of dollars**
5. *negated · binary*: Is it true that neither Primary metals nor Transportation equipment has higher sales in Toronto than in Montréal in the chart? → **No**
6. *range · multiple choice*: Focusing on Montréal only, approximately what is the difference between its highest and lowest sales across the industries in the chart?<br>A) 2,000 million dollars<br>B) 2,200 million dollars<br>C) 2,400 million dollars<br>D) 2,600 million dollars → **B) 2,200 million dollars**
7. *ratio · numeric*: What percentage of Toronto's combined sales across the seven industries in the chart comes from Food? → **25.49 percent**
8. *not applicable · categorical*: What were Toronto's sales of plastics and rubber products in the month shown in the chart? → **Not Applicable**
9. *conditional · numeric*: Leaving out the industry with Toronto's highest sales, what is the average of Toronto's sales, in millions of dollars, across the remaining six industries in the chart? → **1,089 millions of dollars**
10. *rank · multiple choice*: Counting from the highest, where does Fabricated metals rank by Montréal's sales among the seven industries in the chart?<br>A) First or second<br>B) Third<br>C) Fourth<br>D) Fifth<br>E) Sixth or seventh → **D) Fifth**

</details>

---

### 18100004_7

`matplotlib` · [code](../../artifacts/charts/18100004_7.py) · [questions and answer code](../../artifacts/qa/18100004_7.json)

Dumbbells compare the goods and services price indexes in Canada and each province in the latest month, so readers can rank provinces and judge where the goods–services gap is widest.

<img src="img/18100004_7.png" alt="18100004_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *not applicable · categorical*: What was the durable goods price index for Ontario in the month shown in the chart? → **Not Applicable**
2. *ratio · numeric*: Take the gap between the goods and services indexes in each place. Alberta's gap is how many times Quebec's gap? → **1.611 times**
3. *comparison · binary*: True or false: in Manitoba, the gap between the goods index and the services index is larger than 40 points. → **True**
4. *negated · numeric*: How many of the ten provinces have a goods index that is not above Canada's goods index? → **4 provinces**
5. *range · numeric*: Based on the gap between goods and services in each of the ten provinces, what is the difference in index points between the widest and the narrowest gap? → **47 index points**
6. *conditional · binary*: If the services index of the province with the lowest services index rose by 23 points while all other values stayed the same, would it be above Canada's services index? → **Yes**
7. *either or · categorical*: Is Canada's services index closer to the highest provincial services index or the lowest provincial services index? → **the lowest provincial services index**
8. *rank · multiple choice*: Leaving Canada aside, what is the approximate value of the third-highest goods index among the ten provinces?<br>A) 168<br>B) 172<br>C) 176<br>D) 180 → **A) 168**
9. *extreme of calculation · multiple choice*: Which of these provinces has the widest gap between its goods and services indexes in the chart?<br>A) Newfoundland &amp; Labrador<br>B) Prince Edward Island<br>C) Nova Scotia<br>D) New Brunswick → **C) Nova Scotia**
10. *either or · categorical*: Comparing Ontario with British Columbia, do the two provinces differ more in their goods index or their services index? → **their services index**

</details>

---

### 18100205_7

`seaborn` · [code](../../artifacts/charts/18100205_7.py) · [questions and answer code](../../artifacts/qa/18100205_7.json)

A dumbbell of the house-only new housing price index in the ten provinces, five years earlier versus the latest month, so questions can ask which provinces rank highest now and where the index rose or fell most.

<img src="img/18100205_7.png" alt="18100205_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · multiple choice*: By about what percentage did Quebec's house-only index change from the earlier month shown to the most recent month shown?<br>A) +8%<br>B) +13%<br>C) +18%<br>D) +23% → **B) +13%**
2. *range · numeric*: Looking only at the dots for the most recent month shown, how many index points separate the highest province from the lowest? → **55 index points**
3. *not applicable · categorical*: What was the land-only price index for Ontario in the most recent month shown? → **Not Applicable**
4. *trend · binary*: True or false: Manitoba's house-only index rose by more than 18 points between the earlier month shown and the most recent month. → **True**
5. *conditional · categorical*: Considering only the five provinces with the highest index in the most recent month shown (the top five rows), which one has the smallest gap between its earlier and most recent values? → **Prince Edward Island**
6. *negated · numeric*: How many of the provinces shown did not have a house-only index above 112 in the most recent month shown? → **1 provinces**
7. *either or · categorical*: In the most recent month shown, is the difference between the two highest provinces' index values larger or smaller than the difference between the two lowest provinces' values? → **smaller**
8. *rank · multiple choice*: When these four provinces are ordered by how many points their index rose from the earlier month to the most recent month shown (most recent minus earlier, largest rise first), which one comes second?<br>A) Prince Edward Island<br>B) Nova Scotia<br>C) Alberta<br>D) Ontario → **B) Nova Scotia**
9. *comparison · binary*: Does the province with the highest index in the most recent month shown also have the highest index in the earlier month shown? → **No**
10. *extreme of calculation · numeric*: Take the simple average of all the provinces' index values in the most recent month shown. By how many points does the province furthest from that average, in either direction, differ from it in that month? → **34.23 index points**

</details>

---

### 18100245_7

`seaborn` · [code](../../artifacts/charts/18100245_7.py) · [questions and answer code](../../artifacts/qa/18100245_7.json)

Dumbbells compare tomato and pepper prices per kilogram in Canada and each province in the latest month, inviting questions on rankings, gaps and which vegetable is dearer where.

<img src="img/18100245_7.png" alt="18100245_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *not applicable · categorical*: What was the average retail price of onions per kilogram in Ontario in the chart? → **Not Applicable**
2. *comparison · binary*: True or false: the price of peppers in Quebec was higher than &#36;5.80 per kilogram. → **True**
3. *negated · numeric*: How many of the ten provinces did not have a tomato price above the Canada tomato price? → **5 provinces**
4. *rank · multiple choice*: Looking only at the four provinces listed below, which one has the second-highest tomato price?<br>A) New Brunswick<br>B) Manitoba<br>C) Saskatchewan<br>D) British Columbia → **D) British Columbia**
5. *conditional · binary*: If the tomato price in Alberta rose by &#36;2.33 per kilogram while all other prices stayed the same, would it be higher than the pepper price in Manitoba? → **No**
6. *ratio · numeric*: Focusing on Nova Scotia, the price of peppers is how many times the price of tomatoes? → **1.289 times**
7. *extreme of calculation · categorical*: Among the ten provinces, which one has the widest gap between its tomato price and its pepper price? → **Manitoba**
8. *either or · categorical*: Comparing pepper prices only, is the Canada price closer to the highest provincial price or the lowest provincial price? → **the lowest provincial price**
9. *range · numeric*: What is the difference between the highest and the lowest tomato price across the ten provinces? → **1.66 dollars per kilogram**
10. *range · multiple choice*: Considering every marker in the chart, tomatoes and peppers together, how many dollars per kilogram separate the most expensive one from the cheapest?<br>A) &#36;3.07<br>B) &#36;3.41<br>C) &#36;3.75<br>D) &#36;4.09 → **B) &#36;3.41**

</details>

---

### 18100266_7

`altair` · [code](../../artifacts/charts/18100266_7.py) · [questions and answer code](../../artifacts/qa/18100266_7.json)

Dumbbell of producer price indexes for ten machinery, vehicle and equipment products, comparing the latest month with the same month two years earlier, so readers can judge current levels, ranks and which products rose or fell most.

<img src="img/18100266_7.png" alt="18100266_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *trend · multiple choice*: By about how many index points did the price index for "Farm and garden machinery" change from the earlier month shown to the most recent month?<br>A) +23<br>B) +27<br>C) +31<br>D) +35 → **A) +23**
2. *conditional · binary*: If the product with the highest index in the most recent month shown fell by 28 points from that level and all other products stayed the same, would it still be among the three highest? → **No**
3. *not applicable · categorical*: What was the price index for aircraft parts and other aerospace equipment in the most recent month shown? → **Not Applicable**
4. *rank · categorical*: Focusing on the most recent month shown, which product has the sixth-highest price index? → **Boilers, tanks, valves, seals**
5. *extreme of calculation · multiple choice*: Of these four products, which has the widest gap, in either direction, between its index in the earlier month and its index in the most recent month shown?<br>A) Automotive glass, mirrors<br>B) Boats, other transport equip.<br>C) Boilers, tanks, valves, seals<br>D) Buses, special vehicles → **D) Buses, special vehicles**
6. *either or · categorical*: Between the earlier month and the most recent month shown, which product's index moved further, regardless of direction: Aircraft or Ball and roller bearings? → **Aircraft**
7. *range · numeric*: Looking only at the markers for the most recent month shown, how many index points lie between the highest and the lowest product? → **51.6 index points**
8. *comparison · numeric*: How many index points separate Aircraft engines and Appliances in the most recent month shown? → **51.6 index points**
9. *ratio · numeric*: In the most recent month shown, by what percentage does the second-highest product's index exceed the second-lowest product's index? → **28.05 percent**
10. *negated · binary*: True or false: neither Batteries and chargers nor Appliances had a higher price index in the most recent month shown than in the earlier month. → **False**

</details>

---

### 23100312_8

`matplotlib` · [code](../../artifacts/charts/23100312_8.py) · [questions and answer code](../../artifacts/qa/23100312_8.json)

A log-scale dumbbell of total screened passengers at each of the eight largest airports, in the latest month and the same month four years earlier, so questions can ask how airports rank now and which grew most since then.

<img src="img/23100312_8.png" alt="23100312_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *not applicable · categorical*: What was the number of transborder sector passengers screened at Vancouver in the most recent month shown? → **Not Applicable**
2. *extreme of calculation · categorical*: Which airport has the highest ratio of its most recent passenger count to its count in the earlier month shown? → **Ottawa**
3. *conditional · binary*: If Edmonton's passenger count rose by 165% from its level in the most recent month shown while Calgary's stayed the same, would Edmonton's exceed Calgary's? → **Yes**
4. *range · multiple choice*: Across the eight airports, about how many thousand passengers separate the highest and lowest counts in the most recent month shown?<br>A) 980 thousand<br>B) 1,300 thousand<br>C) 1,620 thousand<br>D) 1,940 thousand → **C) 1,620 thousand**
5. *ratio · numeric*: In the most recent month shown, Toronto Pearson's passenger count was how many times Vancouver's? → **1.885 times**
6. *either or · categorical*: Comparing each airport's most recent dot with its earlier one, which has the higher ratio of most recent to earlier passengers: Ottawa or Halifax Stanfield? → **Ottawa**
7. *trend · binary*: True or false: between the earlier month and the most recent month shown, Calgary's passenger count moved to a level that is more than 106% of its earlier level. → **True**
8. *negated · numeric*: How many of the eight airports did not reach half of the busiest airport's passenger count in the most recent month shown? → **6 airports**
9. *comparison · numeric*: Focusing on the most recent month shown, what is the absolute difference, in thousands of passengers, between Montréal Trudeau and Edmonton? → **486.7 thousands of passengers**
10. *rank · multiple choice*: Suppose the eight airports are ordered by percentage change in passengers from the earlier month to the most recent month shown, starting with the greatest increase. Where does Winnipeg rank?<br>A) First or second<br>B) Third or fourth<br>C) Fifth or sixth<br>D) Seventh or eighth → **B) Third or fourth**

</details>
