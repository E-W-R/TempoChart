# Chart gallery: Radar

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · **Radar (8)** · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every radar chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 10100132_5

`matplotlib` · [code](../../artifacts/charts/10100132_5.py) · [questions and answer code](../../artifacts/qa/10100132_5.json)

A radar of six Fisher commodity price indexes (total, total excluding energy, and four groups), comparing the latest month with the same month five years earlier, so readers can rank the groups now and see which moved most.

<img src="img/10100132_5.png" alt="10100132_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: Between the earlier month and the most recent month shown, which index moved by more points in absolute terms: Forestry or Agriculture? → **Forestry**
2. *not applicable · categorical*: What was the index value for Fish in the most recent month shown? → **Not Applicable**
3. *comparison · binary*: True or false: in the most recent month shown, the Metals and minerals index and the Agriculture index were more than 595 points apart. → **True**
4. *negated · binary*: Is it true that none of the six spokes had a lower index value in the most recent month shown than in the earlier month? → **No**
5. *rank · categorical*: Focusing on the most recent month shown, which of the six spokes has the second-lowest index value? → **Forestry**
6. *conditional · numeric*: Considering only Energy, Metals and minerals, Forestry and Agriculture, and leaving out whichever of these is highest, what is the average index value of the remaining three in the most recent month shown? → **623.7 index points**
7. *extreme of calculation · multiple choice*: For which of these spokes is the most recent month's value the largest relative to (as a multiple of) its own value in the earlier month shown?<br>A) Forestry<br>B) Energy<br>C) Agriculture<br>D) Metals and minerals → **D) Metals and minerals**
8. *trend · multiple choice*: By about how many points did the All commodities index change from the earlier month shown to the most recent month?<br>A) +13<br>B) +137<br>C) +261<br>D) +385 → **A) +13**
9. *range · numeric*: Across the six spokes, how many index points separate the highest value from the lowest in the most recent month shown? → **1,140 index points**
10. *ratio · numeric*: Based on the most recent month shown, the Energy index is how many times the Total excl. energy index? → **2.725 times**

</details>

---

### 14100017_6

`seaborn` · [code](../../artifacts/charts/14100017_6.py) · [questions and answer code](../../artifacts/qa/14100017_6.json)

A radar of the participation rate of men and women aged 55 and over in the ten provinces in the latest month, where the gender gap and the provincial ranking can both be read.

<img src="img/14100017_6.png" alt="14100017_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · numeric*: Ordering the ten provinces from highest to lowest on the Women+ polygon, what is the third-highest participation rate in the chart? → **31.4 percent**
2. *conditional · binary*: If the Women+ participation rate in Manitoba rose by 6 percentage points and the Men+ rate there stayed as shown, would the Women+ rate exceed the Men+ rate in that province? → **No**
3. *comparison · numeric*: By how many percentage points do the Men+ value for Ontario and the Women+ value for Quebec differ in the chart? → **13.6 percentage points**
4. *negated · binary*: True or false: in the chart, no province has a Women+ participation rate below 23 percent. → **True**
5. *range · multiple choice*: Looking only at the Men+ polygon, about how many percentage points separate the province with the highest participation rate from the one with the lowest?<br>A) 7<br>B) 10<br>C) 13<br>D) 16 → **B) 10**
6. *either or · categorical*: Is the gap in percentage points between the Men+ and Women+ participation rates larger in Alberta or Nova Scotia? → **Alberta**
7. *not applicable · categorical*: What is the unemployment rate of Women+ aged 55 and over in British Columbia in the chart? → **Not Applicable**
8. *comparison · multiple choice*: Compared with the Men+ participation rates of Manitoba and New Brunswick, where does the Men+ rate of Prince Edward Island lie in the chart?<br>A) Above both<br>B) Between them<br>C) Below both → **A) Above both**
9. *extreme of calculation · categorical*: Expressing each province's Women+ participation rate as a percentage of its Men+ rate, which province has the smallest such percentage in the chart? → **Saskatchewan**
10. *ratio · numeric*: Focusing on the Women+ polygon, the participation rate in Newfoundland and Labrador is what percentage of the rate in Saskatchewan? → **83.99 percent**

