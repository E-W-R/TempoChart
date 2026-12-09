# Chart gallery: Heatmap

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · **Heatmap (11)** · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every heatmap chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 10100132_1

`matplotlib` · [code](../../artifacts/charts/10100132_1.py) · [questions and answer code](../../artifacts/qa/10100132_1.json)

A heatmap of all seven commodity indexes over the last 24 months. The latest column shows which groups are hot or cold now, and how far each has moved from earlier months.

<img src="img/10100132_1.png" alt="10100132_1" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: Between the first month shown and the most recent month, which index moved by more points in absolute terms, up or down: Energy or Fish? → **Energy**
2. *conditional · binary*: If the second-highest index in the most recent month shown rose by 8% while the highest stayed the same, would it overtake the highest? → **No**
3. *extreme of calculation · categorical*: Comparing the most recent month with the same month a year earlier, which row of the heatmap shows the largest percentage change in either direction? → **Energy**
4. *trend · multiple choice*: How does the Energy index in the most recent month compare with its own average over the last 12 months shown (including the most recent)?<br>A) More than 10% above the average<br>B) Above the average by 10% or less<br>C) At the average or below it by 10% or less<br>D) More than 10% below the average → **B) Above the average by 10% or less**
5. *negated · numeric*: How many of the seven rows did not have a higher index in the most recent month than in the first month shown? → **2 rows**
6. *trend · multiple choice*: Focusing on the Forestry row, by about how many index points did the value change from the same month a year earlier to the most recent month?<br>A) +23<br>B) +73<br>C) +123<br>D) +173 → **A) +23**
7. *ratio · numeric*: In the most recent month shown, the Energy index was how many times the Agriculture index? → **4.318 times**
8. *range · numeric*: Based on the colour bar, how many index points separate the highest and lowest of the seven rows in the most recent month shown? → **1,384 index points**
9. *not applicable · categorical*: What was the Canadian-dollar-terms value of the Energy index in the most recent month shown? → **Not Applicable**
10. *comparison · binary*: True or false: the Metals &amp; minerals index stood above 957 in the most recent month shown. → **True**

</details>

---

### 14100036_4

`seaborn` · [code](../../artifacts/charts/14100036_4.py) · [questions and answer code](../../artifacts/qa/14100036_4.json)

A year-by-month heatmap of average weekly hours in Canadian construction over the last 240 months, showing the strong seasonal cycle, with the latest month outlined so readers can compare it with the same month in earlier years.

<img src="img/14100036_4.png" alt="14100036_4" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · numeric*: Looking at the last 12 months shown, ending with the most recent one, how large was the biggest drop in average weekly hours from one month to the next? → **3.9 hours**
2. *negated · binary*: True or false: in none of the last 12 months shown, including the most recent, were average weekly hours below 35. → **False**
3. *not applicable · categorical*: What were the average actual weekly hours of self-employed construction workers in the most recent month shown? → **Not Applicable**
4. *trend · multiple choice*: By about how many hours did the average work week change from the previous month shown to the most recent (outlined) month?<br>A) +1<br>B) +3<br>C) +5<br>D) +7 → **A) +1**
5. *rank · numeric*: Counting from the highest, what rank does the outlined most recent month hold among all the cells in its own column of the heatmap? → **16 rank**
6. *range · numeric*: Within the column that contains the outlined most recent month, what is the difference between the highest and lowest average weekly hours across all the years shown, including the most recent? → **3.8 hours**
7. *comparison · binary*: Are average weekly hours in the most recent month shown higher than the average for that same calendar month over the five preceding years? → **No**
8. *trend · numeric*: For each of the last 12 months shown, up to and including the most recent, compare average weekly hours with the month just before: in how many of these 12 months did hours increase? → **7 months**
9. *either or · categorical*: Based on the last 12 months shown, are average hours in the most recent month closer to the highest value or the lowest value of that 12-month window? → **the lowest value**
10. *conditional · multiple choice*: If average weekly hours fell by 20% from their level in the most recent month shown, about how many hours per week would that be?<br>A) 22<br>B) 24<br>C) 26<br>D) 28 → **D) 28**

</details>

---

### 14100065_4

`matplotlib` · [code](../../artifacts/charts/14100065_4.py) · [questions and answer code](../../artifacts/qa/14100065_4.json)

A year-by-month heatmap of the number of temporary employees in Canada, which shows the seasonal summer peak and how the latest month compares with the same month in earlier years.

