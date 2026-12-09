# Chart gallery: Bubble

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · **Bubble (9)** · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every bubble chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 14100017_5

`matplotlib` · [code](../../artifacts/charts/14100017_5.py) · [questions and answer code](../../artifacts/qa/14100017_5.json)

Bubbles place eight provinces by youth (15 to 24) employment rate and unemployment rate, with area showing the number of unemployed youth, so the latest month can be compared on rates and headcount, which often rank provinces differently.

<img src="img/14100017_5.png" alt="14100017_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · multiple choice*: Judging by bubble area, Alberta's number of unemployed youth is about how many times Manitoba's?<br>A) 2.2 times<br>B) 3.3 times<br>C) 4.4 times<br>D) 5.5 times → **C) 4.4 times**
2. *either or · categorical*: Among the provinces in the chart, is Saskatchewan's youth employment rate closer to the highest value or the lowest value? → **the lowest value**
3. *comparison · binary*: Is Alberta's youth unemployment rate above the simple average of the unemployment rates of the eight provinces in the chart? → **No**
4. *not applicable · categorical*: What is the unemployment rate of young women in Nova Scotia in the chart? → **Not Applicable**
5. *conditional · binary*: If British Columbia's youth unemployment rate were higher by 3 percentage points and all others stayed as shown, would it be the highest unemployment rate in the chart? → **Yes**
6. *extreme of calculation · numeric*: With the provinces ordered by youth employment rate, what is the largest gap in employment rate between two neighbours in that ordering? → **2.4 percentage points**
7. *not applicable · categorical*: What number of young people in British Columbia work full-time, according to the chart? → **Not Applicable**
8. *rank · multiple choice*: Considering only the five provinces listed below, which one has the second-highest youth unemployment rate in the chart?<br>A) British Columbia<br>B) Alberta<br>C) Saskatchewan<br>D) Manitoba<br>E) New Brunswick → **E) New Brunswick**
9. *range · numeric*: Focusing on Nova Scotia, New Brunswick, P.E. Island and Nfld. &amp; Labrador, how many percentage points separate the highest and lowest youth unemployment rates among these four? → **4.4 percentage points**
10. *negated · numeric*: How many of the provinces in the chart do not have a youth employment rate above 55%? → **6 provinces**

</details>

---

### 14100058_8

`altair` · [code](../../artifacts/charts/14100058_8.py) · [questions and answer code](../../artifacts/qa/14100058_8.json)

For nine provinces in the latest month, full-time seekers are set against part-time seekers, with bubble area for those who looked at job ads, so readers can ask which provinces rank higher on one measure than another.

<img src="img/14100058_8.png" alt="14100058_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: In the chart, the number of people who looked for full-time work in Alberta is how many times the number in Manitoba? → **5.041 times**
2. *either or · categorical*: Is the number of people who looked for part-time work in Quebec larger or smaller than the combined number in Alberta and British Columbia? → **smaller**
3. *rank · multiple choice*: Which province has the third-lowest number of people who looked for full-time work among the nine provinces shown?<br>A) Newfoundland &amp; Lab.<br>B) Nova Scotia<br>C) New Brunswick<br>D) Manitoba<br>E) Saskatchewan → **B) Nova Scotia**
4. *conditional · binary*: If the number of people who looked for full-time work rose by 216% in the province that ranks second on that measure, while all other provinces stayed the same, would that province overtake the one that ranks first? → **Yes**
5. *range · numeric*: How far apart, in thousands of persons, are the highest and lowest provinces on the measure of people who looked for part-time work? → **146.8 thousands of persons**
6. *comparison · binary*: True or false: more than 86 thousand people looked for full-time work in British Columbia. → **True**
7. *negated · numeric*: How many of the provinces shown did not have more than 105 thousand people who looked for part-time work? → **8 provinces**
8. *extreme of calculation · categorical*: Dividing the number who looked for part-time work by the number who looked for full-time work in each province, which province has the highest ratio? → **Alberta**
9. *range · multiple choice*: Judging by bubble area, about how large is the difference between the provinces with the most and the fewest unemployed people who looked at job ads?<br>A) 334 thousand<br>B) 446 thousand<br>C) 558 thousand<br>D) 670 thousand → **B) 446 thousand**
10. *not applicable · categorical*: What is the number of people who looked for full-time work in Prince Edward Island in the chart? → **Not Applicable**

</details>

---

### 14100471_9

`altair` · [code](../../artifacts/charts/14100471_9.py) · [questions and answer code](../../artifacts/qa/14100471_9.json)

Bubbles for seven Canadian regions plot landed immigrants' participation rate against their unemployment rate, with area showing employment, so readers can rank regions on either rate and compare workforce size at the latest month.

