"""Scatterplot: elementary cohort survival rate vs Grade 6 NAT score (Seaborn).

Research question 1: Do regions with higher cohort survival rates also have
higher NAT scores, and which regions depart from this pattern?

Only SY 2015-2016 and SY 2016-2017 have BOTH indicators for all 17 regions,
so the chart has 34 points. NAT scores are compared within each school year
(the test changed after SY 2014-2015), so each year gets its own colour and
its own linear trend line.
"""
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import pearsonr

from common import YEAR_COLORS, SOURCE_NOTE, load_data, save, set_style

set_style()
regions, _, _, _ = load_data()

# 1. Keep the two school years that have both variables, drop any empty cells
years = list(YEAR_COLORS)
data = regions[regions["school_year"].isin(years)].dropna(subset=["csr_elementary", "nat_g6_overall"])
assert len(data) == 34, f"expected 34 points, got {len(data)}"

# 2. Pearson correlation per school year, shown in the legend
r_text = {}
for sy in years:
    d = data[data["school_year"] == sy]
    r, p = pearsonr(d["csr_elementary"], d["nat_g6_overall"])
    r_text[sy] = f"SY {sy} (r = {r:.2f})"
data = data.assign(year_label=data["school_year"].map(r_text))

fig, ax = plt.subplots(figsize=(10, 6.5))

# 3. Points: one per region per school year
sns.scatterplot(
    data=data, x="csr_elementary", y="nat_g6_overall",
    hue="year_label", style="year_label",
    palette={r_text[sy]: YEAR_COLORS[sy] for sy in years},
    markers={r_text[years[0]]: "o", r_text[years[1]]: "s"},
    s=90, edgecolor="white", linewidth=0.8, ax=ax,
)

# 4. Linear trend line for each school year (no confidence band, to keep it readable)
for sy in years:
    sns.regplot(
        data=data[data["school_year"] == sy], x="csr_elementary", y="nat_g6_overall",
        scatter=False, ci=None, color=YEAR_COLORS[sy],
        line_kws={"linestyle": "--", "linewidth": 1.4}, ax=ax,
    )

# 5. Label the regions discussed in the interpretation
to_label = {
    ("ARMM/BARMM", "2015-2016"), ("ARMM/BARMM", "2016-2017"),
    ("XIII - Caraga", "2015-2016"), ("XIII - Caraga", "2016-2017"),
    ("IV-A CALABARZON", "2016-2017"), ("VII - Central Visayas", "2016-2017"),
}
for _, row in data.iterrows():
    if (row["region"], row["school_year"]) in to_label:
        ax.annotate(row["short_name"], (row["csr_elementary"], row["nat_g6_overall"]),
                    xytext=(6, 4), textcoords="offset points", fontsize=10)

ax.set_title("Elementary Cohort Survival Rate vs Grade 6 NAT Score, by Region")
ax.set_xlabel("Elementary cohort survival rate (%)")
ax.set_ylabel("Grade 6 NAT mean percentage score (%)")
ax.legend(title="School year", loc="lower left", frameon=True)
fig.text(0.01, -0.02, "17 regions × 2 school years = 34 points. Dashed lines: linear fit per school year. "
         + SOURCE_NOTE, fontsize=9, color="#555555")

save(fig, "PY_01_scatterplot.png")
