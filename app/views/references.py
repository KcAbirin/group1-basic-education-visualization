import re

import streamlit as st

import content as C
import ui

ui.page_header("Results", "References", "APA 7th edition.")
items = []
for ref in C.REFERENCES:
    ref = re.sub(r"(https?://\S+)", r'<a href="\1" target="_blank" style="color:var(--accent)">\1</a>', ref)
    items.append(f'<p style="padding-left:2em;text-indent:-2em;margin:0 0 0.8rem">{ref}</p>')
st.markdown(f'<div class="card">{"".join(items)}</div>', unsafe_allow_html=True)

st.markdown("#### Software")
ui.html_table(__import__("pandas").DataFrame([
    ("R", "4.3.3", "ggplot2 3.4.4, pheatmap 1.0.12, dplyr, tidyr, readr, scales, RColorBrewer"),
    ("Python", "3.13", "seaborn 0.13.2, matplotlib 3.11, pandas 3.0, scipy"),
    ("Dashboard", "Streamlit 1.68", "plotly for the interactive extras"),
], columns=["Tool", "Version", "Packages"]), wrap_cols=("Packages",))
ui.footer()