<img src="img/14100065_4.png" alt="14100065_4" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *conditional · binary*: If the number of temporary employees rose by 13% from its level in the most recent month shown, would it exceed the highest value among the last 12 months shown? → **No**
2. *not applicable · categorical*: What was the number of permanent employees aged 15+ in Canada in the most recent month shown? → **Not Applicable**
3. *ratio · numeric*: The number of temporary employees in the most recent month shown is how many times the lowest value anywhere in the heatmap? → **1.583 times**
4. *range · numeric*: Looking only at the last 12 months shown, up to and including the most recent one, how far apart are the highest and lowest numbers of temporary employees, in thousands? → **679.4 thousands of persons**
5. *comparison · binary*: True or false: the number of temporary employees in the most recent month shown was above the average of the last 12 months shown (including the most recent month). → **False**
6. *either or · categorical*: Considering the last 24 months shown, is the value in the most recent month closer to the highest value or the lowest value of that window? → **the lowest value**
7. *rank · numeric*: Counting from the highest (1 = highest), what rank does the most recent month hold for temporary employees among the last 12 months shown? → **7 rank**
8. *extreme of calculation · categorical*: Comparing each of the last 12 months shown with the same month a year earlier, which of these 12 months had the largest change in either direction? → **2025-12**
9. *trend · multiple choice*: By roughly how many thousands did the number of temporary employees change between the first month shown and the most recent month shown?<br>A) +57<br>B) +137<br>C) +217<br>D) +297 → **B) +137**
10. *negated · multiple choice*: Focusing on the column of the most recent month shown, in how many of the earlier years shown was that same calendar month's value not below the most recent one?<br>A) None<br>B) One<br>C) Two<br>D) Three or more → **B) One**

</details>

---

### 16100011_4

`seaborn` · [code](../../artifacts/charts/16100011_4.py) · [questions and answer code](../../artifacts/qa/16100011_4.json)

A heatmap of unadjusted monthly manufacturing sales in ten mid-sized CMAs over the last two years shows seasonal swings, so questions can rank cities in the latest month and compare it with a year earlier.

<img src="img/16100011_4.png" alt="16100011_4" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *trend · categorical*: Over the last 12 months shown, up to and including the most recent one, in which month did Windsor record its highest manufacturing sales? → **2026-06**
2. *trend · multiple choice*: By how many millions of dollars did Hamilton's manufacturing sales change from the same month a year earlier to the most recent month shown?<br>A) +6<br>B) +106<br>C) +206<br>D) +306 → **B) +106**
3. *rank · multiple choice*: Focusing on the four areas listed below, which one had the second-highest sales among them in the most recent month shown?<br>A) Kitchener-Waterloo<br>B) Windsor<br>C) Winnipeg<br>D) Québec → **D) Québec**
4. *comparison · binary*: True or false: Kitchener-Waterloo's manufacturing sales in the most recent month shown were above 3,406 million dollars. → **False**
5. *extreme of calculation · categorical*: Which area's sales changed the most in dollar terms, whether up or down, from the previous month shown to the most recent month? → **Kitchener-Waterloo**
6. *conditional · numeric*: If the area with the highest sales is excluded, what is the average of the remaining nine areas' sales in the most recent month shown, in millions of dollars? → **1,270 millions of dollars**
7. *not applicable · categorical*: What were Winnipeg's sales in food manufacturing in the most recent month shown? → **Not Applicable**
8. *negated · binary*: Is it true that Québec's sales in the most recent month were not above its own average over the last 12 months shown (the most recent month included)? → **No**
9. *range · numeric*: Looking down the most recent month's column of the heatmap, how many millions of dollars separate the highest and lowest sales among the areas shown? → **2,576 millions of dollars**
10. *ratio · numeric*: Compared with Hamilton's sales in the most recent month shown, how large were Winnipeg's sales in that month, expressed as a percentage of Hamilton's? → **62.58 percent**

</details>

---

### 18100004_2

`plotly` · [code](../../artifacts/charts/18100004_2.py) · [questions and answer code](../../artifacts/qa/18100004_2.json)

Heatmap of Canada's eight major CPI components over the last 24 months, so readers can compare component levels in the latest month and spot which components rose over the window.

