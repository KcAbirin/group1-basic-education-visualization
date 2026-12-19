import pandas as pd
import streamlit as st

import chart_page as P
import content as C
import ui

P.header("cluster")
r, py = C.CHARTS["cluster"]["files"][0]
P.pair(r, py, "Regions × indicators, z-scores for SY 2016–17, Ward's linkage on Euclidean distance.", r_tool="pheatmap")
P.reading("cluster")

st.markdown("#### Cluster membership")
rm = pd.read_csv(ui.OUT / "R_04_cluster_membership.csv")
pm = pd.read_csv(ui.OUT / "PY_04_cluster_membership.csv")
same = {frozenset(g.region) for _, g in rm.groupby(rm.columns[1])} == {frozenset(g.region) for _, g in pm.groupby("cluster")}
rows = [(k, v[0], v[1]) for k, v in C.CLUSTER_NAMES.items()]
ui.html_table(pd.DataFrame(rows, columns=["Group", "Regions", "Profile"]), wrap_cols=("Regions", "Profile"))
st.caption(("R (cutree) and Python (fcluster) put the same regions in the same three groups. "
            if same else "R and Python groups differ; check outputs/. ")
           + "The tools number the groups differently, so groups are compared as sets of regions.")
P.method_and_code("cluster")
ui.footer()