<img src="img/14100471_9.png" alt="14100471_9" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · categorical*: Which region's participation rate is furthest, in either direction, from the simple average of the seven regions' participation rates in the chart? → **Saskatchewan**
2. *range · numeric*: How many percentage points separate the highest and lowest unemployment rates among the regions in the chart? → **3.9 percentage points**
3. *negated · numeric*: Looking only at the four regions with the largest employment, how many do not have an unemployment rate above the simple average of all seven regions' rates? → **0 regions**
4. *negated · binary*: True or false: no region in the chart has a participation rate above 78%. → **False**
5. *not applicable · categorical*: What is the unemployment rate of landed immigrants in Nova Scotia in the chart? → **Not Applicable**
6. *ratio · multiple choice*: Judging by bubble area, Ontario's employment is about how many times Alberta's employment?<br>A) 3.6 times<br>B) 4.8 times<br>C) 6.0 times → **A) 3.6 times**
7. *rank · multiple choice*: When the regions are ordered from highest to lowest participation rate, approximately what rate does the third-ranked region have?<br>A) 73%<br>B) 75%<br>C) 77%<br>D) 79% → **A) 73%**
8. *comparison · numeric*: Compared with each other, by how many percentage points do the unemployment rates of Quebec and Alberta differ (as an absolute difference)? → **1.7 percentage points**
9. *either or · categorical*: Among the regions in the chart, is British Columbia's participation rate closer to the highest rate or the lowest rate? → **the lowest rate**
10. *conditional · binary*: If Saskatchewan's unemployment rate rose by 3 percentage point(s) while the other regions stayed the same, would it be higher than Ontario's? → **Yes**

</details>

---

### 18100001_5

`seaborn` · [code](../../artifacts/charts/18100001_5.py) · [questions and answer code](../../artifacts/qa/18100001_5.json)

Nine cities placed by regular gasoline price (x), diesel price (y) and household heating fuel price (bubble area) in the latest month, inviting questions on which city is dearest for each fuel and where the three rankings disagree.

<img src="img/18100001_5.png" alt="18100001_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *range · numeric*: How many cents per litre separate the highest and lowest diesel prices among the nine cities in the chart? → **69.3 cents per litre**
2. *conditional · binary*: If regular gasoline in the city where it is cheapest rose by 8 cents per litre, would its new price be above the current average regular gasoline price of the nine cities shown? → **No**
3. *negated · numeric*: Looking at the vertical axis, how many of the nine cities do not have a diesel price above 282 cents per litre? → **7 cities**
4. *either or · categorical*: Is the diesel price in Charlottetown &amp; Summerside closer to the highest diesel price shown or to the lowest diesel price shown? → **the highest diesel price shown**
5. *not applicable · categorical*: What is the price of premium unleaded gasoline in Halifax in the chart? → **Not Applicable**
6. *extreme of calculation · multiple choice*: Of the following cities, which has the largest absolute gap between its diesel price and its regular gasoline price?<br>A) St. John's<br>B) Saint John<br>C) Montréal<br>D) Toronto<br>E) Yellowknife → **C) Montréal**
7. *comparison · binary*: True or false: the average regular gasoline price of Whitehorse and Yellowknife is higher than that of Québec City and Montréal. → **False**
8. *rank · multiple choice*: Ranking the nine cities by regular gasoline price, what is the third-highest price, in cents per litre?<br>A) 196<br>B) 200<br>C) 204<br>D) 208 → **A) 196**
9. *ratio · numeric*: Based on bubble area, the household heating fuel price in the city with the largest bubble is how many times the price in the city with the smallest bubble? → **1.274 times**
10. *not applicable · categorical*: What is the diesel price in Winnipeg, in cents per litre, in the chart? → **Not Applicable**

</details>

---

### 18100004_8

`seaborn` · [code](../../artifacts/charts/18100004_8.py) · [questions and answer code](../../artifacts/qa/18100004_8.json)

Bubbles place nine provinces by rented-accommodation and owned-accommodation price indexes, with area showing water, fuel and electricity, so readers can compare which shelter costs have risen most in each province as of the latest month.

