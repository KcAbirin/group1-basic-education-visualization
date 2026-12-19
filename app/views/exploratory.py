import pandas as pd
import plotly.graph_objects as go
import streamlit as st

import ui

wide, regions, national, lookup, labels = ui.load()
t = ui.theme()
LAB = dict(zip(labels.column, labels.label))
SHORT = dict(zip(labels.column, labels.short_label))

ui.page_header("Data", "Exploratory analysis",
               "Descriptive statistics for every indicator and two interactive views for exploring the data. "
               "These views are extras for the presentation; the study's findings rest on the eight static charts.")

# ---------------------------------------------------------------- descriptive table
st.markdown("#### Descriptive statistics (regional rows only)")
rows = []
for col in labels.column:
    d = regions[["short_name", "school_year", col]].dropna()
    lo, hi = d.loc[d[col].idxmin()], d.loc[d[col].idxmax()]
    yrs = sorted(d.school_year.unique())
    rows.append({
        "Indicator": SHORT[col], "School years": f"{ui.short_sy(yrs[0])} to {ui.short_sy(yrs[-1])}",
        "n": len(d), "Mean": d[col].mean(), "SD": d[col].std(), "Median": d[col].median(),
        "Min": f"{lo[col]:.2f} · {lo.short_name} {ui.short_sy(lo.school_year)}",
        "Max": f"{hi[col]:.2f} · {hi.short_name} {ui.short_sy(hi.school_year)}",
    })
ui.html_table(pd.DataFrame(rows))
st.caption("n counts region–year values. SD is the sample standard deviation. NAT means mix school years with "
           "different national levels, so compare NAT within a year (see the line chart below).")

# ---------------------------------------------------------------- interactive trend
st.markdown("#### Explore an indicator over time")
c1, c2 = st.columns([1.2, 2])
ind = c1.selectbox("Indicator", list(labels.column), format_func=lambda c: LAB[c], index=3)
groups = c2.pills("Island group", ["Luzon", "Visayas", "Mindanao"], selection_mode="multi",
                  default=["Luzon", "Visayas", "Mindanao"])

d = regions[regions.island_group.isin(groups or [])].dropna(subset=[ind])
years = sorted(regions.dropna(subset=[ind]).school_year.unique())
fig = go.Figure()
for name, g in d.groupby("short_name"):
    g = g.set_index("school_year").reindex(years)
    color = lookup.set_index("short_name").loc[name, "color"]
    fig.add_trace(go.Scatter(x=[ui.short_sy(y) for y in years], y=g[ind], name=name, mode="lines+markers",
                             line=dict(color=color, width=2), marker=dict(size=6),
                             hovertemplate=f"<b>{name}</b> %{{x}}: %{{y:.2f}}<extra></extra>"))
nat = national.reindex(years)[ind]
fig.add_trace(go.Scatter(x=[ui.short_sy(y) for y in years], y=nat, name="Philippines", mode="lines+markers",
                         line=dict(color=t["text"], width=3, dash="dash"), marker=dict(size=7),
                         hovertemplate="<b>Philippines</b> %{x}: %{y:.2f}<extra></extra>"))
fig.update_layout(hovermode="closest", yaxis_title=LAB[ind])
ui.plotly_layout(fig, 470).update_layout(legend=dict(orientation="v", x=1.01, y=1, yanchor="top"))
st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})
if ind.startswith("nat_"):
    st.caption("NAT scores: compare regions within a school year only. The national Grade 6 score fell from "
               "69.10 to 41.45 between SY 2014–15 and SY 2015–16.")

# ---------------------------------------------------------------- ranking
st.markdown("#### Rank the regions in one school year")
year = st.select_slider("School year", options=years, value="2016-2017" if "2016-2017" in years else years[-1],
                        format_func=ui.short_sy)
r = regions[regions.school_year == year].dropna(subset=[ind]).sort_values(ind)
fig2 = go.Figure(go.Bar(
    x=r[ind], y=r.short_name, orientation="h",
    marker=dict(color=[t["down"] if v == r[ind].min() else t["accent"] for v in r[ind]], line=dict(width=0)),
    text=[f"{v:.2f}" for v in r[ind]], textposition="outside", textfont=dict(color=t["muted"], size=11),
    hovertemplate="%{y}: %{x:.2f}<extra></extra>"))
if year in national.index and pd.notna(national.loc[year, ind]):
    fig2.add_vline(x=national.loc[year, ind], line=dict(color=t["warm"], dash="dash", width=2),
                   annotation_text=f"Philippines {national.loc[year, ind]:.2f}", annotation_position="top",
                   annotation_font=dict(color=t["warm"], size=11))
fig2.update_layout(xaxis_title=LAB[ind], showlegend=False)
fig2.update_xaxes(range=[0, max(r[ind].max() * 1.12, 1)] if len(r) else None)
st.plotly_chart(ui.plotly_layout(fig2, max(360, 26 * len(r) + 80)), width="stretch",
                config={"displayModeBar": False})
if r.empty:
    st.info("No regional values for this indicator in this school year.")

# ---------------------------------------------------------------- notes
st.markdown("#### What stands out")
c1, c2, c3 = st.columns(3)
with c1:
    ui.card("BARMM is an outlier", '<p class="muted">Lowest on all three net enrolment rates and on elementary survival in '
            'every year, e.g. senior high NER of 6.02% in SY 2016–17 against a national 37.38%, but among the highest Grade 6 '
            'NAT scores.</p>')
with c2:
    ui.card("Some rates exceed 100%", '<p class="muted">Net enrolment is above 100% for Cagayan Valley (100.26), '
            'Central Visayas (101.55) and Davao (100.06) in SY 2016–17 and Central Luzon (100.03) in SY 2019–20. '
            'Kept as published.</p>')
with c3:
    ui.card("SY 2020–21 is different", '<p class="muted">Elementary survival fell in 16 of 17 regions and '
            'elementary net enrolment fell nationally from 93.96% to 89.11%. Junior high enrolment changed '
            'little (82.89% to 81.49%) and senior high rose (47.76% to 49.48%).</p>')

ui.footer()
