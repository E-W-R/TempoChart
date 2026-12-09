# Phase 2 render report

Generated 2026-12-06 by `python -m tempochart.charts.render`. Each chart runs at every test set (latest, post_cutoff, pre_cutoff); it passes if the contract checks, the render and the cross-test-set stability checks all pass.

**200 / 200 charts pass.**

| library | matplotlib | seaborn | altair | plotly |
|---|---|---|---|---|
| passing | 50 | 50 | 50 | 50 |

Chart types (passing): area 10, bar 9, box 9, bubble 9, bump 9, candlestick 4, combo 8, diverging_bar 9, dumbbell 9, funnel 5, grouped_bar 8, heatmap 11, histogram 9, line 10, map 8, multi_line 9, pie 8, radar 8, ridgeline 8, rose 8, scatter 6, stacked_bar 9, treemap 8, waterfall 9

| chart | library | style | type | time | result |
|---|---|---|---|---|---|
| 10100108_1 | seaborn | darkgrid, husl, notebook | pie | latest_period | ok |
| 10100108_2 | altair | googlecharts | line | time_axis | ok |
| 10100108_3 | plotly | none | area | time_axis | ok |
| 10100108_4 | matplotlib | fast | stacked_bar | time_axis | ok |
| 10100108_5 | seaborn | dark, tab10, paper | treemap | latest_period | ok |
| 10100108_6 | altair | powerbi | funnel | latest_period | ok |
| 10100108_7 | plotly | seaborn | diverging_bar | two_period | ok |
| 10100108_8 | matplotlib | tableau-colorblind10 | waterfall | two_period | ok |
| 10100127_1 | altair | powerbi | line | time_axis | ok |
| 10100127_2 | plotly | presentation | pie | latest_period | ok |
| 10100127_3 | matplotlib | ggplot | multi_line | time_axis | ok |
| 10100127_5 | altair | ggplot2 | diverging_bar | time_axis | ok |
| 10100127_6 | plotly | simple_white | treemap | latest_period | ok |
| 10100127_7 | matplotlib | default | waterfall | latest_period | ok |
| 10100127_8 | seaborn | whitegrid, bright, paper | dumbbell | two_period | ok |
| 10100127_9 | seaborn | darkgrid, Set2, paper | combo | time_axis | ok |
| 10100132_1 | matplotlib | grayscale | heatmap | time_axis | ok |
| 10100132_2 | seaborn | white, pastel, notebook | grouped_bar | time_axis | ok |
| 10100132_3 | altair | vox | multi_line | time_axis | ok |
| 10100132_5 | matplotlib | petroff10 | radar | two_period | ok |
| 10100132_6 | seaborn | dark, colorblind, notebook | candlestick | time_axis | ok |
| 10100132_7 | altair | googlecharts | bump | time_axis | ok |
| 10100132_8 | plotly | none | diverging_bar | time_axis | ok |
| 10100132_9 | plotly | presentation | ridgeline | window | ok |
| 14100017_2 | seaborn | white, muted, paper | bar | latest_period | ok |
| 14100017_3 | altair | quartz | scatter | latest_period | ok |
| 14100017_4 | plotly | simple_white | grouped_bar | latest_period | ok |
| 14100017_5 | matplotlib | Solarize_Light2 | bubble | latest_period | ok |
| 14100017_6 | seaborn | white, pastel, notebook | radar | latest_period | ok |
| 14100017_7 | altair | carbong10 | combo | time_axis | ok |
| 14100017_8 | plotly | ggplot2 | histogram | window | ok |
| 14100017_9 | matplotlib | grayscale | box | window | ok |
| 14100021_1 | plotly | ggplot2 | scatter | latest_period | ok |
| 14100021_2 | matplotlib | fivethirtyeight | line | time_axis | ok |
| 14100021_4 | altair | carbonwhite | stacked_bar | time_axis | ok |
| 14100021_5 | plotly | plotly_white | funnel | latest_period | ok |
| 14100021_6 | matplotlib | fivethirtyeight | map | two_period | ok |
| 14100021_7 | seaborn | ticks, dark, notebook | combo | time_axis | ok |
| 14100021_8 | altair | quartz | ridgeline | window | ok |
| 14100021_9 | seaborn | ticks, Paired, paper | bump | time_axis | ok |
| 14100036_1 | altair | excel | grouped_bar | latest_period | ok |
| 14100036_2 | plotly | plotly | area | time_axis | ok |
| 14100036_3 | matplotlib | tableau-colorblind10 | stacked_bar | time_axis | ok |
| 14100036_4 | seaborn | dark, tab10, paper | heatmap | time_axis | ok |
| 14100036_5 | altair | latimes | box | window | ok |
| 14100036_6 | plotly | none | dumbbell | latest_period | ok |
| 14100036_7 | matplotlib | ggplot | map | latest_period | ok |
| 14100036_8 | seaborn | ticks, Paired, paper | combo | time_axis | ok |
| 14100058_2 | matplotlib | default | bar | latest_period | ok |
| 14100058_3 | seaborn | whitegrid, bright, paper | line | time_axis | ok |
| 14100058_4 | altair | latimes | stacked_bar | latest_period | ok |
| 14100058_5 | plotly | presentation | radar | latest_period | ok |
| 14100058_6 | matplotlib | fivethirtyeight | diverging_bar | latest_period | ok |
| 14100058_7 | seaborn | white, muted, paper | box | window | ok |
| 14100058_8 | altair | urbaninstitute | bubble | latest_period | ok |
| 14100058_9 | plotly | seaborn | waterfall | time_axis | ok |
| 14100065_1 | seaborn | whitegrid, deep, notebook | bar | latest_period | ok |
| 14100065_2 | altair | default | grouped_bar | latest_period | ok |
| 14100065_4 | matplotlib | Solarize_Light2 | heatmap | time_axis | ok |
| 14100065_5 | seaborn | dark, tab10, paper | diverging_bar | two_period | ok |
| 14100065_6 | altair | fivethirtyeight | histogram | window | ok |
| 14100065_7 | plotly | plotly_white | radar | two_period | ok |
| 14100065_8 | matplotlib | petroff10 | box | window | ok |
| 14100065_9 | plotly | plotly | map | latest_period | ok |
| 14100125_1 | matplotlib | classic | multi_line | time_axis | ok |
| 14100125_2 | seaborn | darkgrid, Set2, paper | scatter | latest_period | ok |
| 14100125_3 | altair | urbaninstitute | stacked_bar | time_axis | ok |
| 14100125_4 | plotly | plotly_white+xgridoff | bar | latest_period | ok |
| 14100125_5 | matplotlib | bmh | treemap | latest_period | ok |
| 14100125_6 | seaborn | dark, colorblind, notebook | radar | latest_period | ok |
| 14100125_7 | altair | default | waterfall | time_axis | ok |
| 14100125_8 | plotly | simple_white | rose | latest_period | ok |
| 14100223_2 | altair | carbong10 | scatter | latest_period | ok |
| 14100223_3 | plotly | plotly_white | line | time_axis | ok |
| 14100223_4 | matplotlib | petroff10 | multi_line | time_axis | ok |
| 14100223_5 | seaborn | darkgrid, husl, notebook | map | latest_period | ok |
| 14100223_6 | altair | excel | box | window | ok |
| 14100223_7 | plotly | plotly_white+xgridoff | bump | time_axis | ok |
| 14100223_8 | matplotlib | fast | combo | time_axis | ok |
| 14100223_9 | seaborn | ticks, dark, notebook | radar | latest_period | ok |
| 14100471_1 | matplotlib | bmh | stacked_bar | latest_period | ok |
| 14100471_2 | seaborn | white, muted, paper | area | time_axis | ok |
| 14100471_4 | plotly | plotly_white+xgridoff | pie | latest_period | ok |
| 14100471_5 | matplotlib | bmh | map | two_period | ok |
| 14100471_6 | seaborn | white, muted, paper | funnel | latest_period | ok |
| 14100471_7 | altair | carbong10 | combo | time_axis | ok |
| 14100471_8 | plotly | plotly | dumbbell | two_period | ok |
| 14100471_9 | altair | excel | bubble | latest_period | ok |
| 16100011_2 | plotly | presentation | multi_line | time_axis | ok |
| 16100011_3 | matplotlib | grayscale | stacked_bar | latest_period | ok |
| 16100011_4 | seaborn | white, pastel, notebook | heatmap | time_axis | ok |
| 16100011_5 | altair | carbonwhite | ridgeline | window | ok |
| 16100011_6 | plotly | ggplot2 | rose | latest_period | ok |
| 16100011_7 | matplotlib | tableau-colorblind10 | bump | time_axis | ok |
| 16100011_8 | seaborn | whitegrid, bright, paper | diverging_bar | two_period | ok |
| 16100011_9 | altair | vox | dumbbell | latest_period | ok |
| 18100001_1 | seaborn | ticks, Paired, paper | line | time_axis | ok |
| 18100001_2 | altair | googlecharts | grouped_bar | latest_period | ok |
| 18100001_3 | plotly | plotly_white | bar | latest_period | ok |
| 18100001_5 | seaborn | white, pastel, notebook | bubble | latest_period | ok |
| 18100001_6 | altair | quartz | box | latest_period | ok |
| 18100001_7 | plotly | seaborn | candlestick | time_axis | ok |
| 18100001_8 | matplotlib | Solarize_Light2 | ridgeline | window | ok |
| 18100001_9 | matplotlib | grayscale | histogram | window | ok |
| 18100004_2 | plotly | plotly | heatmap | time_axis | ok |
| 18100004_3 | matplotlib | bmh | line | time_axis | ok |
| 18100004_4 | seaborn | white, muted, paper | bar | latest_period | ok |
| 18100004_5 | altair | carbong10 | histogram | latest_period | ok |
| 18100004_6 | plotly | simple_white | box | latest_period | ok |
| 18100004_7 | matplotlib | fast | dumbbell | latest_period | ok |
| 18100004_8 | seaborn | darkgrid, husl, notebook | bubble | latest_period | ok |
| 18100004_9 | altair | excel | bump | time_axis | ok |
| 18100205_2 | matplotlib | fast | bar | latest_period | ok |
| 18100205_3 | seaborn | darkgrid, husl, notebook | heatmap | time_axis | ok |
| 18100205_4 | altair | carbonwhite | scatter | latest_period | ok |
| 18100205_5 | plotly | plotly_white+xgridoff | box | latest_period | ok |
| 18100205_6 | matplotlib | default | radar | latest_period | ok |
| 18100205_7 | seaborn | darkgrid, Set2, paper | dumbbell | two_period | ok |
| 18100205_8 | altair | googlecharts | bump | time_axis | ok |
| 18100205_9 | plotly | none | histogram | latest_period | ok |
| 18100245_1 | plotly | ggplot2 | multi_line | time_axis | ok |
| 18100245_3 | seaborn | dark, colorblind, notebook | scatter | latest_period | ok |
| 18100245_4 | altair | ggplot2 | grouped_bar | time_axis | ok |
| 18100245_5 | plotly | plotly_white | map | latest_period | ok |
| 18100245_6 | matplotlib | ggplot | histogram | latest_period | ok |
| 18100245_7 | seaborn | ticks, dark, notebook | dumbbell | latest_period | ok |
| 18100245_8 | altair | latimes | diverging_bar | two_period | ok |
| 18100245_9 | matplotlib | fivethirtyeight | bubble | latest_period | ok |
| 18100266_1 | matplotlib | ggplot | multi_line | time_axis | ok |
| 18100266_2 | seaborn | ticks, dark, notebook | line | time_axis | ok |
| 18100266_4 | plotly | simple_white | heatmap | time_axis | ok |
| 18100266_5 | matplotlib | classic | diverging_bar | two_period | ok |
| 18100266_6 | seaborn | whitegrid, deep, notebook | ridgeline | window | ok |
| 18100266_7 | altair | powerbi | dumbbell | two_period | ok |
| 18100266_8 | plotly | presentation | radar | latest_period | ok |
| 18100266_9 | altair | ggplot2 | candlestick | time_axis | ok |
| 20100056_1 | altair | fivethirtyeight | line | time_axis | ok |
| 20100056_2 | plotly | plotly | pie | latest_period | ok |
| 20100056_3 | matplotlib | ggplot | stacked_bar | time_axis | ok |
| 20100056_5 | altair | ggplot2 | rose | time_axis | ok |
| 20100056_6 | plotly | simple_white | treemap | latest_period | ok |
| 20100056_7 | matplotlib | ggplot | bubble | latest_period | ok |
| 20100056_8 | seaborn | white, pastel, notebook | map | two_period | ok |
| 20100056_9 | seaborn | darkgrid, husl, notebook | ridgeline | window | ok |
| 20100085_1 | matplotlib | tableau-colorblind10 | stacked_bar | latest_period | ok |
| 20100085_2 | seaborn | dark, tab10, paper | heatmap | time_axis | ok |
| 20100085_3 | altair | quartz | pie | latest_period | ok |
| 20100085_4 | plotly | plotly_white+xgridoff | area | time_axis | ok |
| 20100085_5 | matplotlib | bmh | rose | time_axis | ok |
| 20100085_6 | seaborn | ticks, Paired, paper | waterfall | two_period | ok |
| 20100085_7 | altair | urbaninstitute | bubble | latest_period | ok |
| 20100085_8 | plotly | plotly | treemap | latest_period | ok |
| 23100079_1 | matplotlib | grayscale | line | time_axis | ok |
| 23100079_2 | seaborn | white, pastel, notebook | heatmap | time_axis | ok |
| 23100079_3 | altair | urbaninstitute | area | time_axis | ok |
| 23100079_4 | plotly | simple_white | bar | latest_period | ok |
| 23100079_5 | matplotlib | grayscale | combo | time_axis | ok |
| 23100079_6 | seaborn | whitegrid, bright, paper | histogram | window | ok |
| 23100079_7 | altair | googlecharts | rose | time_axis | ok |
| 23100079_8 | plotly | presentation | waterfall | time_axis | ok |
| 23100312_1 | seaborn | whitegrid, bright, paper | pie | latest_period | ok |
| 23100312_2 | altair | carbong10 | area | time_axis | ok |
| 23100312_3 | plotly | none | grouped_bar | time_axis | ok |
| 23100312_5 | seaborn | white, muted, paper | treemap | latest_period | ok |
| 23100312_6 | altair | default | waterfall | latest_period | ok |
| 23100312_7 | plotly | ggplot2 | bubble | latest_period | ok |
| 23100312_8 | matplotlib | petroff10 | dumbbell | two_period | ok |
| 23100312_9 | matplotlib | tableau-colorblind10 | ridgeline | window | ok |
| 24100050_1 | altair | excel | heatmap | time_axis | ok |
| 24100050_2 | plotly | presentation | area | time_axis | ok |
| 24100050_4 | seaborn | darkgrid, Set2, paper | pie | latest_period | ok |
| 24100050_5 | altair | fivethirtyeight | ridgeline | window | ok |
| 24100050_6 | plotly | plotly_white+xgridoff | bump | time_axis | ok |
| 24100050_7 | matplotlib | default | rose | latest_period | ok |
| 24100050_8 | seaborn | dark, colorblind, notebook | waterfall | two_period | ok |
| 24100050_9 | matplotlib | classic | funnel | latest_period | ok |
| 25100015_1 | plotly | seaborn | pie | latest_period | ok |
| 25100015_2 | matplotlib | Solarize_Light2 | multi_line | time_axis | ok |
| 25100015_3 | seaborn | whitegrid, deep, notebook | area | time_axis | ok |
| 25100015_5 | plotly | none | diverging_bar | time_axis | ok |
| 25100015_6 | matplotlib | Solarize_Light2 | histogram | window | ok |
| 25100015_7 | seaborn | dark, tab10, paper | map | two_period | ok |
| 25100015_8 | altair | carbonwhite | treemap | latest_period | ok |
| 25100015_9 | altair | vox | rose | time_axis | ok |
| 33100163_2 | matplotlib | fivethirtyeight | multi_line | time_axis | ok |
| 33100163_3 | seaborn | ticks, Paired, paper | heatmap | time_axis | ok |
| 33100163_4 | altair | ggplot2 | area | time_axis | ok |
| 33100163_5 | plotly | plotly_white | box | window | ok |
| 33100163_6 | matplotlib | classic | waterfall | time_axis | ok |
| 33100163_7 | seaborn | whitegrid, deep, notebook | histogram | window | ok |
| 33100163_8 | altair | quartz | candlestick | time_axis | ok |
| 33100163_9 | plotly | plotly | bump | time_axis | ok |
| 36100639_2 | altair | default | bar | latest_period | ok |
| 36100639_3 | plotly | plotly_white | grouped_bar | time_axis | ok |
| 36100639_4 | matplotlib | fast | area | time_axis | ok |
| 36100639_5 | seaborn | darkgrid, Set2, paper | bump | time_axis | ok |
| 36100639_6 | altair | powerbi | funnel | latest_period | ok |
| 36100639_7 | plotly | seaborn | combo | time_axis | ok |
| 36100639_8 | matplotlib | fast | rose | latest_period | ok |
| 36100639_9 | seaborn | whitegrid, deep, notebook | treemap | latest_period | ok |
