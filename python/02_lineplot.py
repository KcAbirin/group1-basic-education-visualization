"""Line plot: elementary cohort survival rate over time, by region (Seaborn).

Research question 2: How did survival rates change in each region from
SY 2015-2016 to SY 2020-2021, and did SY 2020-2021 differ?

Seventeen lines in one chart cannot be read, so the regions are split into
three panels by island group. Each region is labelled at the end of its
line, and the national rate is drawn as a dashed black reference line.
"""
import matplotlib.pyplot as plt
import seaborn as sns

from common import ISLAND_ORDER, SOURCE_NOTE, load_data, save, set_style, short_year, spread_labels

set_style()
regions, national, lookup, _ = load_data()

VAR = "csr_elementary"
YEARS = ["2015-2016", "2016-2017", "2017-2018", "2018-2019", "2019-2020", "2020-2021"]
Y_LOW, Y_HIGH = 35, 103

# 1. Keep the years with survival data; x is the position of the school year (ordered)
data = regions[regions["school_year"].isin(YEARS)].dropna(subset=[VAR]).copy()
data["x"] = data["school_year"].map({sy: i for i, sy in enumerate(YEARS)})
nat = national[national["school_year"].isin(YEARS)].copy()
nat["x"] = nat["school_year"].map({sy: i for i, sy in enumerate(YEARS)})
colors = dict(zip(lookup["short_name"], lookup["color"]))

fig, axes = plt.subplots(1, 3, figsize=(16, 6.2), sharey=True)

for ax, island in zip(axes, ISLAND_ORDER):
    sub = data[data["island_group"] == island]

    # 2. One line per region in this island group
    sns.lineplot(data=sub, x="x", y=VAR, hue="short_name", palette=colors,
                 marker="o", linewidth=2, markersize=6, legend=False, ax=ax)
    # 3. National reference line
    sns.lineplot(data=nat, x="x", y=VAR, color="black", linestyle="--",
                 linewidth=1.6, legend=False, ax=ax)

    # 4. Direct labels at the end of each line (nudged apart so they do not overlap)
    last = sub[sub["school_year"] == YEARS[-1]].sort_values(VAR)
    names = list(last["short_name"]) + ["Philippines"]
    ends = list(last[VAR]) + [float(nat.loc[nat["school_year"] == YEARS[-1], VAR].iloc[0])]
    placed = spread_labels(ends, min_gap=2.6, low=Y_LOW, high=Y_HIGH - 1)
    for name, y in zip(names, placed):
        ax.text(len(YEARS) - 1 + 0.12, y, name, va="center", fontsize=9.5,
                color="black" if name == "Philippines" else colors[name],
                fontweight="bold" if name == "Philippines" else "normal")

    ax.set_title(island)
    ax.set_xticks(range(len(YEARS)))
    ax.set_xticklabels([short_year(sy) for sy in YEARS], rotation=40, ha="right")
    ax.set_xlim(-0.3, len(YEARS) + 1.4)
    ax.set_ylim(Y_LOW, Y_HIGH)
    ax.set_xlabel("School year")
    ax.set_ylabel("Elementary cohort survival rate (%)" if island == "Luzon" else "")

fig.suptitle("Elementary Cohort Survival Rate by Region, SY 2015–2016 to SY 2020–2021",
             fontsize=15, fontweight="bold", y=1.02)
fig.text(0.01, -0.12, "Dashed black line: Philippines (national rate). " + SOURCE_NOTE,
         fontsize=9, color="#555555")

save(fig, "PY_02_lineplot.png")
