# Chart gallery: Rose

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · **Rose (8)** · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every rose chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 14100125_8

`plotly` · [code](../../artifacts/charts/14100125_8.py) · [questions and answer code](../../artifacts/qa/14100125_8.json)

A rose of job leavers by gender in five smaller provinces in the latest month, so readers can rank the provinces and compare the gap between men and women in each.

<img src="img/14100125_8.png" alt="14100125_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: What percentage of all Women+ job leavers across the five provinces in the chart are in Manitoba? → **21.99 percent**
2. *negated · numeric*: Looking at all ten wedges in the chart, how many do not reach half the value of the longest wedge? → **2 wedges**
3. *range · numeric*: Focusing on the Men+ wedges only, how many thousand persons separate the province with the most job leavers from the province with the fewest? → **9.4 thousands of persons**
4. *not applicable · categorical*: What is the number of Women+ job leavers in Prince Edward Island in the chart? → **Not Applicable**
5. *conditional · binary*: If the number of Women+ job leavers in Nova Scotia became 1.41 times what the chart shows, would it exceed the number of Men+ job leavers shown for Manitoba? → **Yes**
6. *either or · categorical*: Adding together Newfoundland and Labrador, Nova Scotia and New Brunswick, which group has more job leavers in the chart: Men+ or Women+? → **Women+**
7. *comparison · binary*: Is the Women+ value for Saskatchewan above the average Women+ value of the five provinces in the chart? → **Yes**
8. *extreme of calculation · multiple choice*: In which province is the Women+ value largest relative to the Men+ value (the highest ratio of Women+ to Men+)?<br>A) Newfoundland and Labrador<br>B) Nova Scotia<br>C) New Brunswick<br>D) Manitoba<br>E) Saskatchewan → **E) Saskatchewan**
9. *rank · categorical*: With the Men+ and Women+ wedges of each province added together, which province ranks third from the highest in job leavers? → **New Brunswick**
10. *comparison · multiple choice*: Based on the sum of its two wedges, about how many more job leavers does the province with the highest total have than the province with the lowest total?<br>A) 19k<br>B) 22k<br>C) 25k<br>D) 28k → **B) 22k**

</details>

---

### 16100011_6

`plotly` · [code](../../artifacts/charts/16100011_6.py) · [questions and answer code](../../artifacts/qa/16100011_6.json)

A rose of Toronto's latest-month manufacturing sales in eight industries, so questions can rank the industries and compare their sizes in the latest month.

<img src="img/16100011_6.png" alt="16100011_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: Which industry had the higher sales in the chart: Plastics and rubber or Primary metal? → **Plastics and rubber**
2. *ratio · numeric*: What percentage of the combined sales of the eight industries shown comes from Transportation equipment? → **26.94 percent**
3. *not applicable · categorical*: What were Toronto's sales of petroleum and coal products in the month shown in the chart? → **Not Applicable**
4. *comparison · binary*: True or false: sales in the Chemicals industry were above 1,411 million dollars in the month shown. → **False**
5. *rank · multiple choice*: Counting from the highest sales, where does Machinery rank among the eight industries in the chart?<br>A) First or second<br>B) Third or fourth<br>C) Fifth or sixth<br>D) Seventh or eighth → **C) Fifth or sixth**
6. *comparison · numeric*: Based on the rings, how large is the difference in sales between the Food and Chemicals industries? → **1,096 millions of dollars**
7. *extreme of calculation · categorical*: Of the eight industries in the chart, which one has sales closest to the average of all eight? → **Chemicals**
8. *conditional · binary*: If Machinery and Fabricated metal were merged into a single industry, would its sales exceed those of every other industry in the chart? → **No**
9. *range · multiple choice*: Focusing on the longest and shortest wedges, what is the range of sales across the industries shown?<br>A) 2,450 million dollars<br>B) 2,740 million dollars<br>C) 3,030 million dollars<br>D) 3,320 million dollars → **A) 2,450 million dollars**
10. *negated · numeric*: How many of the industries in the chart did not reach half the sales of the largest industry? → **6 industries**

</details>

