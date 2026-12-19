import streamlit as st

import content as C
import ui

ui.page_header("Results", "Findings and conclusion",
               "Preliminary findings from the eight charts. They describe regional averages and do not show causes.")

for i, (title, body) in enumerate(C.FINDINGS, 1):
    st.markdown(f'<div class="card"><div class="kicker">Finding {i}</div><h3>{ui.esc(title)}</h3>'
                f'<p class="muted" style="margin:0">{ui.esc(body)}</p></div>', unsafe_allow_html=True)

st.markdown("#### Answers to the research questions")
answers = [
    "No. Survival and Grade 6 NAT are weakly negatively related across regions. BARMM (low survival, high score) "
    "and CALABARZON and Central Visayas (high survival, low scores) depart most.",
    "Survival rose in most regions up to SY 2019–20, then fell in 16 of 17 regions in SY 2020–21. Senior high "
    "enrolment rose over the period; elementary enrolment eased.",
    "BARMM is lowest and CALABARZON highest on survival in most years; SY 2020–21 is the lightest column. Junior "
    "and senior high enrolment are the most strongly correlated pair (ρ = 0.96).",
    "Three groups: BARMM alone; six regions with lower participation and higher Grade 6 scores; ten regions with "
    "higher participation, retention and Grade 10 scores.",
    "ggplot2 needed less code for faceting and theming; Seaborn needed less for annotated heatmaps and has a "
    "built-in cluster map. The numbers and groups are the same in both.",
]
for i, (q, a) in enumerate(zip(C.RESEARCH_QUESTIONS, answers), 1):
    st.markdown(f'<div class="rq"><div class="tag">RQ {i}</div><div class="q">{ui.esc(q)}</div>'
                f'<div class="sub" style="color:var(--text);font-size:0.95rem">{ui.esc(a)}</div></div>',
                unsafe_allow_html=True)

ui.takeaway(C.CONCLUSION, "Conclusion")
st.markdown("#### Recommendations")
st.markdown('<div class="card"><ol style="margin:0;padding-left:1.1rem">'
            + "".join(f"<li>{ui.esc(r)}</li>" for r in C.RECOMMENDATIONS) + "</ol></div>", unsafe_allow_html=True)
ui.footer()