<img src="img/18100004_2.png" alt="18100004_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: In the most recent month shown, how many times as high was the Transportation index as the Clothing &amp; footwear index? → **1.916 times**
2. *trend · multiple choice*: Looking along the Food row of the heatmap, by what percentage did the index change from the first month shown to the most recent month?<br>A) It fell, or rose by less than 4%<br>B) It rose by at least 4% but less than 6%<br>C) It rose by at least 6% but less than 8%<br>D) It rose by 8% or more → **B) It rose by at least 4% but less than 6%**
3. *conditional · numeric*: Excluding the two components with the highest index values in the most recent month shown, what is the average index of the remaining six components in that month? → **150.9 index, 2002=100**
4. *negated · numeric*: How many of the eight components did not have an index above 173 in the most recent month shown? → **4 components**
5. *range · numeric*: Across the cells of the heatmap's most recent month, how many index points separate the highest component from the lowest? → **106.9 index points**
6. *either or · categorical*: Which had the higher index in the most recent month shown: Household ops. &amp; furnishings or Recreation &amp; education? → **Recreation &amp; education**
7. *trend · binary*: Did the Transportation index reach its highest level of all the months shown in the most recent month? → **No**
8. *rank · multiple choice*: Ranking the eight components by their index in the most recent month shown, approximately what is the value of the third-highest?<br>A) 174<br>B) 183<br>C) 192<br>D) 201 → **C) 192**
9. *extreme of calculation · categorical*: Based on the first and the most recent months shown, which component's index increased by the most points between them? → **Transportation**
10. *comparison · binary*: True or false: the Health &amp; personal care index was higher than 146 in the most recent month shown. → **True**

</details>

---

### 18100205_3

`seaborn` · [code](../../artifacts/charts/18100205_3.py) · [questions and answer code](../../artifacts/qa/18100205_3.json)

A heatmap of the total index for 10 Ontario metropolitan areas over the last 24 months. Questions can ask which city is highest in the latest month and how each city's colour has shifted since a year earlier.

<img src="img/18100205_3.png" alt="18100205_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · numeric*: How many of the cities shown did not reach an index of 117 in the most recent month shown? → **3 cities**
2. *trend · multiple choice*: By about how many index points did Kitchener-Waterloo's index change from the first month shown to the most recent month?<br>A) -4<br>B) +0<br>C) +6<br>D) +10 → **A) -4**
3. *trend · binary*: Focusing on the London row, is the index lower in the most recent month shown than it was in the same month a year earlier? → **Yes**
4. *ratio · numeric*: In the most recent month shown, St. Catharines-Niagara's index was how many times Oshawa's? → **1.062 times**
5. *comparison · binary*: True or false: in the most recent month shown, the indexes of Windsor and Toronto were more than 44 points apart. → **False**
6. *not applicable · categorical*: What was the land-only price index for Hamilton in the most recent month shown? → **Not Applicable**
7. *rank · multiple choice*: Ordering the cities from highest to lowest index in the most recent month shown, what is approximately the third-highest index value?<br>A) 144<br>B) 152<br>C) 160<br>D) 168 → **A) 144**
8. *extreme of calculation · categorical*: Which city's index changed the most in percentage terms, whether up or down, between the first month shown and the most recent month? → **Toronto**
9. *range · numeric*: Looking down the column for the most recent month, how many index points separate the city with the highest index from the city with the lowest? → **57.2 index points**
10. *conditional · categorical*: Considering only the cities whose index in the most recent month shown is above the average of all the cities shown for that month, which one has the lowest index? → **London**

</details>

---

### 18100266_4

`plotly` · [code](../../artifacts/charts/18100266_4.py) · [questions and answer code](../../artifacts/qa/18100266_4.json)

A month-by-product heatmap of eight volatile commodity price indexes (fuels, metals, fertilizers, canola oil) over the last three years, showing where each index stands in the latest month after recent swings.

<img src="img/18100266_4.png" alt="18100266_4" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *range · numeric*: Over the last 12 months shown, ending at the most recent month, what is the range (highest minus lowest) of the Precious metal products index? → **214.4 index points**
2. *ratio · numeric*: Looking only at the most recent month shown, the highest index among the eight products is how many times the lowest one? → **2.433 times**
3. *comparison · binary*: True or false: the Aviation fuel index was above 187 in the most recent month shown. → **True**
4. *rank · categorical*: Which product has the third-highest index in the most recent month shown? → **Other non-ferrous metals**
5. *negated · binary*: Is it true that in none of the 11 months before the most recent month shown was the Ammonia &amp; fertilizers index higher than in the most recent month? → **No**
6. *trend · multiple choice*: From the first month shown to the most recent one, by about how many index points did Other non-ferrous metals change?<br>A) +10<br>B) +50<br>C) +90<br>D) +130 → **B) +50**
7. *not applicable · categorical*: What was the index for basic and semi-finished aluminum products in the most recent month shown? → **Not Applicable**
8. *extreme of calculation · multiple choice*: Among the following products, which had the largest change in index points, whether up or down, from the previous month shown to the most recent month?<br>A) Aviation fuel<br>B) Asphalt products<br>C) Precious metal products<br>D) Ammonia &amp; fertilizers → **C) Precious metal products**
9. *trend · numeric*: How far has the Canola oil (crude/industrial) index risen from its lowest point in the last 12 months shown to the most recent month? → **57.1 index points**
10. *either or · categorical*: Considering all months from the first shown to the most recent, is the most recent Asphalt products index closer to its highest value or its lowest value? → **its highest value**

