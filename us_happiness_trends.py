"""
US Happiness / Wellbeing Trends
================================
Plots two series of US happiness over time on a shared axis:

  1. GSS "general happiness" (1972–2024)
     Source: GSS cross-tab with wtssps weighting
     Scoring: Very happy = 9, Pretty happy = 6, Not too happy = 3
     Weighted average = sum(score * count) / sum(count)

  2. World Happiness Report – US life evaluation (2011–2025)
     Source: WHR 2026, Figure 2.1 data (3-year rolling averages,
     Cantril ladder 0–10)

  3. World Values Survey / European Values Study – US (1982–2017)
     Source: Data/wvs_evs_us.csv (survey-weighted means from the WVS Time Series
     1981–2022 and EVS Trend File 1981–2017 microdata; the 1982 and 1990 US surveys
     are in the EVS file, 1995 onward in the WVS file)
     a) Happiness, scored like the GSS: very happy = 9, quite happy = 6,
        not very / not at all happy = 3
     b) Life satisfaction, 1–10

All series are on (roughly) the same 0–10 scale, making a direct visual comparison
of the long-run decline in US happiness and the post-COVID recovery (or lack
thereof).

Data:  Data/gss_processed_excel.xls
       Data/WHR26_Data_Figure_2.1 (1).xlsx
       Data/wvs_evs_us.csv
Output: output/us_happiness_trends.png
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

OUT_DIR  = "output"
GSS_PATH = "Data/gss_processed_excel.xls"
WHR_PATH = "Data/WHR26_Data_Figure_2.1 (1).xlsx"
WVS_PATH = "Data/wvs_evs_us.csv"

os.makedirs(OUT_DIR, exist_ok=True)

# ---------------------------------------------------------------------------
# 1. Load GSS cross-tab
#    The file is an HTML-formatted spreadsheet from GSS Data Explorer.
#    Each column (after the first) encodes one survey year; the values at
#    tuple positions [2], [7], [8], [9] are year, very happy, pretty happy,
#    and not too happy (weighted counts).
# ---------------------------------------------------------------------------

print("Loading GSS data…")
tables   = pd.read_html(GSS_PATH)
gss_raw  = tables[0]

gss_rows = []
for col in gss_raw.columns[1:]:
    year_str = col[2]
    if year_str == "Total":
        continue
    try:
        year          = int(year_str)
        very_happy    = int(col[7])
        pretty_happy  = int(col[8])
        not_too_happy = int(col[9])
        denom         = very_happy + pretty_happy + not_too_happy
        if denom == 0:
            continue
        score = (very_happy * 9 + pretty_happy * 6 + not_too_happy * 3) / denom
        gss_rows.append({"year": year, "score": score})
    except (ValueError, IndexError):
        pass

gss = pd.DataFrame(gss_rows).sort_values("year").reset_index(drop=True)
print(f"  GSS years: {gss['year'].min()}–{gss['year'].max()}  ({len(gss)} data points)")

# ---------------------------------------------------------------------------
# 2. Load World Happiness Report – US only
# ---------------------------------------------------------------------------

print("Loading WHR data…")
whr_all = pd.read_excel(WHR_PATH, engine="openpyxl")
whr     = (
    whr_all[whr_all["Country name"] == "United States"]
    [["Year", "Life evaluation (3-year average)"]]
    .rename(columns={"Year": "year", "Life evaluation (3-year average)": "score"})
    .sort_values("year")
    .reset_index(drop=True)
)
print(f"  WHR years: {whr['year'].min()}–{whr['year'].max()}  ({len(whr)} data points)")

# ---------------------------------------------------------------------------
# 3. Load WVS / EVS – US
# ---------------------------------------------------------------------------

print("Loading WVS/EVS data…")
wvs = pd.read_csv(WVS_PATH).sort_values("year")
wvs["happy_score"] = (9 * wvs["share_very_happy"]
                      + 6 * (wvs["share_happy"] - wvs["share_very_happy"])
                      + 3 * wvs["share_unhappy"]) / 100
print(f"  WVS/EVS years: {', '.join(map(str, wvs['year']))}")

# ---------------------------------------------------------------------------
# 4. Plot
# ---------------------------------------------------------------------------

BLUE   = "#2c7bb6"   # GSS series  (consistent with project style)
ORANGE = "#e08214"   # WHR series
RED    = "#d7191c"   # WVS happiness
PURPLE = "#6a3d9a"   # WVS life satisfaction

fig, ax = plt.subplots(figsize=(11, 6))

# GSS trend
ax.plot(
    gss["year"], gss["score"],
    color=BLUE, lw=2.2, marker="o", ms=4,
    label="GSS (Not too happy = 3, Pretty happy = 6, Very happy = 9)",
    zorder=3,
)

# WHR trend
ax.plot(
    whr["year"], whr["score"],
    color=ORANGE, lw=2.2, marker="o", ms=4,
    label="World Happiness Report — US (3-year avg, Cantril ladder)",
    zorder=3,
)

# WVS / EVS trends (hollow markers = surveys from the EVS file)
for col, color, label in [
    ("happy_score", RED, "World Values Survey — happiness (Not very/not at all = 3, Quite = 6, Very = 9)"),
    ("life_sat", PURPLE, "World Values Survey — life satisfaction (1–10)"),
]:
    ax.plot(wvs["year"], wvs[col], color=color, lw=2.2, zorder=3, label=label)
    for src, face in [("WVS", color), ("EVS", "white")]:
        pts = wvs[wvs["source"] == src]
        ax.plot(pts["year"], pts[col], ls="none", marker="o", ms=5 if src == "EVS" else 4,
                color=color, markerfacecolor=face, zorder=4)

# COVID-19 reference line (label placed after tight_layout so ylim is stable)
ax.axvline(x=2020, color=BLUE, lw=1.4, ls="--", alpha=0.55, zorder=2)

ax.set_xlabel("Year", fontsize=12)
ax.set_ylabel("Average happiness / life evaluation", fontsize=12)
ax.set_title(
    "US Happiness Over Time: GSS, World Values Survey, and World Happiness Report",
    fontsize=13, fontweight="bold",
)

x_max = max(gss["year"].max(), whr["year"].max()) + 1
ax.set_xlim(gss["year"].min() - 1, x_max)

ax.legend(fontsize=9.5, framealpha=0.9, loc="lower left")
ax.grid(axis="y", ls="--", alpha=0.4)

plt.tight_layout()

# Place COVID label after layout so ylim is stable
y_top = ax.get_ylim()[1]
ax.text(
    2020.15, y_top - (ax.get_ylim()[1] - ax.get_ylim()[0]) * 0.03,
    "COVID-19",
    rotation=90, va="top", ha="left",
    fontsize=9, color=BLUE, alpha=0.7,
)

out_path = os.path.join(OUT_DIR, "us_happiness_trends.png")
plt.savefig(out_path, dpi=150, bbox_inches="tight")
plt.close()
print(f"Saved {out_path}")
