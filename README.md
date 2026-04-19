# us-happiness-wellbeing-trends

Code for the charts in [this post](https://mattsclancy.github.io/2026/04/19/us-happiness-wellbeing-trends.html) on the long-run decline in US happiness and wellbeing, documented across multiple surveys and measures.

## Scripts

| Script | Chart |
|--------|-------|
| `us_happiness_trends.py` | GSS weighted happiness score vs World Happiness Report US life evaluation (1972–2025) |
| `us_very_happy_vs_gallup.py` | Share reporting "Very happy" (GSS) vs share rating current life 7–10 (Gallup), shared y-axis |
| `us_goodlife_vs_gallup_future.py` | Share agreeing standard of living will improve (GSS goodlife) vs share rating anticipated life in 5 years 8–10 (Gallup), dual y-axis |

## Data

| File | Source |
|------|--------|
| `Data/gss_processed_excel.xls` | GSS Data Explorer cross-tab: `happy` × `year`, wtssps-weighted |
| `Data/processed_excel_goodlife.xls` | GSS Data Explorer cross-tab: `goodlife` × `year`, wtssps-weighted |
| `Data/WHR26_Data_Figure_2.1 (1).xlsx` | World Happiness Report 2026, Figure 2.1 data download |
| `Data/Among-U.S.-Adults-Anticipated-Life-in-5-Years-Slumps-to-Record-Low-in-2025-.csv` | Gallup/Wellbeing Index: current life (% rated 7–10) and anticipated life in 5 years (% rated 8–10), 2009–2025 |

To replicate the GSS cross-tabs, go to [gssdataexplorer.norc.org](https://gssdataexplorer.norc.org/), select the relevant variable (`happy` or `goodlife`), cross by `year`, apply `wtssps` as the weight, and export as Excel.

## Requirements

```
pip install pandas openpyxl lxml matplotlib
```

Python 3.9+. Run scripts from the project root (`US Happiness : Wellbeing trends/`).
