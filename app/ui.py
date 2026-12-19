"""Shared look and helpers for the dashboard pages."""
import base64
import html
from functools import lru_cache
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
FIGS = ROOT / "outputs" / "figures"
OUT = ROOT / "outputs"

DARK = dict(mode="dark", bg="#06110F", surface="#0D1F1C", surface2="#122B27", border="rgba(45,226,196,0.16)",
            text="#E3FBF6", muted="#8DB5AD", accent="#2DE2C4", accent2="#14B8A6", glow="rgba(45,226,196,0.40)",
            warm="#F5B942", down="#FF6B81", grid="rgba(141,181,173,0.16)")
LIGHT = dict(mode="light", bg="#F1F9F7", surface="#FFFFFF", surface2="#E9F6F2", border="rgba(13,148,136,0.20)",
             text="#0A2622", muted="#4B6A64", accent="#0D9488", accent2="#0F766E", glow="rgba(13,148,136,0.22)",
             warm="#B7791F", down="#C8374D", grid="rgba(10,38,34,0.10)")


def theme():
    return LIGHT if st.session_state.get("light_mode") else DARK


def esc(text):
    return html.escape(str(text))


# ------------------------------------------------------------------ data
@st.cache_data
def load():
    wide = pd.read_csv(DATA / "group1_education_wide.csv")
    lookup = pd.read_csv(DATA / "region_lookup.csv")
    labels = pd.read_csv(DATA / "indicator_labels.csv")
    regions = wide[~wide.is_national].merge(lookup, on="region")
    national = wide[wide.is_national].set_index("school_year")
    return wide, regions, national, lookup, labels


def short_sy(sy):
    a, b = sy.split("-")
    return f"{a}–{b[2:]}"


@lru_cache(maxsize=None)
def img_b64(name):
    return base64.b64encode((FIGS / name).read_bytes()).decode()


