# Chart gallery: Map

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · **Map (8)** · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every map chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 14100021_6

`matplotlib` · [code](../../artifacts/charts/14100021_6.py) · [questions and answer code](../../artifacts/qa/14100021_6.json)

A province map classed by how far the employment rate of full-time students aged 15 to 24 rose or fell between the same month a year earlier and the latest school month, so readers can tell which provinces gained or lost ground and by how much.

<img src="img/14100021_6.png" alt="14100021_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · numeric*: Split the map into three groups: BC, AB, SK and MB in the west; ON and QC in the centre; NB, NS and NL in the east. Taking each group's percentage of provinces whose rate rose (either rising class) from a year earlier to the most recent month shown, what is the largest of the three percentages? → **66.67 percent**
2. *range · numeric*: Leaving PE out and ignoring any class with no provinces, what is the difference between the number of provinces in the fullest class and the number in the least-filled class for the change from a year earlier to the most recent month shown? → **2 provinces**
3. *negated · binary*: True or false: apart from PE, at least 6 of the provinces shown did not move by 2 points or more in either direction between the earlier month and the most recent month shown. → **False**
4. *rank · numeric*: Order the four legend classes by how many provinces other than PE each one holds for the most recent month shown, starting from the class with the most. What rank does the class containing QC hold, if classes with equal counts share the better rank (1 means no class holds more provinces)? → **1 rank**
5. *comparison · binary*: Are SK and MB in the same class for the change from a year earlier to the most recent month shown? → **No**
6. *not applicable · categorical*: What was the employment rate of full-time students aged 15 to 24 in NS in the most recent month shown? → **Not Applicable**
7. *trend · multiple choice*: Which of these describes how the rate in NB moved from the earlier month to the most recent month shown?<br>A) Rose by 2 points or more<br>B) Rose by less than 2 points<br>C) Unchanged or fell by less than 2 points<br>D) Fell by 2 points or more → **D) Fell by 2 points or more**
8. *either or · categorical*: Among the nine provinces shown other than PE, which outcome was more common from a year earlier to the most recent month shown: "rose" or "did not rise"? → **did not rise**
9. *ratio · multiple choice*: Focusing on the nine provinces other than PE, about what percentage of them are in the same class as ON (counting ON itself) for the most recent month shown?<br>A) 33%<br>B) 44%<br>C) 56%<br>D) 67% → **A) 33%**
10. *conditional · numeric*: Setting aside PE, BC and every other province in the same class as BC, how many of the remaining provinces shown had a rate that rose (either rising class) from a year earlier to the most recent month shown? → **2 provinces**

</details>

---

### 14100036_7

`matplotlib` · [code](../../artifacts/charts/14100036_7.py) · [questions and answer code](../../artifacts/qa/14100036_7.json)

A heat map of average actual weekly hours in the goods-producing sector across the ten provinces at the latest month, where the provincial ranking shifts with season, weather and holidays.

<img src="img/14100036_7.png" alt="14100036_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *range · numeric*: Apart from PE, what is the difference in average weekly hours between the provinces with the highest and the lowest values on the map? → **7.2 hours per week**
2. *negated · numeric*: Leaving out PE, how many of the provinces shown did not average more than 42 hours per week? → **8 provinces**
3. *conditional · binary*: Setting PE aside, if the province with the highest average weekly hours saw its value drop by 6 hour(s), would it still be above QC's current value? → **No**
4. *range · multiple choice*: Focusing on the four western provinces (MB, SK, AB and BC), how large is the spread between their highest and lowest values, relative to the spread across all the provinces shown apart from PE?<br>A) Less than one third of it<br>B) One third to two thirds of it<br>C) More than two thirds of it → **B) One third to two thirds of it**
5. *ratio · numeric*: Take the midpoint between the highest and lowest values among the nine provinces other than PE: what percentage of those nine provinces lie above it? → **22.22 percent**
6. *either or · categorical*: Which pair of provinces has the higher simple average of its two values in the chart: SK and MB, or NS and NB? → **NS and NB**
7. *not applicable · categorical*: What was the average number of actual weekly hours in the services-producing sector in ON in the month shown? → **Not Applicable**
8. *extreme of calculation · categorical*: Among the nine provinces other than PE, which one's average weekly hours are furthest, in either direction, from the simple average of those nine provinces' values? → **NL**
9. *comparison · binary*: True or false: people at work in SK's goods-producing sector averaged more than 40 hours per week in the month shown. → **False**
10. *rank · multiple choice*: Counting from the highest average weekly hours, where does MB rank among the nine provinces other than PE?<br>A) 1st to 3rd<br>B) 4th to 6th<br>C) 7th to 9th → **C) 7th to 9th**