</details>

---

### 14100058_5

`plotly` · [code](../../artifacts/charts/14100058_5.py) · [questions and answer code](../../artifacts/qa/14100058_5.json)

For the latest month in Canada, five job-search methods are the spokes and unemployed men and women are the two polygons, so readers can ask which methods are most used and where the gender gap is widest or reversed.

<img src="img/14100058_5.png" alt="14100058_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *conditional · binary*: If the Women+ value for "Friends or relatives" were 9% higher than the chart shows, would it exceed the Men+ value on that spoke? → **No**
2. *either or · categorical*: On which spoke are the Men+ and Women+ points further apart in thousands of persons: "Looked at job ads" or "Employers directly"? → **Looked at job ads**
3. *comparison · numeric*: Focusing on the Women+ polygon, by how many thousands of persons do the values for "Looked at job ads" and "Placed or answered ads" differ (as an absolute difference)? → **186.2 thousands of persons**
4. *negated · binary*: True or false: apart from "Looked at job ads", no search method in the chart has a Men+ value above 398 thousand. → **True**
5. *either or · categorical*: Is the Men+ value for "Employers directly" closer to the highest Men+ value or the lowest Men+ value among the five spokes? → **the highest Men+ value**
6. *rank · multiple choice*: Counting from the most used, which search method ranks third among unemployed women (Women+) in the chart?<br>A) Looked at job ads<br>B) Public employment agency<br>C) Friends or relatives<br>D) Employers directly<br>E) Placed or answered ads → **D) Employers directly**
7. *ratio · numeric*: For Men+, the number on the "Public employment agency" spoke is what percentage of the number on the "Placed or answered ads" spoke? → **29.39 percent**
8. *range · numeric*: Across all five spokes of the Men+ polygon, what is the difference in thousands of persons between its most used and least used search methods? → **458.7 thousands of persons**
9. *extreme of calculation · multiple choice*: Dividing the Men+ value by the Women+ value on each spoke, which search method gives the highest ratio?<br>A) Looked at job ads<br>B) Public employment agency<br>C) Friends or relatives<br>D) Employers directly<br>E) Placed or answered ads → **B) Public employment agency**
10. *not applicable · categorical*: What is the number of unemployed men (Men+) who checked with a union as a search method in the chart? → **Not Applicable**

</details>

---

### 14100065_7

`plotly` · [code](../../artifacts/charts/14100065_7.py) · [questions and answer code](../../artifacts/qa/14100065_7.json)

Compares the median weekly wage of temporary employees across the ten provinces in the latest month with the same month five years earlier, so provincial levels, rankings and growth in the latest period are all worth asking about.

<img src="img/14100065_7.png" alt="14100065_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *conditional · binary*: If the wage in the lowest-paying province in the most recent month shown were &#36;249 higher, would it be above the third-highest provincial wage of that month? → **Yes**
2. *range · numeric*: What is the spread, in dollars per week, between the highest and lowest provincial wages on the polygon for the most recent month shown? → **259.1 dollars per week**
3. *extreme of calculation · categorical*: Comparing the two polygons spoke by spoke, which province had the largest dollar increase in its wage from the earlier month shown to the most recent month? → **British Columbia**
4. *either or · categorical*: Among the ten provinces in the most recent month shown, is Manitoba's wage closer to the highest value or the lowest value? → **the lowest value**
5. *rank · multiple choice*: Considering only the four provinces listed below, which one ranks second from the top by wage in the most recent month shown?<br>A) Newfoundland &amp; Labrador<br>B) Nova Scotia<br>C) New Brunswick<br>D) Quebec → **C) New Brunswick**
6. *trend · multiple choice*: By about how many dollars per week did Ontario's wage change from the earlier month shown to the most recent month?<br>A) +125<br>B) +165<br>C) +205<br>D) +245 → **A) +125**
7. *negated · numeric*: How many of the ten provinces did not have a wage above the simple average of all ten provinces' wages in the most recent month shown? → **7 provinces**
8. *not applicable · categorical*: What was the median weekly wage of permanent employees in Alberta in the most recent month shown? → **Not Applicable**
9. *ratio · numeric*: Focusing on the most recent month shown, British Columbia's wage is how many times Prince Edward Island's? → **0.8441 times**
10. *comparison · binary*: True or false: Saskatchewan's median weekly wage for temporary employees was higher than &#36;660 in the most recent month shown. → **True**

