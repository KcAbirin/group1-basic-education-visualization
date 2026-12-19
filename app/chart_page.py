"""Layout shared by the four visualization pages."""
import streamlit as st

import content as C
import ui


def header(key):
    ch = C.CHARTS[key]
    r_tool = "pheatmap" if key == "cluster" else "ggplot2"
    ui.page_header(f"Visualization {ch['num']} of 4", ch["name"],
                   f"The same chart built twice from the same CSV: once with {r_tool} in R and once with Seaborn "
                   "in Python.")
    ui.rq_box(ch["rq"] + 1, C.RESEARCH_QUESTIONS[ch["rq"]], "This chart asks: " + ch["question"])
    ui.variables(ch["variables"])


def pair(r_file, py_file, caption=None, stacked=False, r_tool="ggplot2"):
    ch_r, ch_py = (f"R · {r_tool}", "Python · Seaborn")
    tabs = st.tabs(["Side by side", f"{r_tool} (R)", "Seaborn (Python)"])
    with tabs[0]:
        if stacked:
            ui.figure(r_file, ch_r, r_file, caption)
            ui.figure(py_file, ch_py, py_file, caption)
        else:
            a, b = st.columns(2, gap="medium")
            with a:
                ui.figure(r_file, ch_r, r_file, caption)
            with b:
                ui.figure(py_file, ch_py, py_file, caption)
    with tabs[1]:
        ui.figure(r_file, ch_r, r_file, caption)
    with tabs[2]:
        ui.figure(py_file, ch_py, py_file, caption)
    d1, d2, _ = st.columns([1, 1, 2])
    d1.download_button("Download R chart", (ui.FIGS / r_file).read_bytes(), r_file, "image/png",
                       icon=":material/download:", width="stretch", key="dl" + r_file)
    d2.download_button("Download Python chart", (ui.FIGS / py_file).read_bytes(), py_file, "image/png",
                       icon=":material/download:", width="stretch", key="dl" + py_file)


def reading(key, paragraphs=None):
    ch = C.CHARTS[key]
    st.markdown("#### Interpretation")
    ui.numbers(ch["numbers"])
    body = "".join(f"<p>{ui.esc(p)}</p>" for p in (paragraphs or ch["reading"]))
    st.markdown(f'<div class="card">{body}</div>', unsafe_allow_html=True)
    ui.takeaway(ch["takeaway"])


def method_and_code(key):
    ch = C.CHARTS[key]
    left, right = st.columns([1.2, 1], gap="large")
    with left:
        ui.card("How the chart was made", f'<p class="muted">{ui.esc(ch["method"])}</p>')
    with right:
        row = [r for r in C.TOOL_ROWS if r[0] == ch["name"]][0]
        ui.card("ggplot2 vs Seaborn on this chart",
                f'<p><span class="chip">R</span> <code>{ui.esc(ch["functions"][0])}</code></p>'
                f'<p><span class="chip">Python</span> <code>{ui.esc(ch["functions"][1])}</code></p>'
                f'<p class="muted">{ui.esc(row[3])}</p>')
    ui.code_expander(ch["r_script"], "r")
    ui.code_expander(ch["py_script"], "python")
