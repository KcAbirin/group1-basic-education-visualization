import streamlit as st

import chart_page as P
import content as C
import ui

P.header("heatmap")
(r1, p1), (r2, p2) = C.CHARTS["heatmap"]["files"]
st.markdown("#### 3a · Elementary cohort survival by region and school year")
P.pair(r1, p1, "Elementary cohort survival rate (%), 17 regions × SY 2015–16 to SY 2020–21.")
st.markdown("#### 3b · Correlation among the 13 indicators, SY 2016–17")
P.pair(r2, p2, "Spearman rank correlation across 17 regions, SY 2016–17.")
st.markdown("#### Reading the colour scales")
cols = st.columns(3, gap="medium")
for col, (title, body) in zip(cols, C.COLOUR_SCALES):
    with col:
        ui.card(ui.esc(title), f'<p class="muted">{ui.esc(body)}</p>')
P.reading("heatmap")
P.method_and_code("heatmap")
ui.footer()