</details>

---

### 14100125_6

`seaborn` · [code](../../artifacts/charts/14100125_6.py) · [questions and answer code](../../artifacts/qa/14100125_6.json)

A radar of job losers in the previous year for men and women in five provinces of similar size, so the latest month invites questions on which province ranks highest and where the gender gap is widest.

<img src="img/14100125_6.png" alt="14100125_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *conditional · numeric*: Excluding the province with the highest Men+ value, what is the average Men+ value of the remaining four provinces in the chart, in thousands of persons? → **18.2 thousands of persons**
2. *rank · multiple choice*: Looking only at the Women+ polygon, approximately what is the second-highest value among the five provinces?<br>A) 15 thousand<br>B) 17 thousand<br>C) 19 thousand<br>D) 21 thousand → **A) 15 thousand**
3. *either or · categorical*: Is the gap between the Men+ and Women+ values wider in Manitoba or Newfoundland and Labrador? → **Newfoundland and Labrador**
4. *comparison · binary*: True or false: adding the Men+ and Women+ values together, Saskatchewan had more job losers than New Brunswick. → **False**
5. *negated · numeric*: Counting both polygons, how many of the ten plotted points are not above the average of all ten points? → **4 points**
6. *range · numeric*: Across the five provinces, how many thousand persons separate the highest Women+ value from the lowest Women+ value? → **6.1 thousands of persons**
7. *extreme of calculation · multiple choice*: Dividing each province's Women+ value by its Men+ value, which province has the highest result?<br>A) Nova Scotia<br>B) New Brunswick<br>C) Manitoba<br>D) Saskatchewan<br>E) Newfoundland and Labrador → **C) Manitoba**
8. *ratio · numeric*: On the New Brunswick spoke, the Men+ value is how many times the Women+ value? → **1.664 times**
9. *not applicable · categorical*: What was the Women+ number of job losers in Prince Edward Island, in thousands of persons? → **Not Applicable**
10. *conditional · binary*: If the province with the lowest Men+ value gained 3 thousand male job losers while the others stayed unchanged, would it overtake the province that has the highest Men+ value in the chart? → **No**

</details>

---

### 14100223_9

`seaborn` · [code](../../artifacts/charts/14100223_9.py) · [questions and answer code](../../artifacts/qa/14100223_9.json)

A radar of average weekly earnings in eight Canadian industries with one polygon each for Quebec, Ontario and Alberta at the latest month, so readers can see which province pays most in each industry and how the industries rank within a province.

<img src="img/14100223_9.png" alt="14100223_9" width="640">

<details>
<summary><b>Questions (8)</b></summary>

1. *conditional · binary*: If average weekly earnings in Quebec on the Construction spoke rose by &#36;170 and Alberta's stayed the same, would Quebec's earnings exceed Alberta's on that spoke? → **Yes**
2. *either or · categorical*: On the Wholesale trade spoke, is Ontario's value closer to that of Alberta or Quebec? → **Alberta**
3. *extreme of calculation · categorical*: Which industry has the smallest gap in average weekly earnings between its highest-paying and lowest-paying province in the chart? → **Manufacturing**
4. *not applicable · categorical*: What are British Columbia's average weekly earnings in Manufacturing in the chart? → **Not Applicable**
5. *range · multiple choice*: Across the eight industries on the Alberta polygon, how large is the spread between the highest and the lowest average weekly earnings?<br>A) &#36;603<br>B) &#36;693<br>C) &#36;783<br>D) &#36;873 → **C) &#36;783**
6. *rank · multiple choice*: Counting from the highest, where does Construction rank by average weekly earnings among the eight industries on the Ontario polygon?<br>A) First, second or third<br>B) Fourth<br>C) Fifth<br>D) Sixth or lower → **B) Fourth**
7. *negated · binary*: True or false: Ontario's average weekly earnings in Finance and insurance do not reach &#36;1,860 in the chart. → **False**
8. *ratio · numeric*: Based on the Alberta polygon, what are average weekly earnings in Health and social care as a percentage of those in Professional, scientific, tech.? → **59.1 percent**

