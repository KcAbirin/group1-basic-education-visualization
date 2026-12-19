import io
import zipfile

import streamlit as st

import ui

wide, regions, national, lookup, labels = ui.load()

ui.page_header("Data", "Dataset",
               "One row per region and school year, built from DepEd figures that the Philippine Statistics "
               "Authority publishes in Chapter 10 of its Philippine Statistical Yearbook. Both the raw tables "
               "and the processed file used by R and Python are available below.")

ui.kpis([
    ("Rows", "126", "17 regions × 7 school years, plus 7 national rows", "", ""),
    ("Columns", "16", "region, is_national, school_year and 13 indicators", "", ""),
    ("School years", "7", "SY 2014–15 to SY 2020–21", "", ""),
    ("Source tables", "12", "7 from the 2019 yearbook (revised), 5 from the 2022 yearbook", "", ""),
])

c1, c2 = st.columns(2, gap="large")
with c1:
    ui.card("Actual dataset (raw)", """
<p><b>2019 Philippine Statistical Yearbook</b>, revised Tables 10.2, 10.3a, 10.3b, 10.4, 10.5, 10.8 and 10.9 from
the PSA errata page, transcribed to CSV (<code>data/raw/psy2019/</code>).</p>
<p><b>2022 Philippine Statistical Yearbook</b>, Tables 10.2b, 10.3a, 10.3b, 10.4 and 10.5, the original Excel files
(<code>data/raw/psy2022/</code>).</p>
<p class="muted">Raw tables are wide: one column per school year and sex, with headers, notes and footnotes.</p>
<p>Dataset URL: <a href="https://psa.gov.ph/philippine-statistical-yearbook" target="_blank" style="color:var(--accent)">psa.gov.ph/philippine-statistical-yearbook</a>
and the 2019 errata page, <a href="https://psa.gov.ph/content/errata-2019-philippine-statistical-yearbook-psy" target="_blank" style="color:var(--accent)">psa.gov.ph/content/errata-2019-philippine-statistical-yearbook-psy</a></p>""")
with c2:
    ui.card("Processed dataset (clean)", """
<p><code>group1_education_wide.csv</code>: 126 rows × 16 columns, both sexes, one row per region and school year.
This is the file every chart reads.</p>
<p><code>group1_education_long.csv</code>: every value with its sex breakdown and source table.</p>
<p class="muted">Helper files: <code>region_lookup.csv</code> (short names, island groups, colours) and
<code>indicator_labels.csv</code>.</p>""")


def raw_zip():
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted((ui.ROOT / "data" / "raw").rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(ui.ROOT / "data"))
    return buf.getvalue()


d1, d2, d3, _ = st.columns([1, 1, 1, 1.4])
d1.download_button("Processed CSV (wide)", (ui.DATA / "group1_education_wide.csv").read_bytes(),
                   "group1_education_wide.csv", "text/csv", icon=":material/download:", width="stretch")
d2.download_button("Processed CSV (long)", (ui.DATA / "group1_education_long.csv").read_bytes(),
                   "group1_education_long.csv", "text/csv", icon=":material/download:", width="stretch")
d3.download_button("Raw tables (zip)", raw_zip(), "group1_raw_psa_tables.zip", "application/zip",
                   icon=":material/folder_zip:", width="stretch")

st.markdown("#### Coverage")
st.caption("Number of regions (of 17) with a value, by indicator and school year. SY 2016–17 is the only "
           "complete year.")
ind = list(labels.column)
years = sorted(regions.school_year.unique())
counts = regions.groupby("school_year")[ind].count()
cells = ['<div class="h l">Indicator</div>'] + [f'<div class="h">{ui.short_sy(y)}</div>' for y in years]
for col, short in zip(labels.column, labels.short_label):
    cells.append(f'<div class="l">{ui.esc(short)}</div>')
    for y in years:
        v = int(counts.loc[y, col])
        cls = "full" if v == 17 else "part" if v else "none"
        cells.append(f'<div class="{cls}">{v if v else "–"}</div>')
st.markdown(f'<div class="card"><div class="cov" style="grid-template-columns:150px repeat({len(years)},1fr)">'
            f'{"".join(cells)}</div></div>', unsafe_allow_html=True)

st.markdown("#### Data dictionary")
dic = labels.rename(columns={"column": "Column", "label": "Meaning", "short_label": "Chart label", "group": "Group"})
dic["Type"] = "float (2 decimals)"
dic["Unit"] = ["% of school-age population"] * 3 + ["% of a starting cohort reaching the final grade"] * 2 + \
              ["mean percentage score (MPS)"] * 8
import pandas as pd
ids = pd.DataFrame([("region", "Identifier", "Region name as published (ARMM/BARMM merged)", "", "text"),
                    ("is_national", "Identifier", "True for the Philippines (national) row", "", "boolean"),
                    ("school_year", "Identifier", "School year, e.g. 2016-2017", "", "text")],
                   columns=["Column", "Group", "Meaning", "Unit", "Type"])
ui.html_table(pd.concat([ids, dic[["Column", "Group", "Meaning", "Unit", "Type"]]]), wrap_cols=("Meaning", "Unit"))

st.markdown("#### Browse the processed data")
f1, f2 = st.columns([1.3, 2])
region_opt = ["All regions", "Philippines (national)"] + sorted(regions.region.unique())
pick = f1.selectbox("Region", region_opt)
grp = f2.pills("Indicator group", ["Participation", "Retention", "Achievement"],
               selection_mode="multi", default=["Participation", "Retention", "Achievement"])
cols = ["region", "school_year"] + [c for c, g in zip(labels.column, labels.group) if g in (grp or [])]
view = wide
if pick == "Philippines (national)":
    view = wide[wide.is_national]
elif pick != "All regions":
    view = wide[wide.region == pick]
view = view[cols].rename(columns=dict(zip(labels.column, labels.short_label)))
st.caption(f"{len(view)} rows shown. A dash means the source has no value for that year.")
ui.html_table(view, height=460)

ui.footer()