</details>

---

### 14100065_9

`plotly` · [code](../../artifacts/charts/14100065_9.py) · [questions and answer code](../../artifacts/qa/14100065_9.json)

A heat map of the average hourly wage of union-covered employees in each province in the latest month, so that the geography, ranking and gaps of unionized pay are worth asking about.

<img src="img/14100065_9.png" alt="14100065_9" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · multiple choice*: Moving across the map from west to east, which of these pairs of neighbouring provinces has the largest gap in average hourly wage between its two members?<br>A) BC and AB<br>B) AB and SK<br>C) SK and MB<br>D) MB and ON<br>E) ON and QC → **B) AB and SK**
2. *range · numeric*: Leaving PE aside, how many dollars per hour separate the highest-wage province from the lowest-wage province on the map? → **5.39 dollars per hour**
3. *ratio · numeric*: Based on the colour scale, MB's average hourly wage is what percentage of ON's? → **88.7 percent**
4. *negated · numeric*: Apart from PE, how many of the provinces shown do not have an average hourly wage above &#36;41? → **6 provinces**
5. *either or · categorical*: Focusing on eastern and central Canada, is the wage gap between ON and QC larger or smaller than the wage gap between QC and NB? → **larger**
6. *not applicable · categorical*: What is the average hourly wage of union-covered employees aged 15 to 24 in BC in the chart? → **Not Applicable**
7. *conditional · binary*: If the average hourly wage in NS rose by &#36;3 while all other provinces stayed the same, would NS have the highest wage on the map? → **No**
8. *rank · categorical*: Which province has the third-highest average hourly wage among the provinces shown? → **ON**
9. *comparison · binary*: True or false: union-covered employees in BC earn, on average, over &#36;4 more per hour than those in NB. → **False**
10. *rank · multiple choice*: Not counting PE, about how much is the second-lowest average hourly wage among the provinces shown?<br>A) &#36;36<br>B) &#36;37<br>C) &#36;38<br>D) &#36;39 → **B) &#36;37**

</details>

---

### 14100223_5

`seaborn` · [code](../../artifacts/charts/14100223_5.py) · [questions and answer code](../../artifacts/qa/14100223_5.json)

A heat map of average weekly earnings in goods-producing industries at the latest month, so readers can rank provinces and judge the gap between resource-heavy and other regions.

<img src="img/14100223_5.png" alt="14100223_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *comparison · numeric*: How large is the difference in average weekly earnings between AB and QC on the map? → **369.4 dollars per week**
2. *conditional · binary*: If average weekly earnings in MB rose by &#36;490 from the level shown while SK stayed unchanged, would MB be above SK? → **Yes**
3. *ratio · numeric*: Based on the colour bar, what percentage of SK's average weekly earnings do NS's average weekly earnings represent? → **77.68 percent**
4. *extreme of calculation · multiple choice*: Moving from west to east, which of these pairs of neighbouring provinces has the largest absolute gap in average weekly earnings in the chart?<br>A) BC and AB<br>B) AB and SK<br>C) SK and MB<br>D) MB and ON<br>E) ON and QC → **C) SK and MB**
5. *not applicable · categorical*: What were the average weekly earnings in AB's service-producing industries in the month shown? → **Not Applicable**
6. *range · multiple choice*: Leaving out PE, about how many dollars per week separate the highest and lowest average weekly earnings among the provinces and territories shown with a value?<br>A) &#36;580<br>B) &#36;730<br>C) &#36;880<br>D) &#36;1,030 → **D) &#36;1,030**
7. *negated · numeric*: Apart from PE, how many of the provinces and territories shown with a value did not have average weekly earnings above &#36;1,860? → **8 provinces and territories**
8. *negated · binary*: True or false: average weekly earnings in BC did not exceed those in ON by more than &#36;240 in the month shown. → **True**
9. *rank · categorical*: Among the provinces and territories shown, which one has the third-highest average weekly earnings? → **YT**
10. *either or · categorical*: Focusing on NL, are its average weekly earnings closer to those of AB or ON? → **AB**

</details>

---

### 14100471_5

`matplotlib` · [code](../../artifacts/charts/14100471_5.py) · [questions and answer code](../../artifacts/qa/14100471_5.json)

A class map of how each province's landed-immigrant employment rate moved between the same month a year earlier and the latest month, so readers can ask which provinces rose, fell or shifted by more than one point.