</details>

---

### 18100205_6

`matplotlib` · [code](../../artifacts/charts/18100205_6.py) · [questions and answer code](../../artifacts/qa/18100205_6.json)

A radar of the house-only and land-only new housing price indexes in ten metropolitan areas at the latest month, so questions can ask which city leads on each component and where land has outpaced or lagged houses.

<img src="img/18100205_6.png" alt="18100205_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *comparison · binary*: True or false: in the chart, Winnipeg's house-only and land-only indexes differ by more than 50 index points. → **False**
2. *not applicable · categorical*: What is the land-only index for Edmonton in the chart? → **Not Applicable**
3. *either or · categorical*: Is Montréal's land-only index closer in value to its own house-only index or to Québec City's land-only index? → **Québec City's land-only index**
4. *extreme of calculation · categorical*: Which metropolitan area shows the widest gap, in either direction, between its house-only and land-only indexes? → **Winnipeg**
5. *extreme of calculation · multiple choice*: Suppose each metropolitan area's house-only and land-only indexes are averaged. About what is the highest such average among the areas shown?<br>A) 138<br>B) 145<br>C) 152<br>D) 159 → **C) 152**
6. *ratio · numeric*: The highest house-only index among the metropolitan areas shown is how many times the lowest house-only index? → **1.684 times**
7. *rank · multiple choice*: Focusing on only the four metropolitan areas listed below, which one has the second-highest house-only index?<br>A) Montréal<br>B) Windsor<br>C) Winnipeg<br>D) Calgary → **C) Winnipeg**
8. *range · numeric*: How many index points separate the highest and lowest land-only indexes across the metropolitan areas in the chart? → **31.9 index points**
9. *conditional · binary*: Considering only the metropolitan areas whose house-only index is higher than their land-only index, does the one with the highest house-only index also have the highest land-only index of that group? → **No**
10. *negated · numeric*: Compared with Ottawa (Ont. part), how many of the other nine metropolitan areas do not have a higher land-only index? → **9 metropolitan areas**

</details>

---

### 18100266_8

`plotly` · [code](../../artifacts/charts/18100266_8.py) · [questions and answer code](../../artifacts/qa/18100266_8.json)

A single-polygon radar of the latest producer price indexes for nine household and building products, so readers can judge levels, ranks and which products sit furthest from the base-period 100.

<img src="img/18100266_8.png" alt="18100266_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *comparison · binary*: True or false: the index for Cement, lime and gypsum shown in the chart is higher than 123. → **True**
2. *extreme of calculation · numeric*: Going around the circle, compute the absolute difference in index between each pair of neighbouring spokes. How many index points is the largest of these differences? → **67 index points**
3. *ratio · numeric*: Based on the index values in the chart, the value for Asphalt products is how many times the value for Clothing and footwear? → **1.266 times**
4. *rank · multiple choice*: Which of these is the index value of the product that ranks third from the top in the chart?<br>A) 144<br>B) 154<br>C) 164<br>D) 174 → **A) 144**
5. *comparison · multiple choice*: How does the index for Batteries and chargers compare with the indexes for Blinds and shades and for Clay, ceramics, refractories in the chart?<br>A) Above both<br>B) Between them<br>C) Below both → **B) Between them**
6. *negated · numeric*: How many of the nine products in the chart do not have an index above 140? → **6 products**
7. *either or · categorical*: Which product's index is closer to the index for Appliances in the chart: Carpets and textiles or Clay, ceramics, refractories? → **Clay, ceramics, refractories**
8. *not applicable · categorical*: What is the index value for Children's clothing in the chart? → **Not Applicable**
9. *conditional · binary*: Take whichever of Blinds and shades and Cleaning products and toiletries has the lower index in the chart. If that index rose by 19 points while the other stayed the same, would it exceed the other? → **No**
10. *range · numeric*: What is the spread, in index points, between the highest and the lowest index among the products in the chart? → **67 index points**

</details>