</details>

---

### 20100085_2

`seaborn` · [code](../../artifacts/charts/20100085_2.py) · [questions and answer code](../../artifacts/qa/20100085_2.json)

A year × month heatmap of Canadian sales of new North American-built motor vehicles over the last 120 months, with the latest month outlined so its value can be compared with the same month in earlier years and with the seasonal pattern.

<img src="img/20100085_2.png" alt="20100085_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *not applicable · categorical*: What was the number of new Japanese-built motor vehicles sold in Canada in the most recent month shown? → **Not Applicable**
2. *range · numeric*: Over the last 12 months shown, ending at the outlined cell, how far apart were the highest and lowest monthly sales, in thousands of units? → **49 thousands of units**
3. *ratio · multiple choice*: Sales in the most recent month shown were about what percentage of the average monthly sales over the last 12 months shown (including the most recent month)?<br>A) 78%<br>B) 87%<br>C) 96%<br>D) 105% → **D) 105%**
4. *either or · categorical*: Are sales in the most recent month shown closer to their level in the previous month or the same month a year earlier? → **the previous month**
5. *negated · numeric*: Counting the most recent month itself, how many of the last 12 months shown had sales that did not exceed the most recent month's sales? → **7 months**
6. *trend · binary*: Did sales change by more than 1 thousand units, in either direction, from the previous month shown to the most recent month? → **No**
7. *rank · multiple choice*: Looking at the last 12 months shown, up to and including the outlined one, what was the third-highest monthly sales figure?<br>A) 120 thousand units<br>B) 129 thousand units<br>C) 138 thousand units<br>D) 147 thousand units → **A) 120 thousand units**
8. *trend · categorical*: Within the last 12 months shown, ending at the most recent one, which month saw the steepest drop in sales compared with the month before it? → **2025-12**
9. *conditional · binary*: If sales in the most recent month shown had been 15% higher, would they have exceeded those of each of the 11 months before it? → **Yes**
10. *comparison · numeric*: What is the absolute difference, in thousands of units, between sales in the most recent month shown and sales in the same month two years earlier? → **2.934 thousands of units**

</details>

---

### 23100079_2

`seaborn` · [code](../../artifacts/charts/23100079_2.py) · [questions and answer code](../../artifacts/qa/23100079_2.json)

A year × month heatmap of the major airlines' load factor over the last 120 months, showing the seasonal pattern and how the latest month compares with the same month in earlier years.

<img src="img/23100079_2.png" alt="23100079_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: Over the last 12 months shown, is the most recent month's load factor closer to the highest value or the lowest value? → **the highest value**
2. *negated · binary*: True or false: none of the last 12 months shown, ending with the most recent one, had a load factor below 80%. → **True**
3. *extreme of calculation · categorical*: Looking at the last 12 months shown, in which month (and year) did the load factor drop the most compared with the month before? → **2026-09**
4. *comparison · binary*: Is the load factor in the most recent month shown higher than in the same month a year earlier? → **Yes**
5. *rank · multiple choice*: Counting from the highest load factor, what rank does the most recent month hold among the last 6 months shown?<br>A) First or second<br>B) Third or fourth<br>C) Fifth or sixth → **B) Third or fourth**
6. *not applicable · categorical*: What was the load factor on domestic flights alone in the most recent month shown? → **Not Applicable**
7. *range · multiple choice*: Focusing on the calendar month of the most recent period, how many percentage points separate the highest and lowest load factors in that column across all the years shown, up to the most recent one?<br>A) 19<br>B) 27<br>C) 35<br>D) 43 → **D) 43**
8. *conditional · numeric*: If the load factor changed next month by the same number of percentage points as it did from the previous month shown to the most recent one, what would it be? → **83 percent**
9. *ratio · numeric*: The load factor in the most recent month shown is how many times the lowest load factor anywhere in the heatmap? → **3.292 times**
10. *trend · numeric*: In how many of the last 12 months shown, including the most recent one, did the load factor rise compared with the month immediately before? → **5 months**