<img src="img/14100471_5.png" alt="14100471_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · numeric*: Leaving PE aside, how many of the nine other provinces shown neither rose by more than 1 point nor fell by more than 1 point between a year earlier and the most recent month shown? → **2 provinces**
2. *trend · multiple choice*: How did the employment rate of landed immigrants in ON move from a year earlier to the most recent month shown?<br>A) Rose by more than 1 point<br>B) Rose by 1 point or less<br>C) Unchanged or fell by 1 point or less<br>D) Fell by more than 1 point → **A) Rose by more than 1 point**
3. *rank · numeric*: Count the provinces in each of the four legend classes for the change up to the most recent month shown, ignoring PE. When those four counts are listed from largest to smallest, with equal counts listed separately, what is the second number in the list? → **3 provinces**
4. *range · numeric*: Based on the changes up to the most recent month shown for all provinces except PE, what is the difference in number of provinces between the class with the most and the class with the fewest, leaving out any class that contains no province? → **3 provinces**
5. *comparison · binary*: True or false: among the provinces shown other than PE, the number that rose by more than 1 point and the number that fell by more than 1 point, from a year earlier to the most recent month shown, differ by 2 or more. → **False**
6. *not applicable · categorical*: What was the employment rate of landed immigrants in BC, in percent, in the most recent month shown? → **Not Applicable**
7. *ratio · binary*: Of the nine provinces shown other than PE, did more than 50% see the employment rate of landed immigrants rise, by any amount, from a year earlier to the most recent month shown? → **Yes**
8. *either or · categorical*: Focusing on QC and ignoring direction, was its change from a year earlier to the most recent month shown "more than 1 point" or "1 point or less"? → **more than 1 point**
9. *extreme of calculation · numeric*: Split nine of the provinces shown into three groups: BC, AB and SK; MB, ON and QC; NB, NS and NL. If you count how many different legend classes appear within each group for the change up to the most recent month shown, what is the largest of the three counts? → **3 classes**
10. *conditional · multiple choice*: Considering only the four provinces west of ON (MB, SK, AB and BC), which statement describes their moves from a year earlier to the most recent month shown?<br>A) More of them rose than did not rise<br>B) Fewer of them rose than did not rise<br>C) Equal numbers rose and did not rise → **C) Equal numbers rose and did not rise**

</details>

---

### 18100245_5

`plotly` · [code](../../artifacts/charts/18100245_5.py) · [questions and answer code](../../artifacts/qa/18100245_5.json)

A heat map of the average retail price of grapes in the ten provinces in the latest month, so readers can rank provinces and spot where grapes are dearest or cheapest in a price that shifts with season and region.

<img src="img/18100245_5.png" alt="18100245_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *range · numeric*: Leaving PE aside, how far apart are the highest and lowest provincial grape prices on the map, in dollars per kilogram? → **3.36 dollars per kilogram**
2. *conditional · binary*: If the price in the cheapest province other than PE rose by &#36;1.23 per kilogram, would it be above the current simple average of the nine provinces other than PE? → **No**
3. *not applicable · categorical*: What is the average retail price of grapes for Canada as a whole in the chart? → **Not Applicable**
4. *ratio · numeric*: Based on the colour bar, QC's grape price is what percentage of AB's grape price? → **68.91 percent**
5. *either or · categorical*: Take the simple average price of BC, AB, SK and MB as the western group, and that of NB, NS and NL as the eastern group. Which is higher in the chart: the western group or the eastern group? → **the eastern group**
6. *comparison · binary*: True or false: the average price of grapes in MB is higher than &#36;8.10 per kilogram. → **False**
7. *rank · categorical*: Which province has the third-highest grape price among the nine provinces other than PE? → **NS**
8. *negated · numeric*: Among the nine provinces other than PE, how many do not reach the midpoint between the lowest and the highest price of those nine? → **2 provinces**
9. *negated · multiple choice*: Counting neither PE nor the cheapest of the other nine provinces, what is the lowest grape price on the map, per kilogram?<br>A) &#36;5.47<br>B) &#36;5.97<br>C) &#36;6.47<br>D) &#36;6.97 → **C) &#36;6.47**
10. *extreme of calculation · multiple choice*: Focusing on these pairs of neighbouring provinces, which pair has the largest absolute gap in grape prices?<br>A) BC and AB<br>B) AB and SK<br>C) SK and MB<br>D) MB and ON<br>E) ON and QC → **D) MB and ON**

</details>

---

### 20100056_8

`seaborn` · [code](../../artifacts/charts/20100056_8.py) · [questions and answer code](../../artifacts/qa/20100056_8.json)

A map classing each province and territory by whether its total retail sales rose faster than Canada's, rose no faster, or did not rise over the year to the latest month, so readers can ask which regions lead or lag the national change.

