# Chart gallery: Bar

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · **Bar (9)** · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every bar chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 14100017_2

`seaborn` · [code](../../artifacts/charts/14100017_2.py) · [questions and answer code](../../artifacts/qa/14100017_2.json)

This chart ranks Canada's unemployment rate across 11 detailed age groups in the latest month. Readers can see which groups have the highest and lowest rates and how wide the gap is between youth and prime-age workers.

<img src="img/14100017_2.png" alt="14100017_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *conditional · binary*: If the unemployment rate of the 15–19 age group fell by 7 percentage points from the level shown in the chart, would it be lower than the rate shown for the 20–24 age group? → **No**
2. *rank · multiple choice*: Which of these is closest to the unemployment rate of the third-tallest bar in the chart?<br>A) 4%<br>B) 6%<br>C) 8%<br>D) 10% → **B) 6%**
3. *not applicable · categorical*: What is the unemployment rate of women aged 25–29 in the chart? → **Not Applicable**
4. *either or · categorical*: Is the unemployment rate of the 20–24 age group closer to that of the 15–19 group or the 25–29 group? → **the 25–29 group**
5. *extreme of calculation · categorical*: Taking the simple average of all the bars in the chart, which age group's unemployment rate lies nearest to that average? → **25–29**
6. *comparison · binary*: True or false: in the chart, the unemployment rate for ages 15–19 is higher than the rates for ages 20–24 and 25–29 added together. → **True**
7. *ratio · numeric*: How many times as high is the unemployment rate of the 20–24 age group as that of the 55–59 age group? → **1.885 times**
8. *negated · numeric*: How many of the age groups shown do not reach even half of the unemployment rate of the 20–24 group? → **5 age groups**
9. *range · multiple choice*: About how many percentage points separate the highest and lowest unemployment rates in the chart?<br>A) 14<br>B) 16<br>C) 18<br>D) 20 → **A) 14**
10. *extreme of calculation · numeric*: For each pair of side-by-side bars in the chart, divide the taller bar's rate by the shorter one's. What is the largest ratio obtained? → **1.837 times**

</details>

---

### 14100058_2

`matplotlib` · [code](../../artifacts/charts/14100058_2.py) · [questions and answer code](../../artifacts/qa/14100058_2.json)

This ranks the ten provinces by total unemployed persons aged 15 and over in the latest month, with Ontario highlighted, so questions about rank and gaps between provinces are easy to answer.

<img src="img/14100058_2.png" alt="14100058_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *not applicable · categorical*: What is the number of unemployed persons on temporary layoff in Alberta in the chart? → **Not Applicable**
2. *rank · multiple choice*: Of the five provinces listed below, which one has the second-highest number of unemployed persons in the chart?<br>A) Nova Scotia<br>B) Manitoba<br>C) New Brunswick<br>D) Saskatchewan<br>E) Newfoundland and Labrador → **B) Manitoba**
3. *range · numeric*: Across all the provinces in the chart, how many thousand persons separate the highest unemployment count from the lowest? → **582.3 thousands of persons**
4. *conditional · binary*: If the number of unemployed persons in Alberta rose by 40% while Quebec's stayed as shown in the chart, would Alberta's number exceed Quebec's? → **Yes**
5. *comparison · binary*: True or false: British Columbia has more than 205 thousand unemployed persons in the chart. → **False**
6. *ratio · numeric*: Ontario's number of unemployed persons is how many times as large as Quebec's in the chart? → **2.531 times**
7. *either or · categorical*: Based on the chart, which has more unemployed persons: "Ontario alone" or "Quebec, Alberta and British Columbia combined"? → **Quebec, Alberta and British Columbia combined**
8. *negated · numeric*: How many of the provinces in the chart do not reach one-fifth of Alberta's number of unemployed persons? → **6 provinces**
9. *ratio · multiple choice*: Taking the ten provinces in the chart together, about what percentage of all their unemployed persons are in Ontario?<br>A) 34%<br>B) 39%<br>C) 44%<br>D) 49% → **C) 44%**
10. *extreme of calculation · categorical*: Which province's number of unemployed persons is closest to the average of the ten provinces in the chart? → **British Columbia**

</details>

---

### 14100065_1

`seaborn` · [code](../../artifacts/charts/14100065_1.py) · [questions and answer code](../../artifacts/qa/14100065_1.json)

Ranks the ten provinces by median hourly wage in the latest month, so the order and the gaps between provinces are worth asking about.

<img src="img/14100065_1.png" alt="14100065_1" width="640">

<details>
<summary><b>Questions (9)</b></summary>

