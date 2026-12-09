# Chart gallery: Scatter

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · **Scatter (6)** · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every scatter chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 14100017_3

`altair` · [code](../../artifacts/charts/14100017_3.py) · [questions and answer code](../../artifacts/qa/14100017_3.json)

This scatter plots participation rate against unemployment rate for each province, with Canada highlighted, in the latest month. Readers can compare where each province sits on both measures relative to the national point.

<img src="img/14100017_3.png" alt="14100017_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · numeric*: How many of the ten provinces shown did not have an unemployment rate within 1 percentage point (inclusive) of Canada's? → **4 provinces**
2. *rank · multiple choice*: Leaving the Canada point aside, what is the third-highest provincial unemployment rate in the chart?<br>A) 6.2%<br>B) 6.7%<br>C) 7.2%<br>D) 7.7% → **B) 6.7%**
3. *not applicable · categorical*: What was the unemployment rate among women in Man. in the month shown? → **Not Applicable**
4. *ratio · numeric*: The unemployment rate of N.S. is how many times that of Que. in the chart? → **1.122 times**
5. *either or · categorical*: Compared with the simple average of the ten provinces' unemployment rates, is the Canada point's unemployment rate above the average or below the average? → **below the average**
6. *rank · numeric*: Looking only at the horizontal axis, how many provinces rank ahead of P.E.I. with a higher participation rate? → **2 provinces**
7. *conditional · binary*: Considering only the provinces whose participation rate is above Canada's, do more than half of them have an unemployment rate below Canada's? → **No**
8. *comparison · binary*: True or false: the participation rate of Alta. exceeds that of N.L. by more than 10 percentage points in the chart. → **True**
9. *range · numeric*: What is the spread, in percentage points, between the highest and the lowest provincial unemployment rates shown? → **4.9 percentage points**
10. *extreme of calculation · multiple choice*: If each province's unemployment rate is divided by its participation rate, which of these provinces has the largest result?<br>A) Ont.<br>B) Alta.<br>C) N.B.<br>D) P.E.I. → **D) P.E.I.**

</details>

---

### 14100021_1

`plotly` · [code](../../artifacts/charts/14100021_1.py) · [questions and answer code](../../artifacts/qa/14100021_1.json)

Each province's youth students (15 to 24) placed by participation rate against unemployment rate in the latest school month, so readers can rank provinces and compare them with the Canada point.

<img src="img/14100021_1.png" alt="14100021_1" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · categorical*: Which province has the third-highest participation rate in the chart, leaving the Canada point out of the ranking? → **NS**
2. *ratio · numeric*: How many times as high is the unemployment rate of NL as that of QC in the chart? → **1.461 times**
3. *negated · binary*: Is it true that neither BC nor MB has an unemployment rate above that of the Canada point? → **Yes**
4. *not applicable · categorical*: What is the unemployment rate of full-time students aged 15 to 24 in ON in the month shown? → **Not Applicable**
5. *conditional · numeric*: Considering only the provinces whose participation rate is higher than that of the Canada point, what is the simple average of their unemployment rates? → **10.63 percent**
6. *comparison · numeric*: By how many percentage points do the participation rates of SK and NB differ in the chart? → **2.4 percentage points**
7. *either or · categorical*: Focusing on unemployment, is the rate at the Canada point closer to the highest provincial rate or the lowest provincial rate? → **the highest provincial rate**
8. *range · multiple choice*: Across the provinces in the chart, about how many percentage points separate the highest participation rate from the lowest?<br>A) 12<br>B) 14<br>C) 18<br>D) 20 → **D) 20**
9. *extreme of calculation · multiple choice*: Dividing each point's unemployment rate by its participation rate, which of these provinces has the largest result?<br>A) ON<br>B) AB<br>C) NL<br>D) PE<br>E) NS → **B) AB**
10. *conditional · binary*: If the unemployment rate of the province with the lowest rate in the chart rose by 8 percentage points, would it be higher than the rate shown for Canada? → **Yes**

