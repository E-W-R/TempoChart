# Chart gallery: Line

**Line (10)** · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every line chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 10100108_2

`altair` · [code](../../artifacts/charts/10100108_2.py) · [questions and answer code](../../artifacts/qa/10100108_2.json)

Bank notes in circulation over their whole unbroken history up to the latest month-end. The latest point is marked so its level, and how it compares with earlier years, can be read.

<img src="img/10100108_2.png" alt="10100108_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: What percentage of the most recent month's level of notes in circulation had already been reached in the same month ten years earlier? → **61.46 percent**
2. *not applicable · categorical*: What was the level of the Government of Canada's Canadian dollar deposits at the Bank of Canada in the most recent month shown? → **Not Applicable**
3. *either or · categorical*: Measured in percentage terms, did notes in circulation grow more over the last ten years up to the most recent month shown, or over the ten years before that? Answer "the last ten years" or "the ten years before that". → **the ten years before that**
4. *trend · multiple choice*: By about how many billions of dollars did notes in circulation change from the same month five years earlier to the most recent month shown?<br>A) +1<br>B) +7<br>C) +13<br>D) +19 → **C) +13**
5. *rank · multiple choice*: Take the most recent month shown together with the same month in each of the four preceding years. Counting from the highest, where does the most recent month's level of notes in circulation rank among these five?<br>A) First<br>B) Second<br>C) Third<br>D) Fourth or fifth → **A) First**
6. *comparison · binary*: True or false: notes in circulation in the most recent month shown were more than 61 billion dollars above their level in the same month 15 years earlier. → **True**
7. *conditional · binary*: If notes in circulation fell by 45 billion dollars from the level marked for the most recent month, would they be below their level in the same month eight years earlier? → **Yes**
8. *range · numeric*: Over the last 60 months shown, ending with the most recent one, how far apart were the highest and lowest levels of notes in circulation? → **13.96 billions of dollars**
9. *trend · numeric*: Looking back from the most recent month shown, how many years earlier did notes in circulation first reach half of their most recent level? → **13.83 years**
10. *negated · binary*: Is it true that no earlier month on the line had a higher level of notes in circulation than the most recent month shown? → **No**

</details>

---

### 10100127_1

`altair` · [code](../../artifacts/charts/10100127_1.py) · [questions and answer code](../../artifacts/qa/10100127_1.json)

Canada's total official international reserves across their full unbroken monthly history, with the latest month marked so its level can be compared with any earlier point.

<img src="img/10100127_1.png" alt="10100127_1" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: Looking at the whole line, was its highest level reached in the most recent month shown or in an earlier month shown? Answer "the most recent month" or "an earlier month". → **an earlier month**
2. *trend · numeric*: By how many billions of US dollars did Canada's total official international reserves change from the same month ten years earlier to the most recent month shown? → **40.38 billions of US dollars**
3. *rank · multiple choice*: If every month from the first one shown through the most recent one were ranked by total reserves, about what level, in billions of US dollars, would the top-ranked month have?<br>A) 129<br>B) 135<br>C) 141<br>D) 147 → **A) 129**
4. *negated · binary*: True or false: in the most recent month shown, the reserves were not above 114 billion US dollars. → **False**
5. *not applicable · categorical*: What was the value of the gold held in Canada's official international reserves in the most recent month shown? → **Not Applicable**
6. *trend · multiple choice*: Compared with the same month five years earlier, how did the level of reserves in the most recent month shown differ?<br>A) It was lower, or higher by less than 15%<br>B) It was higher by 15% to 30%<br>C) It was higher by more than 30% → **B) It was higher by 15% to 30%**
7. *range · numeric*: Focusing on the last 20 years shown, up to and including the most recent month, how far apart were the highest and lowest levels of total reserves, in billions of US dollars? → **93.77 billions of US dollars**
8. *ratio · numeric*: The level of reserves in the most recent month shown is how many times its level in the same month 15 years earlier? → **1.879 times**
9. *conditional · binary*: If total reserves dropped by 20% from their level in the most recent month shown, would they be below their lowest level of the last five years shown? → **Yes**
10. *extreme of calculation · numeric*: Divide the 20 years ending at the most recent month shown into four consecutive five-year stretches. What is the largest increase in reserves from the start to the end of any one stretch, in billions of US dollars? → **29.26 billions of US dollars**