# ------------------------------------------------------------------ CSS
def inject_css():
    t = theme()
    st.html(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap');
:root {{
  --bg:{t['bg']}; --surface:{t['surface']}; --surface2:{t['surface2']}; --border:{t['border']};
  --text:{t['text']}; --muted:{t['muted']}; --accent:{t['accent']}; --accent2:{t['accent2']};
  --glow:{t['glow']}; --warm:{t['warm']}; --down:{t['down']};
}}
html, body, .stApp, .stApp p, .stApp li, .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp label, .stApp button,
.stApp input, .stApp td, .stApp th, .stApp a, .stApp div[data-testid="stMarkdownContainer"] {{ font-family:'Plus Jakarta Sans', system-ui, -apple-system, 'Segoe UI', sans-serif; }}
.stApp code, .stApp pre, .stApp pre * {{ font-family:'JetBrains Mono', ui-monospace, monospace !important; }}
.material-symbols-rounded, [data-testid="stIconMaterial"] {{ font-family:'Material Symbols Rounded' !important; }}
.stApp {{
  background:
    radial-gradient(900px 500px at 85% -10%, {t['glow'].replace('0.40','0.10').replace('0.22','0.10')}, transparent 60%),
    radial-gradient(700px 400px at -10% 110%, {t['glow'].replace('0.40','0.07').replace('0.22','0.07')}, transparent 60%),
    var(--bg);
  color:var(--text);
}}
header[data-testid="stHeader"] {{ background:transparent; }}
.block-container {{ padding-top:2.2rem; max-width:1320px; }}
.stApp h1, .stApp h2, .stApp h3, .stApp h4 {{ color:var(--text); letter-spacing:-0.01em; }}
.stApp [data-testid="stMarkdownContainer"] p, .stApp [data-testid="stMarkdownContainer"] li,
.stApp [data-testid="stWidgetLabel"] p, .stApp [data-testid="stCaptionContainer"] {{ color:var(--text); }}
.stApp [data-testid="stCaptionContainer"] {{ color:var(--muted); }}

/* sidebar */
section[data-testid="stSidebar"] > div {{ background:var(--surface); border-right:1px solid var(--border); }}
[data-testid="stSidebarNav"] a span, [data-testid="stNavSectionHeader"] {{ color:var(--muted) !important; }}
[data-testid="stNavSectionHeader"] {{ font-size:0.68rem !important; letter-spacing:0.12em; text-transform:uppercase; font-weight:700; }}
[data-testid="stSidebarNav"] a {{ border-radius:10px; }}
[data-testid="stSidebarNav"] a:hover {{ background:var(--surface2); }}
[data-testid="stSidebarNav"] a[aria-current="page"] {{ background:var(--surface2); box-shadow: inset 0 0 0 1px var(--border); }}
[data-testid="stSidebarNav"] a[aria-current="page"] span {{ color:var(--accent) !important; font-weight:700; }}
[data-testid="stSidebarNav"] a span[data-testid="stIconMaterial"] {{ color:var(--muted) !important; }}
[data-testid="stSidebarNav"] a[aria-current="page"] span[data-testid="stIconMaterial"] {{ color:var(--accent) !important; }}

/* widgets */
[data-baseweb="select"] > div {{ background:var(--surface2) !important; border-color:var(--border) !important; color:var(--text) !important; }}
[data-testid="stSelectbox"] [role="group"], [data-testid="stSelectbox"] [data-baseweb="select"] div {{ background-color:var(--surface2) !important;
  border-color:var(--border) !important; }}
[data-testid="stSelectbox"] input {{ color:var(--text) !important; -webkit-text-fill-color:var(--text); }}
[data-testid="stSelectbox"] svg {{ color:var(--muted); fill:var(--muted); }}
[role="listbox"] {{ background:var(--surface) !important; }}
[role="option"] {{ color:var(--text) !important; }}
[data-baseweb="select"] svg {{ fill:var(--muted); }}
[data-baseweb="popover"] ul, [data-baseweb="popover"] [role="listbox"] {{ background:var(--surface) !important; }}
[data-baseweb="popover"] li {{ color:var(--text) !important; }}
[data-baseweb="tag"] {{ background:var(--surface2) !important; }}
[data-baseweb="tag"] span {{ color:var(--text) !important; }}
button[data-baseweb="tab"] p {{ color:var(--muted); font-weight:600; }}
button[data-baseweb="tab"][aria-selected="true"] p {{ color:var(--accent); }}
[data-baseweb="tab-border"] {{ background:var(--border) !important; }}
[data-testid="stExpander"] details {{ background:var(--surface); border:1px solid var(--border); border-radius:14px; }}
[data-testid="stExpander"] summary p, [data-testid="stExpander"] summary span {{ color:var(--text) !important; }}
.stDownloadButton button, .stButton button {{ background:transparent; color:var(--accent); border:1px solid var(--accent);
  border-radius:10px; font-weight:600; }}
.stDownloadButton button:hover, .stButton button:hover {{ background:var(--accent); color:var(--bg); border-color:var(--accent);
  box-shadow:0 0 18px var(--glow); }}
.stDownloadButton button p {{ color:inherit !important; }}
button[data-variant="segmented_control"], button[data-variant="pills"] {{ background:var(--surface2) !important;
  border-color:var(--border) !important; color:var(--text) !important; }}
button[data-variant="segmented_control"][aria-checked="true"], button[data-variant="pills"][aria-checked="true"],
button[data-variant="pills"][aria-pressed="true"] {{ background:var(--accent) !important; color:var(--bg) !important;
  border-color:var(--accent) !important; }}
button[data-variant="segmented_control"] p, button[data-variant="pills"] p {{ color:inherit !important; }}
[data-testid="stPageLink"] span[data-testid="stIconMaterial"] {{ color:var(--accent) !important; }}
[data-testid="stPageLink"] p {{ color:var(--accent) !important; font-weight:600; }}
[data-testid="stPills"] button {{ background:var(--surface2); border-color:var(--border); color:var(--text); }}
[data-testid="stPills"] button[kind="pillsActive"] {{ background:var(--accent); color:var(--bg); border-color:var(--accent); }}
[data-testid="stPills"] button p {{ color:inherit; }}
hr {{ border-color:var(--border) !important; }}
.stApp [data-testid="stMarkdownContainer"] code {{ background:var(--surface2) !important; color:var(--accent2) !important;
  border-radius:6px; padding:0.05rem 0.35rem; }}

/* components */
.kicker {{ color:var(--accent); font-size:0.75rem; font-weight:700; letter-spacing:0.14em; text-transform:uppercase; margin-bottom:0.35rem; }}
.page-title {{ font-size:2.05rem; font-weight:800; line-height:1.15; margin:0 0 0.5rem; color:var(--text); }}
.page-sub {{ color:var(--muted); font-size:1.02rem; max-width:860px; margin-bottom:1.4rem; line-height:1.55; }}
.glow-text {{ color:var(--accent); text-shadow:0 0 22px var(--glow); }}
.hero {{ position:relative; overflow:hidden; border:1px solid var(--border); border-radius:22px; padding:2rem 2.2rem 1.8rem;
  background: linear-gradient(135deg, var(--surface) 0%, var(--surface2) 100%); margin-bottom:1.3rem; }}
.hero:after {{ content:""; position:absolute; right:-80px; top:-80px; width:320px; height:320px; border-radius:50%;
  background: radial-gradient(circle, var(--glow), transparent 65%); opacity:0.55; }}
.hero h1 {{ font-size:2.15rem; font-weight:800; line-height:1.15; margin:0.2rem 0 0.7rem; max-width:900px; position:relative; z-index:1; }}
.hero p {{ color:var(--muted); max-width:820px; line-height:1.6; margin:0; position:relative; z-index:1; }}
.chips {{ display:flex; flex-wrap:wrap; gap:0.45rem; margin-top:1rem; position:relative; z-index:1; }}
.chip {{ font-size:0.78rem; padding:0.28rem 0.7rem; border-radius:999px; border:1px solid var(--border); color:var(--text);
  background:var(--surface); }}
.chip b {{ color:var(--accent); }}
.kpi-grid {{ display:grid; grid-template-columns:repeat(auto-fit, minmax(210px, 1fr)); gap:0.9rem; margin:0.2rem 0 1.3rem; }}
.kpi {{ border:1px solid var(--border); border-radius:18px; padding:1.05rem 1.15rem 1rem; background:var(--surface);
  transition: box-shadow .2s, transform .2s; }}
.kpi:hover {{ box-shadow:0 0 0 1px var(--accent), 0 0 26px var(--glow); transform:translateY(-2px); }}
.kpi .lab {{ color:var(--muted); font-size:0.8rem; font-weight:600; display:flex; justify-content:space-between; align-items:center; gap:0.5rem; }}
.kpi .val {{ font-family:'JetBrains Mono', monospace; font-size:1.85rem; font-weight:700; color:var(--text); margin:0.35rem 0 0.25rem; }}
.kpi .note {{ color:var(--muted); font-size:0.76rem; line-height:1.4; }}
.badge {{ font-size:0.72rem; font-weight:700; padding:0.16rem 0.5rem; border-radius:999px; white-space:nowrap; font-family:'JetBrains Mono', monospace; }}
.badge.up {{ color:var(--accent); background:{t['glow'].replace('0.40','0.12').replace('0.22','0.12')}; }}
.badge.down {{ color:var(--down); background:rgba(255,107,129,0.12); }}
.badge.flat {{ color:var(--warm); background:rgba(245,185,66,0.12); }}
.card {{ border:1px solid var(--border); border-radius:18px; padding:1.15rem 1.3rem; background:var(--surface); margin-bottom:1rem; }}
.card h3 {{ font-size:1.05rem; margin:0 0 0.5rem; }}
.card p, .card li {{ color:var(--text); line-height:1.6; font-size:0.95rem; }}
.card .muted, .muted {{ color:var(--muted); }}
.rq {{ border:1px solid var(--border); border-left:none; border-radius:16px; padding:1rem 1.2rem; margin-bottom:1.1rem;
  background: linear-gradient(90deg, {t['glow'].replace('0.40','0.14').replace('0.22','0.10')}, var(--surface) 55%); }}
.rq .tag {{ color:var(--accent); font-weight:800; font-size:0.72rem; letter-spacing:0.12em; text-transform:uppercase; }}
.rq .q {{ font-size:1.08rem; font-weight:600; margin-top:0.25rem; color:var(--text); }}
.rq .sub {{ color:var(--muted); font-size:0.88rem; margin-top:0.35rem; }}
.vars {{ display:grid; grid-template-columns:repeat(auto-fit, minmax(230px,1fr)); gap:0.6rem; margin-bottom:1.1rem; }}
.var {{ border:1px dashed var(--border); border-radius:12px; padding:0.6rem 0.8rem; }}
.var .k {{ font-family:'JetBrains Mono', monospace; color:var(--accent); font-size:0.74rem; text-transform:uppercase; }}
.var .v {{ color:var(--text); font-size:0.9rem; margin-top:0.15rem; }}
.fig {{ border:1px solid var(--border); border-radius:18px; background:var(--surface); padding:0.8rem; margin-bottom:0.7rem;
  transition: box-shadow .2s; }}
.fig:hover {{ box-shadow:0 0 0 1px var(--accent), 0 0 28px var(--glow); }}
.fig .head {{ display:flex; justify-content:space-between; align-items:center; padding:0.1rem 0.3rem 0.6rem; }}
.fig .tool {{ font-weight:700; font-size:0.9rem; color:var(--text); }}
.fig .pkg {{ font-family:'JetBrains Mono', monospace; font-size:0.72rem; color:var(--accent); border:1px solid var(--border);
  border-radius:999px; padding:0.12rem 0.55rem; }}
.fig img {{ width:100%; border-radius:12px; background:#fff; display:block; }}
.fig .cap {{ color:var(--muted); font-size:0.78rem; padding:0.55rem 0.3rem 0.1rem; }}
.numrow {{ display:grid; grid-template-columns:repeat(3,1fr); gap:0.7rem; margin:0.4rem 0 1rem; }}
.num {{ border:1px solid var(--border); border-radius:14px; padding:0.7rem 0.9rem; background:var(--surface2); }}
.num .v {{ font-family:'JetBrains Mono', monospace; font-weight:700; font-size:1.35rem; color:var(--accent); }}
.num .k {{ color:var(--muted); font-size:0.78rem; }}
.take {{ border-radius:16px; padding:1rem 1.2rem; border:1px solid var(--accent); background:var(--surface);
  box-shadow:0 0 22px {t['glow'].replace('0.40','0.18').replace('0.22','0.12')}; margin:0.4rem 0 1.2rem; }}
.take .tag {{ color:var(--accent); font-weight:800; font-size:0.72rem; letter-spacing:0.12em; text-transform:uppercase; }}
.take p {{ margin:0.3rem 0 0; color:var(--text); line-height:1.6; }}
.tbl-wrap {{ border:1px solid var(--border); border-radius:14px; overflow:auto; background:var(--surface); }}
table.tbl {{ border-collapse:collapse; width:100%; font-size:0.84rem; }}
table.tbl th {{ position:sticky; top:0; background:var(--surface2); color:var(--muted); text-align:left; font-weight:700;
  padding:0.55rem 0.7rem; border-bottom:1px solid var(--border); white-space:nowrap; font-size:0.76rem; }}
table.tbl td {{ padding:0.45rem 0.7rem; border-bottom:1px solid var(--border); color:var(--text); white-space:nowrap; }}
table.tbl td.n {{ font-family:'JetBrains Mono', monospace; text-align:right; font-size:0.8rem; }}
table.tbl td.na {{ color:var(--muted); opacity:0.55; text-align:right; }}
table.tbl tr:hover td {{ background:var(--surface2); }}
table.tbl td.wrap {{ white-space:normal; }}
.steps {{ position:relative; margin-left:0.6rem; }}
.step {{ position:relative; padding:0 0 1.1rem 1.6rem; border-left:2px solid var(--border); }}
.step:last-child {{ border-left-color:transparent; }}
.step:before {{ content:attr(data-n); position:absolute; left:-0.85rem; top:-0.1rem; width:1.6rem; height:1.6rem; border-radius:50%;
  background:var(--bg); border:2px solid var(--accent); color:var(--accent); font-size:0.75rem; font-weight:800;
  display:flex; align-items:center; justify-content:center; box-shadow:0 0 12px var(--glow); }}
.step h4 {{ margin:0 0 0.2rem; font-size:1rem; }}
.step p {{ margin:0; color:var(--muted); line-height:1.55; font-size:0.92rem; }}
.step code {{ font-size:0.75rem; color:var(--accent); background:var(--surface2); padding:0.05rem 0.35rem; border-radius:6px; }}
.cov {{ display:grid; gap:3px; font-size:0.74rem; }}
.cov div {{ padding:0.35rem 0.4rem; border-radius:6px; text-align:center; font-family:'JetBrains Mono', monospace; }}
.cov .h {{ color:var(--muted); font-family:inherit; font-weight:700; }}
.cov .l {{ text-align:left; color:var(--text); font-family:inherit; }}
.cov .full {{ background:var(--accent); color:{t['bg']}; font-weight:700; }}
.cov .part {{ background:rgba(245,185,66,0.75); color:#1d1300; font-weight:700; }}
.cov .none {{ background:var(--surface2); color:var(--muted); }}
.navcard {{ display:block; min-height:182px; border:1px solid var(--border); border-radius:16px; padding:0.95rem 1.05rem; background:var(--surface);
  height:100%; }}
.navcard .n {{ font-family:'JetBrains Mono', monospace; color:var(--accent); font-size:0.75rem; }}
.navcard .t {{ font-weight:700; color:var(--text); margin:0.15rem 0 0.3rem; }}
.navcard .d {{ color:var(--muted); font-size:0.85rem; line-height:1.45; }}
.foot {{ color:var(--muted); font-size:0.78rem; margin-top:2.2rem; padding-top:0.9rem; border-top:1px solid var(--border); }}
.sb-brand {{ display:flex; gap:0.6rem; align-items:center; padding:0.2rem 0 0.4rem; }}
.sb-dot {{ width:34px; height:34px; border-radius:10px; background:linear-gradient(135deg, var(--accent), var(--accent2));
  box-shadow:0 0 18px var(--glow); display:flex; align-items:center; justify-content:center; color:{t['bg']}; font-weight:800; font-size:0.85rem; }}
.sb-name {{ font-weight:800; color:var(--text); font-size:0.95rem; line-height:1.15; }}
.sb-sub {{ color:var(--muted); font-size:0.72rem; }}
</style>
""")


# ------------------------------------------------------------------ components
def page_header(kicker, title, sub=None):
    st.markdown(f'<div class="kicker">{esc(kicker)}</div><div class="page-title">{title}</div>'
                + (f'<div class="page-sub">{sub}</div>' if sub else ""), unsafe_allow_html=True)


def kpis(items):
    """items: (label, value, note, badge_text, badge_kind)"""
    cells = []
    for lab, val, note, badge, kind in items:
        b = f'<span class="badge {kind}">{esc(badge)}</span>' if badge else ""
        cells.append(f'<div class="kpi"><div class="lab"><span>{esc(lab)}</span>{b}</div>'
                     f'<div class="val">{esc(val)}</div><div class="note">{note}</div></div>')
    st.markdown(f'<div class="kpi-grid">{"".join(cells)}</div>', unsafe_allow_html=True)


def rq_box(num, text, sub=None):
    st.markdown(f'<div class="rq"><div class="tag">Research question {num}</div><div class="q">{esc(text)}</div>'
                + (f'<div class="sub">{esc(sub)}</div>' if sub else "") + "</div>", unsafe_allow_html=True)


def variables(pairs):
    cells = "".join(f'<div class="var"><div class="k">{esc(k)}</div><div class="v">{esc(v)}</div></div>' for k, v in pairs)
    st.markdown(f'<div class="vars">{cells}</div>', unsafe_allow_html=True)


def figure(name, tool, pkg, caption=None):
    st.markdown(
        f'<div class="fig"><div class="head"><span class="tool">{esc(tool)}</span><span class="pkg">{esc(pkg)}</span></div>'
        f'<img src="data:image/png;base64,{img_b64(name)}" alt="{esc(tool)} chart: {esc(name)}">'
        + (f'<div class="cap">{esc(caption)}</div>' if caption else "") + "</div>", unsafe_allow_html=True)


def numbers(items):
    cells = "".join(f'<div class="num"><div class="v">{esc(v)}</div><div class="k">{esc(k)}</div></div>' for k, v in items)
    st.markdown(f'<div class="numrow">{cells}</div>', unsafe_allow_html=True)


def takeaway(text, tag="Takeaway"):
    st.markdown(f'<div class="take"><div class="tag">{esc(tag)}</div><p>{esc(text)}</p></div>', unsafe_allow_html=True)


def card(title, body_html):
    st.markdown(f'<div class="card"><h3>{title}</h3>{body_html}</div>', unsafe_allow_html=True)


def html_table(df, height=None, wrap_cols=(), num_fmt="{:.2f}"):
    st.markdown(table_html(df, height, wrap_cols, num_fmt), unsafe_allow_html=True)


def table_html(df, height=None, wrap_cols=(), num_fmt="{:.2f}"):
    head = "".join(f"<th>{esc(c)}</th>" for c in df.columns)
    rows = []
    for _, r in df.iterrows():
        tds = []
        for c in df.columns:
            v = r[c]
            if isinstance(v, float) and pd.isna(v):
                tds.append('<td class="na">–</td>')
            elif isinstance(v, (int, float)) and not isinstance(v, bool):
                tds.append(f'<td class="n">{num_fmt.format(v) if isinstance(v, float) else v}</td>')
            else:
                cls = ' class="wrap"' if c in wrap_cols else ""
                tds.append(f"<td{cls}>{v}</td>")
        rows.append("<tr>" + "".join(tds) + "</tr>")
    style = f' style="max-height:{height}px"' if height else ""
    return (f'<div class="tbl-wrap"{style}><table class="tbl"><thead><tr>{head}</tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>')


def steps(items):
    out = []
    for i, (title, text, path) in enumerate(items, 1):
        code = f' <code>{esc(path)}</code>' if path else ""
        out.append(f'<div class="step" data-n="{i}"><h4>{esc(title)}</h4><p>{esc(text)}{code}</p></div>')
    st.markdown(f'<div class="steps">{"".join(out)}</div>', unsafe_allow_html=True)


def code_expander(path, language):
    p = ROOT / path
    with st.expander(f"Source code · {path}"):
        st.code(p.read_text(encoding="utf-8"), language=language, line_numbers=True)


def footer():
    st.markdown('<div class="foot">Group 1 · IT4D · MSU-IIT · Data: DepEd figures published by the Philippine Statistics '
                'Authority, 2019 and 2022 Philippine Statistical Yearbooks, Chapter 10. Charts made with ggplot2 (R) '
                'and Seaborn (Python).</div>', unsafe_allow_html=True)


def plotly_layout(fig, height=420):
    t = theme()
    fig.update_layout(
        height=height, margin=dict(l=10, r=10, t=30, b=10),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Plus Jakarta Sans, system-ui, sans-serif", color=t["text"], size=13),
        hoverlabel=dict(bgcolor=t["surface2"], bordercolor=t["accent"], font=dict(color=t["text"])),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0, font=dict(color=t["muted"], size=12),
                    bgcolor="rgba(0,0,0,0)"),
    )
    fig.update_xaxes(gridcolor=t["grid"], zeroline=False, linecolor=t["border"], tickfont=dict(color=t["muted"]))
    fig.update_yaxes(gridcolor=t["grid"], zeroline=False, linecolor=t["border"], tickfont=dict(color=t["muted"]))
    return fig