---

### 20100056_5

`altair` · [code](../../artifacts/charts/20100056_5.py) · [questions and answer code](../../artifacts/qa/20100056_5.json)

A rose of Canada's unadjusted building material and garden store sales over the last 12 months, with the latest month in strong orange, so readers can judge its level and rank against the seasonal peak and trough.

<img src="img/20100056_5.png" alt="20100056_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · categorical*: Which of the earlier months shown has sales that differ the most, in absolute terms, from those of the most recent month shown? → **2026-02**
2. *either or · categorical*: Compared with the average monthly sales of the first three months shown, was the average of the three months ending with the most recent one higher or lower? → **higher**
3. *ratio · numeric*: Sales in the most recent month shown are how many times those in the first month shown? → **1.018 times**
4. *range · numeric*: Focusing on the last 6 months shown, up to and including the most recent one, how many billions of dollars separate the highest and lowest monthly sales? → **1.301 billions of dollars**
5. *trend · multiple choice*: By about how many billions of dollars did sales change from the previous month shown to the most recent month?<br>A) -1.2<br>B) -0.8<br>C) -0.4<br>D) +0.0 → **D) +0.0**
6. *trend · numeric*: Going clockwise from the first month shown to the most recent one, how many months had higher sales than the month immediately before? → **3 months**
7. *not applicable · categorical*: What was the value of e-commerce sales by building material and garden stores in Canada in the most recent month shown? → **Not Applicable**
8. *rank · multiple choice*: Counting from the highest sales, where does the most recent month rank among all the months shown?<br>A) 1st to 3rd<br>B) 4th to 6th<br>C) 7th to 9th<br>D) 10th or lower → **B) 4th to 6th**
9. *conditional · binary*: If sales in the most recent month shown had been 102% of their actual level, would they have exceeded the average of the other months shown? → **Yes**
10. *comparison · binary*: True or false: building material and garden store sales were above &#36;3.7 billion in the most recent month shown. → **True**

</details>

---

### 20100085_5

`matplotlib` · [code](../../artifacts/charts/20100085_5.py) · [questions and answer code](../../artifacts/qa/20100085_5.json)

A rose of Quebec's new motor vehicle unit sales over the last 12 months, with the latest month highlighted so it can be ranked and compared against the strong seasonal cycle.

<img src="img/20100085_5.png" alt="20100085_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: Is the most recent month's sales figure closer to the highest value or to the lowest value among the 12 months shown? → **the highest value**
2. *not applicable · categorical*: What was the number of zero-emission vehicles sold in Quebec in the most recent month shown? → **Not Applicable**
3. *range · numeric*: Focusing on the last 6 months shown, up to and including the most recent one, how many vehicles separate the highest month from the lowest? → **3,282 vehicles**
4. *comparison · binary*: True or false: sales in the most recent month and the month before it add up to more than 91,000 vehicles. → **False**
5. *extreme of calculation · categorical*: Following the wedges from the first month shown to the most recent one, which month had the largest increase in the number of vehicles sold over the month just before it? → **2026-03**
6. *negated · binary*: True or false: the most recent month's sales did not reach 90% of the sales in the highest month shown. → **False**
7. *trend · multiple choice*: By about how many vehicles did monthly sales change between the first month shown and the most recent month?<br>A) +3,000<br>B) +7,000<br>C) +11,000<br>D) +15,000 → **A) +3,000**
8. *conditional · numeric*: If the single highest month is excluded from the last 6 months shown (the window ending at the most recent month), what is the average monthly sales figure of the remaining five months? → **4.268e+04 vehicles**
9. *rank · multiple choice*: Counting from the highest, where does the most recent month rank by sales among the 12 months shown?<br>A) 1st to 3rd<br>B) 4th to 6th<br>C) 7th to 9th<br>D) 10th to 12th → **A) 1st to 3rd**
10. *trend · numeric*: Going clockwise from the second month shown through to the most recent one, in how many months were sales higher than in the preceding month? → **4 months**

</details>

---

### 23100079_7

`altair` · [code](../../artifacts/charts/23100079_7.py) · [questions and answer code](../../artifacts/qa/23100079_7.json)