</details>

---

### 14100021_2

`matplotlib` · [code](../../artifacts/charts/14100021_2.py) · [questions and answer code](../../artifacts/qa/14100021_2.json)

The unemployment rate of full-time students aged 15 to 24 in Canada, shown for the same month in each of the last 40 years, with the latest year highlighted so it can be compared with past peaks and troughs.

<img src="img/14100021_2.png" alt="14100021_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · numeric*: Looking at the last 10 year-to-year changes shown, ending with the change to the most recent year, how large was the biggest one-year increase in the unemployment rate? → **4.9 percentage points**
2. *trend · multiple choice*: By about how many percentage points did the unemployment rate change from the previous year shown to the most recent year?<br>A) +0<br>B) +2<br>C) +4<br>D) +6 → **A) +0**
3. *range · numeric*: Over the last 20 years shown, up to and including the most recent one, what is the difference between the highest and lowest unemployment rates? → **7.5 percentage points**
4. *comparison · binary*: True or false: the unemployment rate in the most recent year shown was more than 5 percentage points above the lowest rate on the whole line. → **True**
5. *rank · numeric*: Among the last 15 years shown, the most recent one included, how many years had a higher unemployment rate than the most recent year? → **3 years**
6. *ratio · numeric*: Expressed as a percentage of the highest point anywhere on the line, how high is the unemployment rate in the most recent year shown? → **82.93 percent**
7. *either or · categorical*: Was the unemployment rate of full-time students higher in the first year shown or the most recent year shown? → **the most recent year shown**
8. *trend · multiple choice*: Compared with the average of the 10 years immediately before it, where did the unemployment rate stand in the most recent year shown?<br>A) More than 10% above that average<br>B) Within 10% of that average<br>C) More than 10% below that average → **A) More than 10% above that average**
9. *negated · binary*: Is it the case that none of the five years immediately before the most recent year shown had a higher unemployment rate than the most recent year? → **Yes**
10. *not applicable · categorical*: What was the unemployment rate of part-time students aged 15 to 24 in Canada in the most recent year shown? → **Not Applicable**

</details>

---

### 14100058_3

`seaborn` · [code](../../artifacts/charts/14100058_3.py) · [questions and answer code](../../artifacts/qa/14100058_3.json)

This follows unemployed youth (ages 15 to 24) in Canada over decades, taking the same calendar month each year, which shows long cycles and how the latest value compares with past peaks and troughs.

<img src="img/14100058_3.png" alt="14100058_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · multiple choice*: Counting from the highest, where does the most recent year's number of unemployed youth rank among the last 12 years shown (including the most recent one)?<br>A) 1st to 3rd<br>B) 4th to 6th<br>C) 7th to 9th<br>D) 10th to 12th → **A) 1st to 3rd**
2. *trend · multiple choice*: By how many thousand persons did the number of unemployed youth change from the previous year shown to the most recent year?<br>A) +6<br>B) +28<br>C) +50<br>D) +72 → **A) +6**
3. *comparison · binary*: True or false: there were more than 339 thousand unemployed youth in the most recent year shown. → **True**
4. *extreme of calculation · categorical*: Looking at the last 5 years shown, up to and including the most recent one, in which year did the number of unemployed youth rise the most compared with the year before? → **2024-11**
5. *conditional · binary*: If the number of unemployed youth rose by 10% from its most recent value, would it exceed the highest value reached in the last 10 years shown (including the most recent one)? → **No**
6. *either or · categorical*: Across the whole line, from the first year shown to the most recent, is the most recent value closer to the highest point or the lowest point? → **the lowest point**
7. *range · numeric*: Over the last 8 years shown, ending with the most recent one, how far apart were the highest and lowest numbers of unemployed youth, in thousands of persons? → **178.9 thousands of persons**
8. *not applicable · categorical*: What was the number of unemployed youth who looked for part-time work in the most recent year shown? → **Not Applicable**
9. *negated · numeric*: In how many of the last 10 years shown, counting the most recent one, was the number of unemployed youth not higher than in the year before? → **4 years**
10. *ratio · numeric*: Compared with the first year shown, the most recent number of unemployed youth is what percentage of that starting value? → **62.27 percent**

