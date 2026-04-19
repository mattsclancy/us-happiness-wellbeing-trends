"""
US Future Optimism: GSS Goodlife vs Gallup Future Life 8-10
============================================================
Dual y-axis chart comparing two measures of future optimism:

  Left axis  — Gallup/WB: share of US adults rating anticipated life
               in 5 years as 8–10 on a 0–10 Cantril ladder (2009–2025)

  Right axis — GSS: share of respondents agreeing or strongly agreeing
               that their standard of living will improve (goodlife),
               by year (1987–2024, wtssps-weighted counts from cross-tab)

Data:  Data/processed_excel_goodlife.xls
       Data/Among-U.S.-Adults-Anticipated-Life-in-5-Years-Slumps-to-Record-Low-in-2025-.csv
Output: output/us_goodlife_vs_gallup_future.png
"""

import os
import pandas as pd
import matplotlib.pyplot as plt

OUT_DIR       = "output"
GOODLIFE_PATH = "Data/processed_excel_goodlife.xls"
GALLUP_PATH   = "Data/Among-U.S.-Adults-Anticipated-Life-in-5-Years-Slumps-to-Record-Low-in-2025-.csv"

os.makedirs(OUT_DIR, exist_ok=True)

BLUE   = "#2c7bb6"   # GSS (right axis)
ORANGE = "#e08214"   # Gallup (left axis)

# ---------------------------------------------------------------------------
# 1. GSS % goodlife (agree + strongly agree)
# ---------------------------------------------------------------------------

print("Loading GSS goodlife data…")
tables = pd.read_html(GOODLIFE_PATH)
t = tables[0]

gss_rows = []
for col in t.columns[1:]:
    year_str = col[2]
    if year_str == "Total":
        continue
    try:
        year           = int(year_str)
        strongly_agree = int(col[7])
        agree          = int(col[8])
        neither        = int(col[9])
        disagree       = int(col[10])
        strongly_dis   = int(col[11])
        denom = strongly_agree + agree + neither + disagree + strongly_dis
        if denom == 0:
            continue
        pct = 100 * (strongly_agree + agree) / denom
        gss_rows.append({"year": year, "pct_goodlife": pct})
    except (ValueError, IndexError):
        pass

gss = pd.DataFrame(gss_rows).sort_values("year").reset_index(drop=True)
print(f"  GSS years: {gss['year'].min()}–{gss['year'].max()}")

# ---------------------------------------------------------------------------
# 2. Gallup future life 8-10
# ---------------------------------------------------------------------------

print("Loading Gallup data…")
raw = pd.read_csv(GALLUP_PATH)
raw.columns = ["year", "current_7_10", "future_8_10"]
raw["year"]        = pd.to_numeric(raw["year"], errors="coerce")
raw["future_8_10"] = pd.to_numeric(raw["future_8_10"].astype(str).str.replace("%", ""), errors="coerce")
gallup = raw[["year", "future_8_10"]].dropna().sort_values("year").reset_index(drop=True)
print(f"  Gallup years: {int(gallup['year'].min())}–{int(gallup['year'].max())}")

# ---------------------------------------------------------------------------
# 3. Plot — dual y-axis
# ---------------------------------------------------------------------------

fig, ax_left = plt.subplots(figsize=(11, 6))
ax_right = ax_left.twinx()

ax_left.plot(
    gallup["year"], gallup["future_8_10"],
    color=ORANGE, lw=2.2, marker="o", ms=4,
    label="Gallup: anticipated life in 5 yrs rated 8–10 (left axis)",
    zorder=3,
)

ax_right.plot(
    gss["year"], gss["pct_goodlife"],
    color=BLUE, lw=2.2, marker="o", ms=4,
    label="GSS: % agree standard of living will improve (right axis)",
    zorder=3,
)

ax_left.axvline(x=2020, color="grey", lw=1.4, ls="--", alpha=0.5, zorder=2)

ax_left.set_xlabel("Year", fontsize=12)
ax_left.set_ylabel("Anticipated life rated 8–10 (%)", fontsize=12, color=ORANGE)
ax_right.set_ylabel("'Goodlife' agree or strongly agree (%)", fontsize=12, color=BLUE)

ax_left.tick_params(axis="y", labelcolor=ORANGE)
ax_right.tick_params(axis="y", labelcolor=BLUE)

left_min  = gallup["future_8_10"].min() - 2
left_max  = gallup["future_8_10"].max() + 2
right_min = gss["pct_goodlife"].min() - 2
right_max = gss["pct_goodlife"].max() + 2
ax_left.set_ylim(left_min, left_max)
ax_right.set_ylim(right_min, right_max)

ax_left.set_xlim(gss["year"].min() - 1, max(gss["year"].max(), gallup["year"].max()) + 1)

ax_left.set_title(
    "US Future Optimism: Anticipated Life Rated High",
    fontsize=13, fontweight="bold",
)

ax_left.grid(axis="y", ls="--", alpha=0.4)

lines_left,  labels_left  = ax_left.get_legend_handles_labels()
lines_right, labels_right = ax_right.get_legend_handles_labels()
ax_left.legend(lines_left + lines_right, labels_left + labels_right,
               fontsize=9.5, framealpha=0.9, loc="lower left")

plt.tight_layout()

y_top   = ax_left.get_ylim()[1]
y_range = ax_left.get_ylim()[1] - ax_left.get_ylim()[0]
ax_left.text(
    2020.15, y_top - y_range * 0.03,
    "COVID-19",
    rotation=90, va="top", ha="left",
    fontsize=9, color="grey", alpha=0.7,
)

out_path = os.path.join(OUT_DIR, "us_goodlife_vs_gallup_future.png")
plt.savefig(out_path, dpi=150, bbox_inches="tight")
plt.close()
print(f"Saved {out_path}")