<img src="img/18100004_8.png" alt="18100004_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *conditional · categorical*: Considering only the provinces whose rented accommodation index is above the average of the nine provinces shown, which one has the lowest owned accommodation index? → **New Brunswick**
2. *extreme of calculation · numeric*: Take each province's distance, above or below, from the nine-province average of the owned accommodation index: how many index points is the largest such distance in the chart? → **44.08 index points**
3. *rank · multiple choice*: Ranking the provinces from highest to lowest owned accommodation index, what is the index value of the province in third place?<br>A) 210<br>B) 220<br>C) 230<br>D) 240 → **C) 230**
4. *range · numeric*: How many index points separate the provinces with the highest and lowest rented accommodation indexes in the chart? → **24.3 index points**
5. *either or · categorical*: On the rented accommodation axis, is the gap between the two highest provinces larger or smaller than the gap between the two lowest provinces? → **larger**
6. *not applicable · categorical*: What is the price index for total shelter, with all its components combined, in Manitoba in the chart? → **Not Applicable**
7. *comparison · binary*: True or false: British Columbia's owned accommodation index is higher than 177 in the chart. → **False**
8. *negated · numeric*: How many of the provinces shown do not reach the nine-province average on either axis, being below average for both rented and owned accommodation? → **3 provinces**
9. *ratio · multiple choice*: Judging by bubble area, the highest water, fuel and electricity index among the provinces is about how many times the lowest one?<br>A) 1.57 times<br>B) 1.82 times<br>C) 2.07 times<br>D) 2.32 times → **B) 1.82 times**
10. *negated · binary*: Is it correct that neither Quebec nor Saskatchewan has a rented accommodation index above 176 in the chart? → **No**

</details>

---

### 18100245_9

`matplotlib` · [code](../../artifacts/charts/18100245_9.py) · [questions and answer code](../../artifacts/qa/18100245_9.json)

Nine provinces placed by their chicken breast price (x), salmon price (y) and potato bag price (bubble area) in the latest month, so readers can ask which provinces are dear or cheap on all three and how their rankings differ.

<img src="img/18100245_9.png" alt="18100245_9" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *comparison · binary*: True or false: chicken breasts in Alberta cost more than &#36;16.95 per kg in the chart. → **False**
2. *range · numeric*: How many dollars per kg separate the most expensive and the cheapest salmon among the nine provinces shown? → **12.92 dollars per kg**
3. *ratio · numeric*: Based on bubble area, the highest potato price among the provinces shown is how many times the lowest one? → **1.967 times**
4. *rank · multiple choice*: Among the four provinces listed below, which one has the second-highest salmon price in the chart?<br>A) Nova Scotia<br>B) Quebec<br>C) Ontario<br>D) British Columbia → **A) Nova Scotia**
5. *conditional · binary*: If salmon in the province where it is cheapest rose by &#36;6.01 per kg, would it cost more there than the current average of the nine provinces' salmon prices shown? → **Yes**
6. *either or · categorical*: Is the price of chicken breasts in Saskatchewan closer to the highest price or the lowest price of chicken breasts among the provinces shown? → **the highest price**
7. *negated · numeric*: How many of the nine provinces shown do not have a chicken breast price above &#36;15.03 per kg? → **4 provinces**
8. *not applicable · categorical*: What is the price of salmon per kg in Prince Edward Island in the chart? → **Not Applicable**
9. *extreme of calculation · multiple choice*: For each province, take the salmon price minus the chicken breast price, both per kg. What is the largest such gap among the provinces shown?<br>A) &#36;19.90<br>B) &#36;22.30<br>C) &#36;24.70<br>D) &#36;27.10 → **A) &#36;19.90**
10. *either or · categorical*: Which has the more expensive chicken breasts: the province with the largest bubble or the province with the smallest bubble? → **the province with the largest bubble**

</details>

---

### 20100056_7

`matplotlib` · [code](../../artifacts/charts/20100056_7.py) · [questions and answer code](../../artifacts/qa/20100056_7.json)

Nine retail subsectors placed by their latest-month unadjusted sales in Quebec (x), Alberta (y) and Ontario (area), so readers can compare which store types rank differently across provinces.

<img src="img/20100056_7.png" alt="20100056_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · multiple choice*: Judging by bubble area, about how many times as large were Ontario sales of Vehicles &amp; parts as Ontario sales of Food &amp; beverage?<br>A) 1.0 times<br>B) 1.6 times<br>C) 2.2 times<br>D) 2.8 times → **B) 1.6 times**
2. *rank · multiple choice*: Of the four store types listed below, which one ranks second-highest by sales in Alberta?<br>A) Building &amp; garden<br>B) Health &amp; personal<br>C) Gasoline &amp; fuel<br>D) General merchandise → **C) Gasoline &amp; fuel**
3. *not applicable · categorical*: What were General merchandise sales in British Columbia, in millions of dollars, in the month shown in the chart? → **Not Applicable**
4. *either or · categorical*: Looking at Quebec sales in the chart, which store type sold more: Clothing &amp; jewellery or Sports, hobby &amp; misc.? → **Sports, hobby &amp; misc.**
5. *extreme of calculation · numeric*: Suppose each store type's Alberta sales are divided by its Quebec sales. What is the highest of these ratios among the store types shown? → **0.9801 times**
6. *either or · categorical*: Is the larger Ontario bubble the one for Building &amp; garden or the one for Clothing &amp; jewellery? → **Clothing &amp; jewellery**
7. *range · numeric*: How many millions of dollars separate the highest and lowest Alberta sales among the store types shown in the chart, leaving out Vehicles &amp; parts? → **1,016 millions of dollars**
8. *negated · numeric*: How many of the store types shown did not exceed the average Quebec sales of all the store types in the chart? → **7 store types**
9. *comparison · binary*: True or false: Health &amp; personal sales in Alberta were more than 620 million dollars in the month shown. → **True**
10. *conditional · binary*: If Quebec sales of Food &amp; beverage fell by 55% while every other store type stayed the same, would they still be higher than Quebec sales of General merchandise? → **No**