A rose of passenger-kilometres flown by major Canadian airlines over the last 12 months, with the latest month highlighted so its level, rank and place in the seasonal cycle can be read.

<img src="img/23100079_7.png" alt="23100079_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · binary*: True or false: passenger-kilometres flown in the most recent month shown did not reach 19 billion. → **False**
2. *conditional · numeric*: Assuming passenger-kilometres change next month by the same absolute amount as they did from the previous month to the most recent month shown, what would next month's value be, in billions? → **17.63 billions of passenger-kilometres**
3. *not applicable · categorical*: What was the number of available seat-kilometres offered by major Canadian airlines in the most recent month shown? → **Not Applicable**
4. *comparison · binary*: Is the most recent month's value higher than the average of all 12 months shown? → **Yes**
5. *trend · multiple choice*: Going clockwise from the first month shown to the most recent one, roughly how much did monthly passenger-kilometres change overall?<br>A) +1 billion<br>B) +3 billion<br>C) +5 billion<br>D) +7 billion → **A) +1 billion**
6. *trend · multiple choice*: Which description fits the movement in passenger-kilometres from the previous month to the most recent month shown?<br>A) Fell by more than 10%<br>B) Fell by 10% or less<br>C) Rose by 10% or less, or did not change<br>D) Rose by more than 10% → **A) Fell by more than 10%**
7. *rank · numeric*: Counting from the highest (1 = highest), what rank does the most recent month hold among the 12 months shown? → **5 rank**
8. *range · numeric*: Over the 12 months ending with the most recent one, how many billions of passenger-kilometres separate the longest wedge from the shortest? → **7.096 billions of passenger-kilometres**
9. *extreme of calculation · categorical*: Of the other 11 months shown, which one differs most, in either direction, from the most recent month's passenger-kilometres? → **2025-11**
10. *ratio · numeric*: Compare the orange wedge with the one directly opposite it, six months earlier: the most recent month's value is how many times the value of that earlier month? → **0.9926 times**

</details>

---

### 24100050_7

`matplotlib` · [code](../../artifacts/charts/24100050_7.py) · [questions and answer code](../../artifacts/qa/24100050_7.json)

A rose of visitors entering Ontario from ten world sub-regions in the latest month, coloured by continent, so the latest values can be ranked and compared within and across continents.

<img src="img/24100050_7.png" alt="24100050_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *not applicable · categorical*: What was the number of visitors entering Ontario from Australasia in the month shown? → **Not Applicable**
2. *conditional · binary*: If the region with the third-highest number of visitors in the chart had received 23,400 more visitors, would it have exceeded the region with the highest number? → **Yes**
3. *ratio · numeric*: What percentage of the combined visitors from the four Asian regions in the chart came from Southern Asia? → **34.43 percent**
4. *negated · binary*: Is it true that none of the European regions in the chart had more visitors than Southern Asia? → **No**
5. *comparison · numeric*: Compared with each other, by how many visitors do Northeast Asia and South America differ in the chart? → **2.65e+04 visitors**
6. *either or · categorical*: Which pair of regions accounts for more visitors in the chart: "South America and the Caribbean combined" or "Southern Europe and Central/Eastern Europe combined"? → **South America and the Caribbean combined**
7. *ratio · multiple choice*: Based on the chart, Western Europe's number of visitors is about how many times Northeast Asia's?<br>A) 0.78 times<br>B) 0.94 times<br>C) 1.10 times<br>D) 1.26 times → **C) 1.10 times**
8. *range · numeric*: Focusing on the four European regions, what is the difference between the highest and the lowest number of visitors in the chart? → **4.782e+04 visitors**
9. *rank · multiple choice*: Among the four regions listed below, which one has the third-highest number of visitors in the chart?<br>A) Northern Europe<br>B) Southern Asia<br>C) Western Europe<br>D) Northeast Asia → **D) Northeast Asia**
10. *extreme of calculation · numeric*: For each of the three groups in the legend, take the average number of visitors per region shown in that group. How large is the highest of these three averages? → **3.446e+04 visitors**