1. *either or · categorical*: Is the gap between the highest and third-highest bars in the chart larger or smaller than the gap between the third-lowest and lowest bars? → **larger**
2. *negated · binary*: True or false: no province in the chart has a median hourly wage below &#36;27. → **True**
3. *conditional · binary*: If Quebec's median hourly wage fell by &#36;2 from the level in the chart, would it still be above Nova Scotia's? → **Yes**
4. *rank · numeric*: How many of the provinces shown have a higher median hourly wage than Saskatchewan? → **4 provinces**
5. *negated · numeric*: Taking the longest bar as the benchmark, how many provinces in the chart did not reach 90% of its median hourly wage? → **6 provinces**
6. *ratio · multiple choice*: Compared with Prince Edward Island, by about what percentage is British Columbia's median hourly wage higher in the chart?<br>A) 5%<br>B) 9%<br>C) 13%<br>D) 17% → **D) 17%**
7. *range · numeric*: Across the ten provinces shown, how many dollars per hour separate the highest median wage from the lowest? → **6.03 dollars per hour**
8. *not applicable · categorical*: What is the median hourly wage of union-covered employees in Ontario in the month shown? → **Not Applicable**
9. *extreme of calculation · categorical*: Moving down the chart from the top bar, which province's median hourly wage shows the largest drop from the bar directly above it? → **Saskatchewan**

</details>

---

### 14100125_4

`plotly` · [code](../../artifacts/charts/14100125_4.py) · [questions and answer code](../../artifacts/qa/14100125_4.json)

Detailed reasons for leaving their last job among unemployed Canadians in the latest month, sorted by size. This makes the ranking of layoffs, quits and never-worked groups easy to read and compare.

<img src="img/14100125_4.png" alt="14100125_4" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: How many times as many unemployed persons are shown for "Not worked in last year" as for "Other reasons" in the chart? → **11.14 times**
2. *conditional · binary*: If the number for the second-longest bar increased by 5% while the other bars stayed the same, would it exceed the longest bar in the chart? → **No**
3. *range · multiple choice*: Across all the reasons shown, what is the difference in thousands of persons between the longest and the shortest bar?<br>A) 310<br>B) 360<br>C) 410<br>D) 460 → **D) 460**
4. *either or · categorical*: Is the gap between the longest and second-longest bars larger or smaller than the gap between the second-longest and third-longest bars? → **smaller**
5. *comparison · numeric*: Comparing the "Permanent layoff" and "Never worked" bars, by how many thousands of persons do they differ in absolute terms? → **236.9 thousands of persons**
6. *not applicable · categorical*: What was the number of unemployed women who left their last job because they were dissatisfied, in the month shown in the chart? → **Not Applicable**
7. *extreme of calculation · categorical*: Based on the average across all ten reasons in the chart, which reason has a value closest to that average? → **Dissatisfied**
8. *ratio · numeric*: Taking all ten bars together as the total, what percentage of the unemployed persons shown fall under the two layoff categories combined? → **37.27 percent**
9. *negated · binary*: True or false: apart from the two longest bars, no reason in the chart exceeds 259 thousand persons. → **True**
10. *rank · multiple choice*: Among the five reasons listed below, which one has the second-highest number of unemployed persons in the chart?<br>A) Personal or family reasons<br>B) Going to school<br>C) Dissatisfied<br>D) Temporary layoff<br>E) Other reasons → **B) Going to school**

</details>

---

### 18100001_3

`plotly` · [code](../../artifacts/charts/18100001_3.py) · [questions and answer code](../../artifacts/qa/18100001_3.json)

Premium gasoline prices across twelve cities in the latest month, sorted so the ranking from cheapest to most expensive city is immediate.