</details>

---

### 20100085_7

`altair` · [code](../../artifacts/charts/20100085_7.py) · [questions and answer code](../../artifacts/qa/20100085_7.json)

A bubble chart of nine provinces at the latest month: other-fuel sales (x) against zero-emission sales (y), with area for all fuel types. Readers can rank ZEV sales and spot provinces that sell unusually many or few for their market size.

<img src="img/20100085_7.png" alt="20100085_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *not applicable · categorical*: What was the number of zero-emission trucks, excluding passenger cars, sold in Quebec in the most recent month shown? → **Not Applicable**
2. *range · numeric*: Across the nine provinces in the chart, what is the difference between the highest and the lowest zero-emission vehicle sales? → **1.103e+04 vehicles**
3. *ratio · numeric*: Reading the horizontal axis, Saskatchewan's sales of all other fuel types are how many times New Brunswick's? → **1.286 times**
4. *conditional · numeric*: Considering only the five provinces with the smallest bubbles (sales of all fuel types), what is the average of their sales of all other fuel types? → **4,292 vehicles**
5. *extreme of calculation · multiple choice*: Of the following provinces, which has the lowest ratio of zero-emission sales to sales of all other fuel types in the chart?<br>A) Alberta<br>B) Manitoba<br>C) Nfld. &amp; Labrador<br>D) Saskatchewan → **C) Nfld. &amp; Labrador**
6. *negated · binary*: Is it true that neither Nova Scotia nor New Brunswick sold more zero-emission vehicles than Manitoba in the most recent month shown? → **Yes**
7. *not applicable · categorical*: What was the total dollar value of the zero-emission vehicles sold in B.C. &amp; Territories in the most recent month shown? → **Not Applicable**
8. *comparison · binary*: True or false: judging by bubble area, Quebec's sales of all fuel types were more than 80% of Ontario's. → **False**
9. *either or · categorical*: Based on the vertical axis, which sold more zero-emission vehicles in the most recent month shown: Quebec or the other eight provinces combined? → **the other eight provinces combined**
10. *rank · multiple choice*: When the provinces are ordered by sales of all other fuel types from highest to lowest, about how many such vehicles did the fourth-ranked province sell?<br>A) 7,800<br>B) 9,900<br>C) 12,000<br>D) 14,100 → **D) 14,100**

</details>

---

### 23100312_7

`plotly` · [code](../../artifacts/charts/23100312_7.py) · [questions and answer code](../../artifacts/qa/23100312_7.json)

Each large airport is placed by its domestic (x) and transborder (y) passengers in the latest month, with bubble area showing screened non-passengers, so questions can ask which airports are U.S.-oriented, how they rank on each measure, and where rankings differ.

<img src="img/23100312_7.png" alt="23100312_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: At Vancouver (YVR), the number of transborder passengers is what percentage of the number of domestic passengers? → **47.74 percent**
2. *range · numeric*: Leaving Toronto (YYZ) aside, what is the difference in domestic passengers between the airport with the most and the airport with the fewest? → **3.125e+05 passengers**
3. *extreme of calculation · categorical*: Relative to its domestic passengers, which airport in the chart has the smallest number of transborder passengers? → **Winnipeg (YWG)**
4. *either or · categorical*: Which airport is placed further along the domestic passengers axis: Vancouver (YVR) or Calgary (YYC)? → **Vancouver (YVR)**
5. *range · multiple choice*: Focusing on transborder passengers, about how far apart are the highest and lowest airports in the chart?<br>A) 440,000<br>B) 520,000<br>C) 600,000<br>D) 680,000 → **B) 520,000**
6. *rank · multiple choice*: Which airport has the second-lowest number of domestic passengers in the chart?<br>A) Edmonton (YEG)<br>B) Halifax (YHZ)<br>C) Ottawa (YOW)<br>D) Winnipeg (YWG) → **B) Halifax (YHZ)**
7. *comparison · binary*: True or false: Montréal (YUL) had more than 150,000 transborder passengers. → **True**
8. *negated · binary*: Based on bubble area, is it true that no other airport screened at least half as many non-passengers as the airport with the largest bubble? → **No**
9. *not applicable · categorical*: What was the number of other international sector passengers screened at Vancouver (YVR)? → **Not Applicable**
10. *conditional · numeric*: Considering only the four airports with the fewest domestic passengers, what is their average number of transborder passengers? → **6.688e+04 passengers**

</details>
