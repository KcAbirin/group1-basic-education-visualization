import streamlit as st

import content as C
import ui

ui.page_header("Results", "Challenges",
               "Problems met while building the dataset and the charts, and how each was handled.")
cols = st.columns(2, gap="medium")
for i, (title, body) in enumerate(C.CHALLENGES):
    with cols[i % 2]:
        ui.card(ui.esc(title), f'<p class="muted">{ui.esc(body)}</p>')
st.markdown("#### Limitations")
st.markdown('<div class="card"><ul style="margin:0;padding-left:1.1rem">'
            "<li>Regional averages hide differences among divisions, schools and learners.</li>"
            "<li>Regional NAT results stop at SY 2016–17, so achievement is examined for only two to three years.</li>"
            "<li>SY 2020–21 figures may reflect changes in how schools operated and reported during distance learning.</li>"
            "<li>The charts describe patterns; they cannot establish cause and effect.</li></ul></div>",
            unsafe_allow_html=True)
ui.footer()