<img src="img/18100001_3.png" alt="18100001_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · multiple choice*: In the chart, the price in Vancouver (BC) is about what percentage of the price in Winnipeg (MB)?<br>A) 99%<br>B) 105%<br>C) 111%<br>D) 117% → **D) 117%**
2. *range · numeric*: How many cents per litre separate the most expensive city from the cheapest city in the chart? → **50.4 cents per litre**
3. *not applicable · categorical*: What is the average retail price of premium gasoline in Victoria (BC) in the month shown? → **Not Applicable**
4. *rank · numeric*: Counting from the most expensive city (position 1) down to the cheapest, what position does Regina (SK) hold among the cities in the chart? → **8 cities**
5. *either or · categorical*: Looking at both ends of the chart, is the price gap between the two most expensive cities larger or smaller than the gap between the two cheapest cities? → **larger**
6. *not applicable · categorical*: What was the average retail price of diesel fuel at self-service stations in Toronto (ON) in the month shown? → **Not Applicable**
7. *conditional · binary*: If the price in the cheapest city rose by 39 cents per litre while all other prices stayed the same, would it be higher than the price in the city that ranks fifth from the top of the chart? → **Yes**
8. *comparison · binary*: True or false: the price in Halifax (NS) is higher than the average of the prices in Calgary (AB) and Saint John (NB). → **True**
9. *extreme of calculation · multiple choice*: Based on the average price of all the cities in the chart, which of these cities has a price closest to that average?<br>A) Winnipeg (MB)<br>B) Halifax (NS)<br>C) Ottawa (ON part)<br>D) Calgary (AB) → **B) Halifax (NS)**
10. *negated · numeric*: How many of the cities in the chart do not have a price above the midpoint between the highest and lowest prices shown? → **6 cities**

</details>

---

### 18100004_4

`seaborn` · [code](../../artifacts/charts/18100004_4.py) · [questions and answer code](../../artifacts/qa/18100004_4.json)

Lollipop chart of the shelter price index across the ten provinces and Canada in the latest month, so readers can rank provinces and compare each with the national level.

<img src="img/18100004_4.png" alt="18100004_4" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *range · numeric*: Focusing on Nfld. &amp; Labrador, P.E.I., Nova Scotia and New Brunswick, how many index points separate the highest of these four from the lowest in the chart? → **26.9 index points**
2. *rank · multiple choice*: Leaving CANADA out of the ordering, about what is the index value of the province with the third-lowest shelter price index in the chart?<br>A) 184<br>B) 190<br>C) 196<br>D) 202 → **B) 190**
3. *ratio · numeric*: Measuring each province's shelter price increase as the number of points its index stands above the base of 100, how many times as large is the increase in the top province as in the bottom province in the chart? → **1.908 times**
4. *negated · numeric*: How many of the ten provinces in the chart do not have a shelter price index above the CANADA level? → **4 provinces**
5. *negated · binary*: True or false: neither P.E.I. nor New Brunswick has a shelter price index above 183 in the chart. → **False**
6. *conditional · binary*: If the index of the lowest-ranked province in the chart rose by 29 points while everything else stayed the same, would it exceed the CANADA index? → **Yes**
7. *extreme of calculation · categorical*: Which province's shelter price index has the smallest gap, in either direction, to the CANADA index in the chart? → **P.E.I.**
8. *either or · categorical*: In the chart, is Saskatchewan's shelter price index closer to that of Manitoba or British Columbia? → **Manitoba**
9. *comparison · multiple choice*: Based on the chart, what is Ontario's shelter price index minus Quebec's, in index points?<br>A) +2<br>B) +8<br>C) +14<br>D) +20 → **A) +2**
10. *not applicable · categorical*: What is the rented accommodation price index for Nova Scotia in the chart? → **Not Applicable**

</details>

---

### 18100205_2

`matplotlib` · [code](../../artifacts/charts/18100205_2.py) · [questions and answer code](../../artifacts/qa/18100205_2.json)

A lollipop chart of the total index in 12 metropolitan areas outside Ontario at the latest month, with stems drawn from the 2016 base of 100. Questions can ask which cities rank highest and lowest and how far each one sits above or below the base.

<img src="img/18100205_2.png" alt="18100205_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *comparison · binary*: True or false: the average of the Halifax and Winnipeg index values in the chart is above 141. → **False**
2. *negated · numeric*: How many of the metropolitan areas shown do not reach the average index of all the areas in the chart? → **7 metropolitan areas**
3. *ratio · numeric*: Measured from the dashed base line at 100, how many times as far to the right is the highest area's marker as the fourth-highest area's marker? → **2.024 times**
4. *negated · binary*: Is it true that neither Vancouver nor Victoria has a higher index than Halifax in the chart? → **Yes**
5. *conditional · multiple choice*: Excluding the areas with the single highest and single lowest index, what is the average index of the remaining areas in the chart?<br>A) 114<br>B) 119<br>C) 124<br>D) 129 → **C) 124**
6. *either or · categorical*: Is the gap between the two highest index values in the chart larger or smaller than the gap between the two lowest? → **larger**
7. *extreme of calculation · categorical*: Based on the average index of all the areas shown, which metropolitan area's index lies closest to that average? → **Halifax**
8. *range · numeric*: Focusing on Winnipeg, Regina, Saskatoon, Calgary and Edmonton, how many index points separate the highest from the lowest of these five areas in the chart? → **43.9 index points**
9. *not applicable · categorical*: What is the land-only price index for Calgary in the chart? → **Not Applicable**
10. *rank · multiple choice*: Of the four areas listed below, which has the second-highest index in the chart?<br>A) Québec<br>B) Halifax<br>C) Vancouver<br>D) Saint John/Fred./Moncton → **B) Halifax**

