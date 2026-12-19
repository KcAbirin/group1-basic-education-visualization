"""Group 1 dashboard. Run from the repository root:  streamlit run app/streamlit_app.py"""
import streamlit as st

import ui

st.set_page_config(page_title="Group 1 · Basic Education Across PH Regions", page_icon=":material/school:",
                   layout="wide", initial_sidebar_state="expanded")

if "light_mode" not in st.session_state:
    st.session_state.light_mode = False

pages = {
    "Study": [
        st.Page("views/overview.py", title="Overview", icon=":material/space_dashboard:", default=True),
    ],
    "Data": [
        st.Page("views/dataset.py", title="Dataset", icon=":material/table_chart:"),
        st.Page("views/preparation.py", title="Data preparation", icon=":material/cleaning_services:"),
        st.Page("views/exploratory.py", title="Exploratory analysis", icon=":material/query_stats:"),
    ],
    "Visualizations": [
        st.Page("views/scatterplot.py", title="Scatterplot", icon=":material/scatter_plot:"),
        st.Page("views/lineplot.py", title="Line plot", icon=":material/show_chart:"),
        st.Page("views/heatmap.py", title="Heatmap", icon=":material/grid_on:"),
        st.Page("views/clustermap.py", title="Cluster map", icon=":material/account_tree:"),
    ],
    "Results": [
        st.Page("views/r_vs_python.py", title="R vs Python", icon=":material/compare_arrows:"),
        st.Page("views/findings.py", title="Findings and conclusion", icon=":material/lightbulb:"),
        st.Page("views/challenges.py", title="Challenges", icon=":material/construction:"),
        st.Page("views/references.py", title="References", icon=":material/menu_book:"),
    ],
}

nav = st.navigation(pages, position="sidebar")

st.logo(str(ui.ROOT / "app" / "assets" / "logo.svg"), size="large")

with st.sidebar:
    st.toggle("Light mode", key="light_mode")
    st.caption("SY 2014–15 to SY 2020–21 · 17 regions · 13 indicators")

ui.inject_css()
nav.run()