</details>

---

### 14100125_2

`seaborn` · [code](../../artifacts/charts/14100125_2.py) · [questions and answer code](../../artifacts/qa/14100125_2.json)

Scatter of permanent layoffs against job leavers for the ten provinces at the latest period, inviting questions on which provinces rank highest on each measure and where layoffs outnumber leavers.

<img src="img/14100125_2.png" alt="14100125_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · categorical*: Which province has the most permanent layoffs relative to its number of job leavers in the chart? → **PE**
2. *conditional · binary*: If permanent layoffs rose by 17% in whichever of MB and SK has fewer of them, and the other province stayed the same, would that province then have the larger number of the two? → **No**
3. *rank · multiple choice*: Considering only the five provinces listed below, which one has the second-highest number of job leavers in the chart?<br>A) NL<br>B) NS<br>C) NB<br>D) MB<br>E) SK → **D) MB**
4. *rank · numeric*: Ordering the provinces from most to fewest permanent layoffs, how many thousands of persons were permanently laid off in the province that comes fourth? → **114.1 thousands of persons**
5. *range · multiple choice*: Leaving out ON, about how far apart are the highest and lowest numbers of job leavers among the other provinces in the chart?<br>A) 223 thousand<br>B) 250 thousand<br>C) 277 thousand<br>D) 304 thousand → **A) 223 thousand**
6. *not applicable · categorical*: What was the number of temporary layoffs in ON, in thousands of persons, for the month the chart covers? → **Not Applicable**
7. *negated · numeric*: In how many of the provinces shown did the number of permanent layoffs not reach half the number of job leavers? → **0 provinces**
8. *ratio · numeric*: Based on the chart, QC's number of job leavers is how many times that of BC? → **1.408 times**
9. *comparison · binary*: True or false: AB and SK together have more permanent layoffs than BC and MB together in the chart. → **False**
10. *either or · categorical*: Compared with QC, is ON ahead by a larger multiple in permanent layoffs or job leavers? → **permanent layoffs**

</details>

---

### 14100223_2

`altair` · [code](../../artifacts/charts/14100223_2.py) · [questions and answer code](../../artifacts/qa/14100223_2.json)

A scatter of the ten provinces at the latest month, plotting payroll employment against average weekly earnings for the industrial aggregate, so readers can rank provinces and compare their size with their pay.

<img src="img/14100223_2.png" alt="14100223_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *conditional · binary*: If average weekly earnings in QC rose by &#36;140 while every other province stayed as shown in the chart, would QC have the highest earnings of all the provinces? → **Yes**
2. *ratio · numeric*: Reading the employment axis, AB has how many times as many employees as MB? → **3.42 times**
3. *extreme of calculation · categorical*: Which province's average weekly earnings are closest to the simple (unweighted) average of the earnings of all ten provinces shown? → **SK**
4. *range · numeric*: Focusing on the four provinces with the most employees, how many dollars separate the highest and lowest average weekly earnings among them? → **107.4 dollars**
5. *comparison · binary*: True or false: in the chart, average weekly earnings in BC exceed those in MB by more than &#36;124. → **True**
6. *extreme of calculation · multiple choice*: Suppose the ten provinces are lined up from lowest to highest average weekly earnings. What is the largest gap in earnings between two neighbouring provinces in that line-up?<br>A) &#36;14<br>B) &#36;28<br>C) &#36;42<br>D) &#36;56 → **D) &#36;56**
7. *either or · categorical*: Is the earnings gap between the two highest-paid provinces larger or smaller than the earnings gap between the two lowest-paid provinces? → **larger**
8. *rank · multiple choice*: Counting from the highest, where does NL rank in average weekly earnings among the provinces shown?<br>A) Third or higher<br>B) Fourth<br>C) Fifth<br>D) Sixth or lower → **D) Sixth or lower**
9. *not applicable · categorical*: What are the average weekly earnings of employees in Nunavut in the chart? → **Not Applicable**
10. *negated · numeric*: How many of the provinces shown do not reach the midpoint between the highest and the lowest average weekly earnings in the chart? → **6 provinces**