</details>

---

### 14100223_3

`plotly` · [code](../../artifacts/charts/14100223_3.py) · [questions and answer code](../../artifacts/qa/14100223_3.json)

A stepped, marker-dotted line of total Canadian payroll employment over the last 24 months, where the latest month's level and direction of change are easy to read.

<img src="img/14100223_3.png" alt="14100223_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · numeric*: Looking at the 12 month-to-month changes that end with the most recent month shown, how large is the biggest one in absolute size, whether up or down (in thousands of employees)? → **59.98 thousands of persons**
2. *rank · multiple choice*: Counting from the highest, where does the most recent month rank in payroll employment among the last 12 months shown?<br>A) First<br>B) Second or third<br>C) Fourth to sixth<br>D) Seventh or lower → **B) Second or third**
3. *ratio · numeric*: Taking the distance from the lowest to the highest employment level among all months shown as 100%, at what percentage of the way up from the lowest level does the most recent month sit? → **90.31 percent**
4. *either or · categorical*: Compare the net change in employment over the 6 months leading up to the most recent month shown with the net change over the 6 months before that. Ignoring direction, which was larger: "the latest 6 months" or "the earlier 6 months"? → **the latest 6 months**
5. *trend · multiple choice*: By about how many thousand employees did payroll employment change from the same month a year earlier to the most recent month shown?<br>A) +104 thousand<br>B) +134 thousand<br>C) +164 thousand<br>D) +194 thousand → **C) +164 thousand**
6. *not applicable · categorical*: What was the number of payroll employees in Canada's goods producing industries in the most recent month shown? → **Not Applicable**
7. *negated · numeric*: In how many of the last 12 months shown, including the most recent one, did payroll employment not rise above its level in the month before? → **4 months**
8. *comparison · binary*: True or false: payroll employment in the most recent month shown was above 18,065 thousand. → **True**
9. *range · numeric*: Within the last 12 months shown, up to and including the most recent, how many thousand employees separate the highest and lowest employment levels? → **168.2 thousands of persons**
10. *conditional · binary*: If employment dropped by 176 thousand from its level in the most recent month shown, would it be below its lowest level of the last 12 months shown? → **Yes**

</details>

---

### 18100001_1

`seaborn` · [code](../../artifacts/charts/18100001_1.py) · [questions and answer code](../../artifacts/qa/18100001_1.json)

Canada's monthly regular gasoline price over its full unbroken history, with a dashed reference at the first month shown, so readers can compare the latest price with past peaks and with the start of the series.

<img src="img/18100001_1.png" alt="18100001_1" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: What percentage of the highest price reached anywhere on the line is the price in the most recent month shown? → **86.68 percent**
2. *either or · categorical*: Looking at the last 36 months shown, is the most recent price closer to the highest price or to the lowest price of that window? → **the highest price**
3. *conditional · binary*: If the price rose by 21 cents per litre from its most recent level, would it be above the highest point reached anywhere on the line so far? → **No**
4. *range · numeric*: Over the last 24 months shown, ending with the most recent one, how far apart were the highest and lowest monthly prices? → **59.1 cents per litre**
5. *extreme of calculation · numeric*: Considering the last 12 month-to-month moves up to the most recent month shown, how large was the biggest one, whether up or down, in cents per litre (give its size without a sign)? → **29.3 cents per litre**
6. *comparison · multiple choice*: How many cents per litre separate the price in the most recent month shown from the dashed reference line?<br>A) 75<br>B) 85<br>C) 95<br>D) 105 → **B) 85**
7. *trend · multiple choice*: How does the price in the most recent month compare with the average of the last 12 months shown (including the most recent)?<br>A) More than 5% above the average<br>B) Within 5% of the average<br>C) More than 5% below the average → **A) More than 5% above the average**
8. *negated · binary*: True or false: in none of the last 24 months shown, including the most recent one, was the price below 135 cents per litre. → **False**
9. *trend · binary*: Did the price of regular gasoline fall between the same month a year earlier and the most recent month shown? → **No**
10. *rank · categorical*: Among the last 3 months shown, up to and including the most recent one, which month had the second-highest price? → **2026-10**

