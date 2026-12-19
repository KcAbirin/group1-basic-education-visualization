"""Heatmaps (Seaborn).

Research question 3: Which regions and years stand out as high or low, and
which indicators are most strongly correlated?

03a: region x school year matrix of elementary cohort survival rates.
03b: Spearman correlation matrix of the 13 indicators for SY 2016-2017, the
     only school year in which every indicator is available for all 17
     regions. Spearman (rank) correlation is used because n = 17 and a few
     regions (e.g. BARMM) are extreme; ranks are less affected by them.
"""
import matplotlib.pyplot as plt
import seaborn as sns

from common import REGION_ORDER, SOURCE_NOTE, load_data, save, set_style, short_year

set_style()
regions, _, _, labels = load_data()
short = dict(zip(regions["region"], regions["short_name"]))

# ---------------- 03a: survival rate by region and school year ----------------
YEARS = ["2015-2016", "2016-2017", "2017-2018", "2018-2019", "2019-2020", "2020-2021"]
matrix = (regions[regions["school_year"].isin(YEARS)]
          .pivot(index="region", columns="school_year", values="csr_elementary")
          .reindex(index=REGION_ORDER, columns=YEARS))
matrix.index = [short[r] for r in matrix.index]
matrix.columns = [short_year(c) for c in matrix.columns]

fig, ax = plt.subplots(figsize=(9, 9))
sns.heatmap(matrix, annot=True, fmt=".1f", cmap="YlGnBu", linewidths=0.5, linecolor="white",
            cbar_kws={"label": "Elementary cohort survival rate (%)"}, ax=ax)
ax.set_title("Elementary Cohort Survival Rate by Region and School Year")
ax.set_xlabel("School year")
ax.set_ylabel("Region")
fig.text(0.01, -0.02, "Darker = more students reach Grade 6. " + SOURCE_NOTE, fontsize=9, color="#555555")
save(fig, "PY_03a_heatmap_survival.png")

# ---------------- 03b: correlation among the 13 indicators ----------------
cols = list(labels["column"])
snapshot = regions[regions["school_year"] == "2016-2017"].set_index("region")[cols]
assert snapshot.notna().all().all() and len(snapshot) == 17, "SY 2016-2017 should be complete"
corr = snapshot.corr(method="spearman")
corr.index = corr.columns = list(labels["short_label"])

fig, ax = plt.subplots(figsize=(11, 9.5))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="BrBG", vmin=-1, vmax=1, center=0,
            linewidths=0.5, linecolor="white", annot_kws={"size": 9},
            cbar_kws={"label": "Spearman correlation (ρ)"}, ax=ax)
ax.set_title("Spearman Correlation Among the 13 Education Indicators, SY 2016–2017")
ax.set_xlabel("")
ax.set_ylabel("")
plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
fig.text(0.01, -0.04, "n = 17 regions. Green = move together; brown = move in opposite directions. "
         + SOURCE_NOTE, fontsize=9, color="#555555")
save(fig, "PY_03b_heatmap_correlation.png")
