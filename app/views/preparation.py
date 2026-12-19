import streamlit as st

import content as C
import ui

wide, regions, national, lookup, labels = ui.load()

ui.page_header("Data", "Data preparation",
               "The steps below are the ones the scripts in this repository actually perform, in order. "
               "Running them again rebuilds the processed CSV from the raw tables.")

ui.kpis([
    ("Overlapping values checked", "540", "Values present in both the 2019 and 2022 yearbooks", "539 match", "up"),
    ("Region labels dropped", "2", "NIR and 'Unknown', reported only in some years", "", ""),
    ("Region series merged", "1", "ARMM and BARMM treated as one series, ARMM/BARMM", "", ""),
    ("Final shape", "126 × 16", "17 regions × 7 years + 7 national rows", "", ""),
])

left, right = st.columns([1.25, 1], gap="large")
with left:
    st.markdown("#### Pipeline")
    ui.steps(C.PREP_STEPS)
with right:
    st.markdown("#### Before and after")
    import pandas as pd
    raw = pd.read_csv(ui.ROOT / "data/raw/psy2019/T10_4.csv").iloc[:4, :7]
    ui.card("Raw: one column per year and sex", ui.table_html(raw) + '<p class="muted" style="margin-top:0.6rem">First rows of <code>data/raw/psy2019/T10_4.csv</code> '
                '(PSY 2019 Table 10.4, elementary cohort survival).</p>')
    sample = wide[(wide.region == "NCR") & wide.school_year.between("2016-2017", "2019-2020")]
    sample = sample[["region", "school_year", "ner_elementary", "csr_elementary", "nat_g6_overall"]]
    ui.card("Processed: one row per region and school year", ui.table_html(sample) + '<p class="muted" style="margin-top:0.6rem">Rows of <code>group1_education_wide.csv</code> for NCR '
                '(3 of 13 indicator columns shown).</p>')

st.markdown("#### Checks run on the processed file")
checks = [
    ("Missing values", "732 of 1,547 regional cells are empty because PSA did not publish that indicator for that "
     "year (e.g. NAT after SY 2016–17, NER before SY 2016–17). They were left empty, not filled in; each chart "
     "uses only the years that have data."),
    ("Duplicate records", "0 duplicate region–year keys. Values repeated across the two yearbooks were reconciled "
     "and kept once."),
    ("Outliers", "None removed. Net enrolment above 100% (4 values) is kept as published. BARMM is kept, and the "
     "scatterplot correlation is also reported without it."),
    ("Normalization", "Z-scores (sample SD) for the 13 indicators, SY 2016–17, in the cluster map only."),
    ("Regions per school year", "17 in every year"),
    ("Yearbook overlap", "539 of 540 identical; 1 difference resolved with the 2022 value"),
    ("Values above 100%", "4 net enrolment values kept as published"),
    ("Complete year for all 13 indicators", "SY 2016–17 only"),
]
import pandas as pd
ui.html_table(pd.DataFrame(checks, columns=["Check", "Result"]), wrap_cols=("Result",))

ui.code_expander("scripts/clean_psy2022.py", "python")
ui.code_expander("scripts/build_dataset.py", "python")
ui.footer()
