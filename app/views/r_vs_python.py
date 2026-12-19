import pandas as pd
import streamlit as st

import content as C
import ui

ui.page_header("Results", "R vs Python",
               "Research question 5 asks how ggplot2 and Seaborn differ when producing the same four charts. "
               "Both tools read the same processed CSV and the same region lookup, so any difference is in the "
               "code and the look, not the numbers.")
ui.rq_box(5, C.RESEARCH_QUESTIONS[4])

ui.kpis([
    ("Charts built in each tool", "5", "Scatterplot, line plot, two heatmaps, cluster map", "", ""),
    ("Spearman correlations", "identical", "Largest R–Python difference 2.2 × 10⁻¹⁶", "match", "up"),
    ("Cluster groups", "identical", "Same three sets of regions from ward.D2 and ward", "match", "up"),
    ("Extra package needed", "pheatmap", "ggplot2 has no built-in clustered heatmap", "R only", "flat"),
])

st.markdown("#### Chart by chart")
ui.html_table(pd.DataFrame(C.TOOL_ROWS, columns=["Chart", "ggplot2 (R)", "Seaborn (Python)", "What differed"]),
              wrap_cols=("What differed",))

st.markdown("#### Code size")
rows = []
for key in ["scatter", "line", "heatmap", "cluster"]:
    ch = C.CHARTS[key]

    def count(p):
        return sum(1 for line in (ui.ROOT / p).read_text(encoding="utf-8").splitlines()
                   if line.strip() and not line.strip().startswith("#"))
    rows.append({"Chart": ch["name"], "R script": ch["r_script"], "R lines": count(ch["r_script"]),
                 "Python script": ch["py_script"], "Python lines": count(ch["py_script"])})
ui.html_table(pd.DataFrame(rows))
st.caption("Non-blank, non-comment lines. Shared settings (paths, colours, region order, label spacing) are in "
           "r/common.R and python/common.py and are not counted here.")

st.markdown("#### Comparison notes")
cols = st.columns(2)
for i, (title, body) in enumerate(C.TOOL_NOTES):
    with cols[i % 2]:
        ui.card(ui.esc(title), f'<p class="muted">{ui.esc(body)}</p>')

st.markdown("#### Strengths and limitations")
cols = st.columns(2, gap="medium")
for col, (tool, plus, minus) in zip(cols, C.STRENGTHS):
    with col:
        ui.card(ui.esc(tool),
                '<p class="kicker" style="margin:0.2rem 0">Strengths</p><ul style="margin-top:0">'
                + "".join(f"<li>{ui.esc(x)}</li>" for x in plus) + "</ul>"
                + '<p class="kicker" style="margin:0.6rem 0 0.2rem;color:var(--down)">Limitations</p><ul style="margin-top:0">'
                + "".join(f"<li>{ui.esc(x)}</li>" for x in minus) + "</ul>")
ui.takeaway(C.SUITABILITY, "Suitability for this case study")

st.markdown("#### Same chart, two tools")
pick = st.segmented_control("Chart", ["Scatterplot", "Line plot", "Heatmap 3a", "Heatmap 3b", "Cluster map"],
                            default="Scatterplot")
files = {"Scatterplot": C.CHARTS["scatter"]["files"][0], "Line plot": C.CHARTS["line"]["files"][0],
         "Heatmap 3a": C.CHARTS["heatmap"]["files"][0], "Heatmap 3b": C.CHARTS["heatmap"]["files"][1],
         "Cluster map": C.CHARTS["cluster"]["files"][0]}
r, py = files[pick or "Scatterplot"]
a, b = st.columns(2, gap="medium")
with a:
    ui.figure(r, "R · pheatmap" if pick == "Cluster map" else "R · ggplot2", r)
with b:
    ui.figure(py, "Python · Seaborn", py)
ui.footer()
