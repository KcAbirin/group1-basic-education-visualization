"""Cluster map (Seaborn clustermap).

Research question 4: Into what groups do the regions fall when clustered on
their standardized indicators, and what sets each group apart?

Matrix: 17 regions x 13 indicators for SY 2016-2017 (the only complete year).
Scaling: each indicator is converted to a z-score (mean 0, standard deviation 1)
         so that wide-ranging indicators such as senior high enrolment do not
         dominate the distances.
Clustering: hierarchical, Euclidean distance, Ward's linkage, on both rows
         (regions) and columns (indicators). The R version uses the same
         z-scores, distance and linkage (ward.D2 = Ward's method).
"""
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy.cluster.hierarchy import fcluster, linkage

from common import FIGURES, SOURCE_NOTE, load_data, save, set_style

set_style()
regions, _, _, labels = load_data()

cols = list(labels["column"])
snapshot = regions[regions["school_year"] == "2016-2017"].set_index("short_name")[cols]
assert snapshot.notna().all().all() and len(snapshot) == 17

# 1. Standardize each indicator (z-score, sample standard deviation like R's scale())
z = (snapshot - snapshot.mean()) / snapshot.std(ddof=1)
z.columns = list(labels["short_label"])

# 2. Cluster map with Ward's linkage on Euclidean distance
grid = sns.clustermap(
    z, method="ward", metric="euclidean", cmap="RdBu_r", center=0, vmin=-3, vmax=3,
    figsize=(12, 10), linewidths=0.4, linecolor="white",
    dendrogram_ratio=(0.16, 0.14), cbar_pos=(1.06, 0.3, 0.02, 0.35),
    cbar_kws={"label": "z-score"},
)
grid.ax_heatmap.set_xlabel("")
grid.ax_heatmap.set_ylabel("")
plt.setp(grid.ax_heatmap.get_xticklabels(), rotation=45, ha="right")
grid.figure.suptitle("Cluster Map of 17 Regions on 13 Standardized Education Indicators, SY 2016–2017",
                     fontsize=15, fontweight="bold", y=1.02)
grid.figure.text(0.01, -0.03, "Red = above the regional average; blue = below. Ward's linkage, Euclidean distance. "
                 + SOURCE_NOTE, fontsize=9, color="#555555")
save(grid.figure, "PY_04_clustermap.png")

# 3. Save cluster membership (cut the region tree into 3 groups) for the interpretation
groups = fcluster(linkage(z.values, method="ward", metric="euclidean"), t=3, criterion="maxclust")
pd.DataFrame({"region": z.index, "cluster": groups}).sort_values(["cluster", "region"]).to_csv(
    FIGURES.parent / "PY_04_cluster_membership.csv", index=False)
print("saved outputs/PY_04_cluster_membership.csv")