</details>

---

### 18100205_4

`altair` · [code](../../artifacts/charts/18100205_4.py) · [questions and answer code](../../artifacts/qa/18100205_4.json)

A scatter plot of the house-only index against the land-only index for the ten provinces at the latest month. Questions can ask which province leads on each component and whether land or house costs have risen more there.

<img src="img/18100205_4.png" alt="18100205_4" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: How many times as large is the highest land only index in the chart as the lowest land only index? → **1.277 times**
2. *rank · multiple choice*: Ranking the provinces in the chart from highest to lowest, what is the second-highest house only index, approximately?<br>A) 146<br>B) 150<br>C) 154<br>D) 158 → **D) 158**
3. *not applicable · categorical*: What is the total (house and land) index for ON in the chart? → **Not Applicable**
4. *extreme of calculation · multiple choice*: Among the following provinces, which one has the largest absolute gap between its house only index and its land only index in the chart?<br>A) NS<br>B) QC<br>C) MB<br>D) ON<br>E) BC → **C) MB**
5. *negated · binary*: True or false: fewer than 9 of the provinces in the chart have a land only index that does not exceed their house only index. → **True**
6. *either or · categorical*: On the house only index, is the gap between the two highest provinces larger or smaller than the gap between the two lowest provinces in the chart? → **smaller**
7. *either or · categorical*: Focusing on the land only index, is NS closer to the highest or closer to the lowest value among the provinces shown? → **closer to the lowest**
8. *range · numeric*: How many index points separate the rightmost and leftmost provinces on the house only axis? → **55 index points**
9. *conditional · numeric*: Considering only the provinces whose house only index is above the average house only index of all the provinces shown, what is their average land only index? → **116.4 index, December 2016=100**
10. *comparison · binary*: Is the house only index of ON higher than that of AB in the chart? → **No**

</details>

---

### 18100245_3

`seaborn` · [code](../../artifacts/charts/18100245_3.py) · [questions and answer code](../../artifacts/qa/18100245_3.json)

A scatter of milk (4 L) against egg prices for Canada and nine provinces in the latest month, showing which provinces are dear or cheap on both staples and how they compare with the national average.

<img src="img/18100245_3.png" alt="18100245_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *comparison · binary*: True or false: 4 litres of milk cost more than &#36;6.49 in BC in the chart. → **False**
2. *extreme of calculation · multiple choice*: Dividing the price of a dozen eggs by the price of 4 litres of milk for each place, which of these provinces has the highest result?<br>A) PE<br>B) QC<br>C) MB<br>D) BC → **D) BC**
3. *range · numeric*: Across the provinces shown, leaving the Canada marker aside, how many dollars separate the highest and lowest prices for 4 litres of milk? → **3.02 dollars**
4. *not applicable · categorical*: What is the average price of 2 litres of milk in MB in the chart? → **Not Applicable**
5. *not applicable · categorical*: What did a dozen eggs cost on average in Newfoundland and Labrador in the month shown? → **Not Applicable**
6. *rank · multiple choice*: Among the provinces shown (not counting Canada), what is the third-highest price for a dozen eggs?<br>A) &#36;5.37<br>B) &#36;5.63<br>C) &#36;5.89<br>D) &#36;6.15 → **A) &#36;5.37**
7. *either or · categorical*: Comparing ON with QC, is the gap between their prices, in dollars, larger for milk or for eggs? → **milk**
8. *ratio · numeric*: In NS, the price of a dozen eggs equals what percentage of the price of 4 litres of milk? → **74.93 percent**
9. *conditional · numeric*: Considering only the provinces where milk is more expensive than the Canada marker indicates, what is the simple average of their prices for a dozen eggs? → **5.032 dollars**
10. *negated · binary*: Is it true that fewer than 2 of the provinces shown have a price for a dozen eggs that does not exceed Canada's? → **Yes**

</details>