</details>

---

### 18100004_3

`matplotlib` · [code](../../artifacts/charts/18100004_3.py) · [questions and answer code](../../artifacts/qa/18100004_3.json)

Canada's energy price index sampled in the same month each year over the last 40 years, so the latest year's level stands out against decades of oil-price swings and can be compared with earlier years.

<img src="img/18100004_3.png" alt="18100004_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *conditional · binary*: If the energy price index fell by 24% from its value in the most recent year shown, would it be below its lowest value among the last 10 years shown? → **No**
2. *extreme of calculation · categorical*: Of the five years immediately before the most recent one, which year's energy index is furthest from the most recent value? → **2025-10**
3. *rank · multiple choice*: Counting from the highest, where does the most recent year's energy index rank among the last 10 years shown?<br>A) First<br>B) Second<br>C) Third<br>D) Fourth or lower → **A) First**
4. *range · numeric*: Over the last 10 years shown, ending with the most recent one, how many index points separate the highest and lowest values on the line? → **77.1 index points (2002=100)**
5. *either or · categorical*: Comparing the last two year-to-year changes in the energy index by their size in points, regardless of direction, which was larger: the most recent change or the change before it? → **the most recent change**
6. *trend · multiple choice*: Approximately how many points did the energy index change by from five years before the most recent year shown to the most recent year?<br>A) +39<br>B) +51<br>C) +63<br>D) +75 → **A) +39**
7. *ratio · numeric*: The energy index in the most recent year shown is how many times its value in the first year shown? → **3.469 times**
8. *not applicable · categorical*: What was the index value for water, fuel and electricity in the most recent year shown? → **Not Applicable**
9. *comparison · binary*: Is the most recent energy index value higher than the average of the five yearly values just before it? → **Yes**
10. *trend · numeric*: Focusing on the last 10 years shown, up to and including the most recent one, in how many of them was the energy index lower than in the year before? → **5 years**

</details>

---

### 18100266_2

`seaborn` · [code](../../artifacts/charts/18100266_2.py) · [questions and answer code](../../artifacts/qa/18100266_2.json)

The total industrial product price index for Canada, sampled in the same month for each of the last 30 years. The latest point is highlighted against the 202001=100 base line, so readers can judge its level and its change from earlier years.

<img src="img/18100266_2.png" alt="18100266_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *trend · multiple choice*: By about how many index points did the index change between the first yearly reading shown and the most recent one?<br>A) +67<br>B) +73<br>C) +79<br>D) +85 → **C) +79**
2. *not applicable · categorical*: What was the index value for chemicals and chemical products at the most recent reading shown? → **Not Applicable**
3. *range · numeric*: Looking only at the last 10 yearly readings shown, ending with the most recent, how many index points separate the highest from the lowest? → **54.2 index points**
4. *either or · categorical*: Ignoring direction, was the index's move from the previous yearly reading to the most recent one larger or smaller than the move one year before that? → **larger**
5. *comparison · binary*: True or false: the most recent reading is more than 38 index points above the reading five years earlier. → **False**
6. *extreme of calculation · categorical*: Of the 10 yearly readings immediately before the most recent one, which is closest in value to the most recent reading? → **2025-10**
7. *trend · numeric*: Over the last 12 year-to-year steps shown, the final one ending at the most recent reading, how many times did the index rise? → **9 year-to-year steps**
8. *rank · multiple choice*: Suppose the last 8 year-to-year changes in the index, measured in index points, are ordered from the biggest rise to the biggest drop. Where does the most recent change fall?<br>A) First or second<br>B) Third or fourth<br>C) Fifth or sixth<br>D) Seventh or eighth → **A) First or second**
9. *ratio · numeric*: Compared with the reading ten years earlier, what is the most recent index value as a percentage of that earlier value? → **158.9 percent**
10. *conditional · binary*: If the index dropped by 10% from its most recent value, would it still be above the average of the last 10 yearly readings as plotted (including the most recent one)? → **Yes**

</details>

---

### 20100056_1

`altair` · [code](../../artifacts/charts/20100056_1.py) · [questions and answer code](../../artifacts/qa/20100056_1.json)

