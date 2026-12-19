import plotly.graph_objects as go
import streamlit as st

import content as C
import ui

wide, regions, national, lookup, labels = ui.load()
t = ui.theme()

chips = "".join(f'<span class="chip">{ui.esc(m)}</span>' for m in C.MEMBERS)
st.markdown(f"""
<div class="hero">
  <div class="kicker">{ui.esc(C.GROUP)}</div>
  <h1>Basic education across <span class="glow-text">17 Philippine regions</span>: who enrols, who stays, who scores</h1>
  <p>{ui.esc(C.TITLE)}. Participation, retention and achievement indicators from DepEd, as published by the
  Philippine Statistics Authority, are drawn as four chart types in both ggplot2 (R) and Seaborn (Python).</p>
  <div class="chips">{chips}<span class="chip">Instructor: <b>{ui.esc(C.INSTRUCTOR)}</b></span></div>
</div>
""", unsafe_allow_html=True)

n = national
csr_now, csr_prev = n.loc["2020-2021", "csr_elementary"], n.loc["2019-2020", "csr_elementary"]
shs_now, shs_first = n.loc["2020-2021", "ner_shs"], n.loc["2016-2017", "ner_shs"]
a = regions[regions.school_year == "2019-2020"].set_index("region").csr_elementary
b = regions[regions.school_year == "2020-2021"].set_index("region").csr_elementary
fell = int(((b - a) < 0).sum())

ui.kpis([
    ("Dataset", f"{len(wide)} rows", "17 regions × 7 school years + 7 national rows, 13 indicators", "126 × 16", "up"),
    ("Elementary survival, SY 2020–21", f"{csr_now:.2f}%", "National cohort survival rate; it was "
     f"{csr_prev:.2f}% the year before", f"▼ {csr_prev - csr_now:.2f} pts", "down"),
    ("Senior high enrolment, SY 2020–21", f"{shs_now:.2f}%", f"National net enrolment rate; {shs_first:.2f}% in "
     "SY 2016–17, the first year reported", f"▲ {shs_now - shs_first:.2f} pts", "up"),
    ("Regions with lower survival", f"{fell} of 17", "Elementary survival fell between SY 2019–20 and SY 2020–21 "
     "in all regions but Cagayan Valley", "SY 2020–21", "flat"),
])

left, right = st.columns([1.75, 1], gap="large")
with left:
    st.markdown('<div class="kicker">National trend</div>', unsafe_allow_html=True)
    st.markdown("##### National enrolment and survival rates")
    series = [("csr_elementary", "Elementary survival", t["accent"]), ("csr_jhs", "JHS survival", t["accent2"]),
              ("ner_elementary", "Elementary NER", t["warm"]), ("ner_jhs", "JHS NER", "#9B8CFF"),
              ("ner_shs", "SHS NER", t["down"])]
    years = [y for y in n.index if y >= "2015-2016"]
    fig = go.Figure()
    for col, name, color in series:
        s = n.loc[years, col]
        fig.add_trace(go.Scatter(
            x=[ui.short_sy(y) for y in years], y=s.values, name=name, mode="lines+markers",
            line=dict(color=color, width=3 if col == "csr_elementary" else 2, shape="spline", smoothing=0.5),
            marker=dict(size=7), connectgaps=False,
            hovertemplate=f"{name}: %{{y:.2f}}%<extra></extra>"))
    fig.add_vrect(x0=4.5, x1=5.5, fillcolor=t["down"], opacity=0.07, line_width=0,
                  annotation_text="SY 2020–21", annotation_position="top left",
                  annotation_font=dict(color=t["muted"], size=11))
    fig.update_layout(hovermode="x unified", yaxis_title="%")
    st.plotly_chart(ui.plotly_layout(fig, 430), width="stretch", config={"displayModeBar": False})
    st.caption("Hover to compare. Net enrolment starts in SY 2016–17 in the source tables. This chart is for "
               "exploring; the eight study charts are on the Visualizations pages.")

with right:
    st.markdown('<div class="kicker">Research questions</div>', unsafe_allow_html=True)
    rq_html = "".join(f"<li>{ui.esc(q)}</li>" for q in C.RESEARCH_QUESTIONS)
    st.markdown(f'<div class="card"><ol style="padding-left:1.1rem;margin:0">{rq_html}</ol></div>',
                unsafe_allow_html=True)

st.markdown('<div class="kicker" style="margin-top:0.6rem">The eight charts</div>', unsafe_allow_html=True)
PAGE = {"scatter": "scatterplot", "line": "lineplot", "heatmap": "heatmap", "cluster": "clustermap"}
cols = st.columns(4)
for col, key in zip(cols, ["scatter", "line", "heatmap", "cluster"]):
    ch = C.CHARTS[key]
    with col:
        st.markdown(f'<div class="navcard"><div class="n">0{ch["num"]} · ggplot2 + Seaborn</div>'
                    f'<div class="t">{ch["name"]}</div><div class="d">{ui.esc(ch["question"])}</div></div>',
                    unsafe_allow_html=True)
        st.page_link(f"views/{PAGE[key]}.py", label="Open", icon=":material/arrow_forward:")

st.markdown('<div class="kicker" style="margin-top:1rem">Headline findings</div>', unsafe_allow_html=True)
c1, c2, c3 = st.columns(3)
for col, (title, body) in zip([c1, c2, c3], C.FINDINGS[:3]):
    with col:
        ui.card(ui.esc(title), f'<p class="muted">{ui.esc(body)}</p>')
st.page_link("views/findings.py", label="All findings and the conclusion", icon=":material/lightbulb:")

ui.footer()