</details>

---

### 24100050_1

`altair` · [code](../../artifacts/charts/24100050_1.py) · [questions and answer code](../../artifacts/qa/24100050_1.json)

A heatmap of monthly overseas visitors to Canada by continent over the last two years shows how each region's latest month compares with its own seasonal pattern and with the other regions.

<img src="img/24100050_1.png" alt="24100050_1" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · categorical*: Which region has the second-highest number of visitors in the most recent month shown? → **Asia**
2. *trend · binary*: True or false: from the previous month shown to the most recent one, the number of visitors from Asia changed by more than 10,000 (in either direction). → **False**
3. *not applicable · categorical*: What was the number of visitors from the United States of America in the most recent month shown? → **Not Applicable**
4. *range · numeric*: Looking only at the most recent month's column, what is the difference in visitors between the region with the most and the region with the fewest? → **3.575e+05 visitors**
5. *ratio · numeric*: What is the ratio of visitors from Oceania to visitors from Africa in the most recent month shown? → **1.728 times**
6. *negated · binary*: Is it true that no region had fewer visitors in the most recent month shown than in the same month a year earlier? → **No**
7. *comparison · multiple choice*: Compared with the previous month and with the same month a year earlier, where does Europe's number of visitors in the most recent month shown fall?<br>A) Above both<br>B) Between them<br>C) Below both → **B) Between them**
8. *extreme of calculation · categorical*: Which region's number of visitors changed by the largest percentage, whether up or down, from the previous month shown to the most recent month? → **Europe**
9. *trend · numeric*: Focusing on the Americas (excl. US) row, in how many of the last 12 months shown, up to and including the most recent, did visitors increase over the month before? → **6 months**
10. *conditional · multiple choice*: If the region with the most visitors in the most recent month shown is left out, about what is the average number of visitors across the remaining four regions in that month?<br>A) 70,000<br>B) 80,000<br>C) 90,000<br>D) 100,000 → **D) 100,000**

</details>

---

### 33100163_3

`seaborn` · [code](../../artifacts/charts/33100163_3.py) · [questions and answer code](../../artifacts/qa/33100163_3.json)

A year-by-month grid of the Australian dollar's value in Canadian dollars with the latest month outlined, so readers can compare it with the same month in earlier years.

<img src="img/33100163_3.png" alt="33100163_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · categorical*: Over the last 12 months shown, in which month did the Australian dollar rise the most in value compared with the month before? → **2026-02**
2. *rank · numeric*: Looking only at the column of the heatmap that contains the most recent month, what rank does the most recent value hold among all the years with a cell in that column, counting from the highest (1 = highest)? → **2 rank**
3. *trend · multiple choice*: By about how many Canadian dollars per Australian dollar did the rate change from the same month a year earlier to the most recent month shown?<br>A) +0.028<br>B) +0.048<br>C) +0.068<br>D) +0.088 → **B) +0.048**
4. *either or · categorical*: Is the most recent month's rate closer to the highest value or to the lowest value of the last 12 months shown? → **the highest value**
5. *trend · numeric*: Across the last 12 months shown, how many months had a higher Australian dollar rate than the month immediately before? → **7 months**
6. *negated · binary*: True or false: in none of the last 12 months shown, including the most recent, was the Australian dollar worth less than 0.936 Canadian dollars. → **False**
7. *conditional · binary*: If the Australian dollar's value in the most recent month shown were 3% higher, would it exceed every one of the 35 monthly values that come just before it in the chart? → **No**
8. *comparison · numeric*: Compared with the first month shown in the chart, what is the absolute difference in the Australian dollar's value in the most recent month? → **0.0235 Canadian dollars per Australian dollar**
9. *ratio · multiple choice*: Based on the heatmap, how did the rate change in percentage terms from the same month two years earlier to the most recent month shown?<br>A) It fell by more than 3%<br>B) It fell by 3% or less<br>C) It rose by 3% or less<br>D) It rose by more than 3% → **D) It rose by more than 3%**
10. *range · numeric*: Focusing on the last 24 months shown, ending with the red-boxed month, how far apart are the highest and lowest monthly rates? → **0.1145 Canadian dollars per Australian dollar**

</details>