Canada's seasonally adjusted total retail sales over the full available history, with the latest month marked, so readers can read its level and compare it with earlier peaks and dips.

<img src="img/20100056_1.png" alt="20100056_1" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · multiple choice*: Split the last 36 months shown, ending with the most recent month, into three consecutive 12-month blocks. Which block has the largest gap between its highest and lowest monthly sales?<br>A) The most recent 12 months<br>B) The 12 months just before those<br>C) The earliest 12 of the 36 months → **A) The most recent 12 months**
2. *comparison · binary*: True or false: retail sales in the most recent month shown were above 74 billion dollars. → **True**
3. *rank · multiple choice*: Counting from the highest, where does the most recent month rank by sales among the last 24 months shown?<br>A) First<br>B) Second or third<br>C) Fourth to sixth<br>D) Seventh or lower → **A) First**
4. *range · numeric*: Over the last 60 months shown, up to and including the most recent one, how far apart were the highest and lowest monthly sales, in billions of dollars? → **13.98 billions of dollars**
5. *negated · binary*: Is it true that in none of the last 24 months shown, including the most recent one, did sales drop below 68 billion dollars? → **Yes**
6. *trend · multiple choice*: From the first month shown to the most recent one, by how many billions of dollars did monthly retail sales change?<br>A) +19<br>B) +22<br>C) +25<br>D) +28 → **C) +25**
7. *ratio · numeric*: Sales in the most recent month shown are how many times the lowest monthly level anywhere on the line? → **2.005 times**
8. *conditional · numeric*: Assuming sales change over the next 12 months by the same dollar amount as they did between the same month a year earlier and the most recent month shown, what level would they reach, in billions of dollars? → **80.56 billions of dollars**
9. *not applicable · categorical*: What was the value of Canada's retail e-commerce sales in the most recent month shown? → **Not Applicable**
10. *trend · categorical*: Following the line from the first month shown through to the most recent one, in which month did retail sales reach their highest level? → **2026-09**

</details>

---

### 23100079_1

`matplotlib` · [code](../../artifacts/charts/23100079_1.py) · [questions and answer code](../../artifacts/qa/23100079_1.json)

Passengers carried by major Canadian airlines in the same month of each of the last 40 years. A dashed reference line marks the first year shown, so a reader can judge the latest year's level against both that start and the pandemic-era dip.

<img src="img/23100079_1.png" alt="23100079_1" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · multiple choice*: Consider the last four year-to-year changes on the line, ending at the most recent year shown. Which of them was the smallest in absolute size?<br>A) From the previous year to the most recent year<br>B) From two years before to one year before the most recent year<br>C) From three years before to two years before the most recent year<br>D) From four years before to three years before the most recent year → **B) From two years before to one year before the most recent year**
2. *range · numeric*: Over the last 10 years shown, ending with the most recent one, how far apart were the highest and lowest passenger counts, in millions? → **6.568 millions of passengers**
3. *rank · multiple choice*: Focusing on the last 10 years shown, including the most recent one, what is the third-highest number of passengers?<br>A) 5.9 million<br>B) 6.3 million<br>C) 6.7 million<br>D) 7.1 million → **D) 7.1 million**
4. *comparison · binary*: True or false: the number of passengers in the most recent year shown was more than 5.1 million above the dashed line marking the first year's level. → **True**
5. *conditional · numeric*: Taking the last six years shown, up to and including the most recent, and excluding the one with the fewest passengers, what is the average passenger count of the remaining five, in millions? → **6.89 millions of passengers**
6. *either or · categorical*: Compared with the dashed first-year level, is the most recent passenger count closer to three times or four times that level? → **four times**
7. *trend · numeric*: Counting the last 10 year-to-year changes, the final one being from the previous year to the most recent year shown, how many were increases? → **8 years**
8. *negated · binary*: Is it true that none of the earlier years shown had a higher number of passengers than the most recent year? → **Yes**
9. *not applicable · categorical*: What was the load factor of major Canadian airlines in the most recent year shown? → **Not Applicable**
10. *trend · multiple choice*: Based on the last two points of the line, by about what percentage did the number of passengers change from the previous year to the most recent year shown?<br>A) +4%<br>B) +9%<br>C) +14%<br>D) +19% → **A) +4%**

</details>
