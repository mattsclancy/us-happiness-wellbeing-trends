"""
Share of Americans who are unhappy: GSS vs World Values Survey
===============================================================
  1. GSS (1972–2024): % answering "not too happy" to
     "Taken all together, how would you say things are these days — would you say
     that you are very happy, pretty happy, or not too happy?"
     Source: Data/gss_processed_excel.xls (wtssps-weighted cross-tab)

  2. World Values Survey / European Values Study – US (1982–2017):
     % answering "not very happy" or "not at all happy" to
     "Taking all things together, would you say you are: very happy, quite happy,
     not very happy, not at all happy?"
     Source: Data/wvs_evs_us.csv (survey-weighted; 1982 and 1990 from the EVS
     file, hollow markers; 1995 onward from the WVS file)

The two are separate surveys with different samples and wording, so levels are not
directly comparable; the chart shares one percentage axis.

Output: output/us_unhappy_share.png
"""

import os
import pandas as pd
import matplotlib.pyplot as plt

OUT_DIR = "output"
GSS_PATH = "Data/gss_processed_excel.xls"
WVS_PATH = "Data/wvs_evs_us.csv"
BLUE, RED = "#2c7bb6", "#d7191c"
os.makedirs(OUT_DIR, exist_ok=True)

# GSS cross-tab: tuple positions [2], [7], [8], [9] = year, very, pretty, not too happy
gss_raw = pd.read_html(GSS_PATH)[0]
rows = []
for col in gss_raw.columns[1:]:
    try:
        year = int(col[2])
        very, pretty, not_too = int(col[7]), int(col[8]), int(col[9])
    except (ValueError, IndexError):
        continue
    denom = very + pretty + not_too
    if denom:
        rows.append({"year": year, "share": 100 * not_too / denom})
gss = pd.DataFrame(rows).sort_values("year")
wvs = pd.read_csv(WVS_PATH).sort_values("year")
print(f"GSS {gss['year'].min()}–{gss['year'].max()} ({len(gss)} surveys); WVS/EVS {', '.join(map(str, wvs['year']))}")

fig, ax = plt.subplots(figsize=(11, 6))
ax.plot(gss["year"], gss["share"], color=BLUE, lw=2.2, marker="o", ms=4, zorder=3,
        label='GSS — "not too happy"')
ax.plot(wvs["year"], wvs["share_unhappy"], color=RED, lw=2.2, zorder=3,
        label='World Values Survey — "not very happy" or "not at all happy"')
for src, face in [("WVS", RED), ("EVS", "white")]:
    pts = wvs[wvs["source"] == src]
    ax.plot(pts["year"], pts["share_unhappy"], ls="none", marker="o", ms=5 if src == "EVS" else 4,
            color=RED, markerfacecolor=face, zorder=4)
ax.axvline(x=2020, color="grey", lw=1.4, ls="--", alpha=0.5, zorder=2)

ax.set_xlabel("Year", fontsize=12)
ax.set_ylabel("Share of respondents (%)", fontsize=12)
ax.set_title("Share of Americans Who Say They Are Unhappy: GSS vs World Values Survey",
             fontsize=13, fontweight="bold")
ax.set_ylim(0, None)
ax.set_xlim(gss["year"].min() - 1, gss["year"].max() + 1)
ax.legend(fontsize=9.5, framealpha=0.9, loc="upper left")
ax.grid(axis="y", ls="--", alpha=0.4)
plt.tight_layout()
y0, y1 = ax.get_ylim()
ax.text(2019.85, y0 + (y1 - y0) * 0.03, "COVID-19", rotation=90, va="bottom", ha="right",
        fontsize=9, color="grey", alpha=0.8)
out = os.path.join(OUT_DIR, "us_unhappy_share.png")
plt.savefig(out, dpi=150, bbox_inches="tight")
plt.close()
print(f"Saved {out}")
