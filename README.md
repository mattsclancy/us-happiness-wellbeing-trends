# us-happiness-wellbeing-trends

Code for the charts in [this post](https://mattsclancy.github.io/2026/04/19/us-happiness-wellbeing-trends.html) on the long-run decline in US happiness and wellbeing, documented across multiple surveys and measures.

## Scripts

| Script | Chart |
|--------|-------|
| `us_happiness_trends.py` | GSS weighted happiness score, World Values Survey happiness score and life satisfaction, and World Happiness Report US life evaluation (1972–2025) |
| `us_very_happy_vs_gallup.py` | Share reporting "Very happy" (GSS and World Values Survey), share rating current life 7–10 (Gallup), and share rating life satisfaction 7–10 (World Values Survey), shared y-axis |
| `us_unhappy_share.py` | Share "not too happy" (GSS) vs share "not very / not at all happy" (World Values Survey), shared y-axis |
| `us_goodlife_vs_gallup_future.py` | Share agreeing standard of living will improve (GSS goodlife) vs share rating anticipated life in 5 years 8–10 (Gallup), dual y-axis |

## Data

| File | Source |
|------|--------|
| `Data/gss_processed_excel.xls` | GSS Data Explorer cross-tab: `happy` × `year`, wtssps-weighted |
| `Data/processed_excel_goodlife.xls` | GSS Data Explorer cross-tab: `goodlife` × `year`, wtssps-weighted |
| `Data/wvs_evs_us.csv` | US survey-weighted means from the WVS Time Series 1981–2022 (worldvaluessurvey.org) and EVS Trend File 1981–2017 (GESIS ZA7503) microdata: `life_sat` = mean of A170 (1–10); `share_ls_high` = % rating A170 7–10; `share_very_happy`, `share_happy` (very + quite), `share_unhappy` (not very + not at all) from A008; weight S017; negative codes dropped. 1982 and 1990 surveys are from the EVS file, 1995 onward from the WVS file. The microdata require registration and are not included; the aggregation script is `build_ivs.py` in the companion US Happiness Outlier project. |
| `Data/WHR26_Data_Figure_2.1 (1).xlsx` | World Happiness Report 2026, Figure 2.1 data download |
| `Data/Among-U.S.-Adults-Anticipated-Life-in-5-Years-Slumps-to-Record-Low-in-2025-.csv` | Gallup/Wellbeing Index: current life (% rated 7–10) and anticipated life in 5 years (% rated 8–10), 2009–2025 |

To replicate the GSS cross-tabs, go to [gssdataexplorer.norc.org](https://gssdataexplorer.norc.org/), select the relevant variable (`happy` or `goodlife`), cross by `year`, apply `wtssps` as the weight, and export as Excel.

## Requirements

```
pip install pandas openpyxl lxml matplotlib
```

Python 3.9+. Run scripts from the project root (`US Happiness : Wellbeing trends/`).