</details>

---

### 23100079_4

`plotly` · [code](../../artifacts/charts/23100079_4.py) · [questions and answer code](../../artifacts/qa/23100079_4.json)

Horizontal bars comparing available seat-kilometres with passenger-kilometres flown in the latest month, so readers can judge how much offered capacity was filled.

<img src="img/23100079_4.png" alt="23100079_4" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · multiple choice*: Which of these is closest to the value of the bar that ranks second in length in the chart?<br>A) 17.4 billion kilometres<br>B) 18.6 billion kilometres<br>C) 19.8 billion kilometres<br>D) 21.0 billion kilometres → **D) 21.0 billion kilometres**
2. *negated · binary*: True or false: in the chart, Passenger-km (seats filled) did not exceed 83% of Available seat-km. → **False**
3. *either or · categorical*: Measured against the length of the Available seat-km bar, is the gap between the two bars more than one-sixth or less than one-sixth of it? → **less than one-sixth**
4. *negated · multiple choice*: Which of the bars in the chart do not reach 20.0 billion kilometres?<br>A) Only Available seat-km<br>B) Only Passenger-km (seats filled)<br>C) Both bars<br>D) Neither bar → **D) Neither bar**
5. *conditional · numeric*: If Available seat-km were 10% higher than shown and Passenger-km (seats filled) stayed the same, what would the two bars add up to, in billions of kilometres? → **48.03 billions of kilometres**
6. *range · numeric*: How far apart, in billions of kilometres, are the longest and shortest bars in the chart? → **3.54 billions of kilometres**
7. *not applicable · categorical*: What was the number of hours flown by major Canadian airlines in the month shown? → **Not Applicable**
8. *comparison · binary*: Did Available seat-km come to more than 23.6 billion kilometres in the month shown? → **Yes**
9. *extreme of calculation · categorical*: Taking each bar's distance from 22.1 billion kilometres, which measure has the smallest distance? → **Passenger-km (seats filled)**
10. *ratio · numeric*: Based on the two bars, what percentage of Available seat-km was left over once Passenger-km (seats filled) is subtracted? → **14.41 percent**

</details>

---

### 36100639_2

`altair` · [code](../../artifacts/charts/36100639_2.py) · [questions and answer code](../../artifacts/qa/36100639_2.json)

Ranking of six consumer-credit categories (HELOCs, other lines of credit, credit cards, auto loans and so on) at the latest month, sorted by size, for questions about which is largest and by how much.

<img src="img/36100639_2.png" alt="36100639_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *range · numeric*: How many billions of dollars separate the longest bar from the shortest bar in the chart? → **147.5 billions of dollars**
2. *negated · binary*: True or false: apart from the category with the longest bar, no category in the chart exceeds &#36;108 billion. → **False**
3. *either or · categorical*: Is the gap between the longest and second-longest bars larger or smaller than the gap between the second-longest and third-longest bars? → **larger**
4. *extreme of calculation · categorical*: Based on the average of the six categories shown, which category's amount lies closest to that average? → **Auto loans (banks)**
5. *ratio · numeric*: Taking all six bars together, what percentage of their combined amount is accounted for by "Credit cards (banks)"? → **20.25 percent**
6. *not applicable · categorical*: What is the amount of household credit outstanding for non-residential mortgages in the chart? → **Not Applicable**
7. *rank · multiple choice*: Counting down from the top of the chart, about how large is the third-longest bar?<br>A) &#36;99 billion<br>B) &#36;110 billion<br>C) &#36;121 billion<br>D) &#36;132 billion → **B) &#36;110 billion**
8. *conditional · binary*: If the category with the fourth-longest bar grew by 20% while the others stayed the same, would it overtake the category with the third-longest bar? → **No**
9. *comparison · multiple choice*: How does the amount for "Auto loans (banks)" compare with the amounts for "Credit cards (banks)" and "Lines of credit excl. HELOC (banks)"?<br>A) Above both<br>B) Between them<br>C) Below both → **B) Between them**
10. *comparison · numeric*: Focusing on "Other personal loans (banks)" and "Unincorporated business (banks)", what is the absolute difference between their amounts, in billions of dollars? → **24.45 billions of dollars**

</details>