<img src="img/20100056_8.png" alt="20100056_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *comparison · binary*: True or false: among the six provinces BC, AB, SK, MB, ON and QC, more than 1 rose faster than Canada over the year to the most recent month shown. → **True**
2. *not applicable · categorical*: What was the percentage change in BC's total retail sales from a year earlier to the most recent month shown? → **Not Applicable**
3. *conditional · multiple choice*: Considering only the provinces and territories shown, apart from PE, whose sales rose over the year to the most recent month, how many rose no faster than Canada?<br>A) 4<br>B) 5<br>C) 6<br>D) 7 → **B) 5**
4. *either or · categorical*: Based on the legend, were AB and BC in the same class or in different classes in the most recent month shown? → **in different classes**
5. *rank · multiple choice*: Rank the three growth classes in the legend by how many of the provinces and territories shown, apart from PE, each contains in the most recent month. How many classes contain more of them than the class ON is in?<br>A) None<br>B) One<br>C) Two → **A) None**
6. *range · numeric*: Counting the provinces and territories shown, apart from PE, in each class for the most recent month, what is the difference between the largest class and the smallest class that is not empty? → **2 provinces and territories**
7. *ratio · numeric*: Leaving PE aside, what percentage of the provinces and territories shown with data are classed as "Rose faster than Canada" in the most recent month? → **58.33 percent**
8. *negated · binary*: True or false: apart from PE, fewer than 6 of the provinces and territories shown with data were not in the class "Rose faster than Canada" in the most recent month. → **True**
9. *trend · multiple choice*: How did SK's total retail sales move from a year earlier to the most recent month shown?<br>A) Rose faster than Canada<br>B) Rose, but no faster than Canada<br>C) Fell or unchanged → **B) Rose, but no faster than Canada**
10. *extreme of calculation · numeric*: Focusing on the nine provinces other than PE and leaving out the three territories, work out each class's share of these provinces in the most recent month. What is the largest of these shares, in percent? → **55.56 percent**

</details>

---

### 25100015_7

`seaborn` · [code](../../artifacts/charts/25100015_7.py) · [questions and answer code](../../artifacts/qa/25100015_7.json)

A class map of whether total electricity generation rose or fell in each province and territory between the same month a year earlier and the latest month, so readers can ask which regions gained, which fell sharply, and how many are in each class.

<img src="img/25100015_7.png" alt="25100015_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *trend · binary*: True or false: from the same month a year earlier to the most recent month shown, electricity generation rose (by any amount) in at least 6 of the provinces and territories shown, leaving out PE. → **True**
2. *conditional · binary*: Considering only the territories YT, NT and NU, do at least two of them fall in the same class of change from a year earlier to the most recent month shown? → **No**
3. *negated · numeric*: Apart from PE, how many of the provinces and territories shown neither rose by more than 5% nor fell by more than 5% from a year earlier to the most recent month shown? → **5 provinces and territories**
4. *rank · numeric*: Count how many of the provinces and territories shown, apart from PE, are in each of the four legend classes for the most recent month shown, and list the four counts from largest to smallest (repeating any tied counts). What is the second number in that list? → **4 provinces and territories**
5. *extreme of calculation · numeric*: Take four groups of three: YT, NT and NU; BC, AB and SK; MB, ON and QC; NB, NS and NL. For each group, count the members where generation rose (by any amount) from a year earlier to the most recent month shown; what is the largest of the four counts? → **3 provinces and territories**
6. *comparison · multiple choice*: With the four classes ordered from "Rose by more than 5%" (highest) to "Fell by more than 5%" (lowest), how does MB's class compare with SK's in the most recent month shown?<br>A) MB is in a higher class than SK<br>B) MB and SK are in the same class<br>C) MB is in a lower class than SK → **A) MB is in a higher class than SK**
7. *ratio · multiple choice*: Leaving out PE, about what percentage of the provinces and territories shown are in the "Fell by more than 5%" class for the most recent month shown?<br>A) 8%<br>B) 17%<br>C) 25%<br>D) 33% → **A) 8%**
8. *either or · categorical*: Focusing on ON, QC, NB, NS and NL in the most recent month shown, are more of these five in the two "rose" classes or in the two "unchanged or fell" classes? Answer "rose" or "unchanged or fell". → **rose**
9. *not applicable · categorical*: What was the total electricity generation in ON, in megawatt hours, in the most recent month shown? → **Not Applicable**
10. *range · numeric*: Based on the most recent month shown and counting all provinces and territories apart from PE, what is the difference between the number in the class with the most members and the number in the class with the fewest, ignoring any class that has no members? → **5 provinces and territories**

</details>