</details>

---

### 25100015_9

`altair` · [code](../../artifacts/charts/25100015_9.py) · [questions and answer code](../../artifacts/qa/25100015_9.json)

A coxcomb of Canada's monthly solar generation over the last 12 months, with the latest month highlighted, so readers can estimate it, rank it within the seasonal cycle and compare it with earlier months.

<img src="img/25100015_9.png" alt="25100015_9" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: Considering the 12 months shown, is solar generation in the most recent month closer to the highest value or the lowest value? → **the highest value**
2. *extreme of calculation · categorical*: From the first month shown to the most recent one, which month had the largest increase in solar generation over the month before it? → **2026-02**
3. *trend · multiple choice*: By about how many gigawatt hours did solar generation change from the previous month to the most recent month shown?<br>A) -197 GWh<br>B) -130 GWh<br>C) -63 GWh<br>D) +4 GWh → **B) -130 GWh**
4. *rank · numeric*: Counting from the highest (1 = highest), what rank does the most recent month hold for solar generation among the 12 months shown? → **6 rank**
5. *trend · numeric*: Comparing the first month shown with the most recent one, how large is the change in solar generation between them, in absolute terms (GWh)? → **83.39 GWh**
6. *range · numeric*: Focusing on the last 6 months shown, up to and including the most recent one, what is the difference in GWh between the highest and lowest monthly solar generation? → **291.3 GWh**
7. *ratio · multiple choice*: Solar generation in the most recent month shown is what percentage of the highest monthly value in the chart?<br>A) Less than 35%<br>B) At least 35% but less than 55%<br>C) At least 55% but less than 75%<br>D) 75% or more → **C) At least 55% but less than 75%**
8. *comparison · binary*: True or false: solar generation in the most recent month shown was greater than 633 GWh. → **False**
9. *negated · numeric*: How many of the 12 months shown, including the most recent one, did not reach half of the highest month's solar generation? → **4 months**
10. *conditional · binary*: If the next month's solar generation differed from the most recent month's by -175 GWh, would it be above the average of the 12 months shown? → **No**

</details>

---

### 36100639_8

`matplotlib` · [code](../../artifacts/charts/36100639_8.py) · [questions and answer code](../../artifacts/qa/36100639_8.json)

A coxcomb of five sibling types of non-mortgage credit households owe chartered banks in the latest month, with ringed radii for judging each balance, ranking them and comparing their sizes.

<img src="img/36100639_8.png" alt="36100639_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: What percentage of the combined value of the five types of credit shown in the chart is made up by Credit cards? → **20.07 percent**
2. *range · numeric*: How many billions of dollars separate the longest wedge from the shortest wedge in the chart? → **218.4 billions of dollars**
3. *comparison · binary*: True or false: added together, Personal loans and Credit cards come to more than &#36;217 billion in the chart. → **True**
4. *negated · binary*: Is it true that no type of credit other than the largest one reaches 43% of the largest one's value in the chart? → **No**
5. *either or · categorical*: Compared with the average of the five types of credit shown, is the value for Credit cards above or below it? → **above**
6. *rank · multiple choice*: Focusing on the second-largest wedge in the chart, which value is it closest to?<br>A) &#36;114 billion<br>B) &#36;130 billion<br>C) &#36;146 billion<br>D) &#36;162 billion → **B) &#36;130 billion**
7. *rank · multiple choice*: Counting up from the smallest value in the chart, which type of credit comes second?<br>A) Personal loans<br>B) Credit cards<br>C) Lines of credit<br>D) Other personal loans<br>E) Unincorporated business → **E) Unincorporated business**
8. *not applicable · categorical*: What was the value of auto loans owed by households to chartered banks in the month shown? → **Not Applicable**
9. *extreme of calculation · categorical*: Which type of credit in the chart has a value closest to exactly half of the largest wedge's value? → **Personal loans**
10. *conditional · numeric*: If Personal loans rose by 10% from the value shown while Lines of credit stayed the same, Lines of credit would be how many times as large as Personal loans? → **1.789 times**

</details>
