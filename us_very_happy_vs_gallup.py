"""
US Very Happy (GSS) vs Current Life Satisfaction 7-10 (Gallup/WB)
===================================================================
Single y-axis chart comparing two measures of current life satisfaction:

  Gallup/WB: share of US adults rating current life 7–10 on a 0–10
             Cantril ladder (2009–2025)

  GSS: share of respondents answering "Very happy" to the general
       happiness question (1972–2024, wtssps-weighted counts from
       cross-tab)

  WVS/EVS (US, 1982–2017): share answering "very happy" (A008) and share
  rating life satisfaction 7–10 on its 1–10 scale (A170). Survey-weighted;
  1982 and 1990 from the European Values Study file (hollow markers).

All series are plotted as raw percentages on a shared axis. The gap
between them reflects the different thresholds each question sets for
a "positive" rating.

Data:  Data/gss_processed_excel.xls
       Data/wvs_evs_us.csv
       Data/Among-U.S.-Adults-Anticipated-Life-in-5-Years-Slumps-to-Record-Low-in-2025-.csv
Output: output/us_very_happy_vs_gallup.png
"""

import os
import pandas as pd
import matplotlib.pyplot as plt

OUT_DIR     = "output"
GSS_PATH    = "Data/gss_processed_excel.xls"
WVS_PATH    = "Data/wvs_evs_us.csv"
GALLUP_PATH = "Data/Among-U.S.-Adults-Anticipated-Life-in-5-Years-Slumps-to-Record-Low-in-2025-.csv"

os.makedirs(OUT_DIR, exist_ok=True)

BLUE   = "#2c7bb6"   # GSS
ORANGE = "#e08214"   # Gallup
RED    = "#d7191c"   # WVS very happy (counterpart to GSS)
PURPLE = "#6a3d9a"   # WVS life satisfaction 7–10 (counterpart to Gallup)

# ---------------------------------------------------------------------------
# 1. GSS % very happy
# ---------------------------------------------------------------------------

print("Loading GSS data…")
tables = pd.read_html(GSS_PATH)
t = tables[0]

gss_rows = []
for col in t.columns[1:]:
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
        gss_rows.append({"year": year, "pct_very_happy": 100 * very_happy / denom})
    except (ValueError, IndexError):
        pass

gss = pd.DataFrame(gss_rows).sort_values("year").reset_index(drop=True)
print(f"  GSS years: {gss['year'].min()}–{gss['year'].max()}")

# ---------------------------------------------------------------------------
# 2. Gallup current life 7-10
# ---------------------------------------------------------------------------

print("Loading Gallup data…")
raw = pd.read_csv(GALLUP_PATH)
raw.columns = ["year", "current_7_10", "future_8_10"]
raw["year"]         = pd.to_numeric(raw["year"], errors="coerce")
raw["current_7_10"] = pd.to_numeric(raw["current_7_10"].astype(str).str.replace("%", ""), errors="coerce")
gallup = raw[["year", "current_7_10"]].dropna().sort_values("year").reset_index(drop=True)
print(f"  Gallup years: {int(gallup['year'].min())}–{int(gallup['year'].max())}")

# ---------------------------------------------------------------------------
# 3. WVS / EVS
# ---------------------------------------------------------------------------

wvs = pd.read_csv(WVS_PATH).sort_values("year")

# ---------------------------------------------------------------------------
# 4. Plot — shared y-axis
# ---------------------------------------------------------------------------

fig, ax = plt.subplots(figsize=(11, 6))

ax.plot(
    gallup["year"], gallup["current_7_10"],
    color=ORANGE, lw=2.2, marker="o", ms=4,
    label="Gallup: current life rated 7–10",
    zorder=3,
)

ax.plot(
    gss["year"], gss["pct_very_happy"],
    color=BLUE, lw=2.2, marker="o", ms=4,
    label="GSS: % 'Very happy'",
    zorder=3,
)

for col, color, label in [
    ("share_ls_high", PURPLE, "World Values Survey: life satisfaction rated 7–10 (1–10 scale)"),
    ("share_very_happy", RED, "World Values Survey: % 'Very happy'"),
]:
    ax.plot(wvs["year"], wvs[col], color=color, lw=2.2, zorder=3, label=label)
    for src, face in [("WVS", color), ("EVS", "white")]:
        pts = wvs[wvs["source"] == src]
        ax.plot(pts["year"], pts[col], ls="none", marker="o", ms=5 if src == "EVS" else 4,
                color=color, markerfacecolor=face, zorder=4)

ax.axvline(x=2020, color="grey", lw=1.4, ls="--", alpha=0.5, zorder=2)

ax.set_xlabel("Year", fontsize=12)
ax.set_ylabel("Share (%)", fontsize=12)
ax.set_title(
    "US Life Satisfaction: Share Reporting High Current Wellbeing",
    fontsize=13, fontweight="bold",
)

all_vals = (list(gallup["current_7_10"]) + list(gss["pct_very_happy"])
            + list(wvs["share_ls_high"]) + list(wvs["share_very_happy"]))
ax.set_ylim(min(all_vals) - 3, max(all_vals) + 3)
ax.set_xlim(gss["year"].min() - 1, max(gss["year"].max(), gallup["year"].max()) + 1)

ax.legend(fontsize=9.5, framealpha=0.9, loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=2)
ax.grid(axis="y", ls="--", alpha=0.4)

plt.tight_layout()

y_top   = ax.get_ylim()[1]
y_range = ax.get_ylim()[1] - ax.get_ylim()[0]
ax.text(
    2020.15, y_top - y_range * 0.03,
    "COVID-19",
    rotation=90, va="top", ha="left",
    fontsize=9, color="grey", alpha=0.7,
)

out_path = os.path.join(OUT_DIR, "us_very_happy_vs_gallup.png")
plt.savefig(out_path, dpi=150, bbox_inches="tight")
plt.close()
print(f"Saved {out_path}")
