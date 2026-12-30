# Basic Education Across Philippine Regions

**Visualization of Basic Education Participation, Retention and Achievement Indicators Across Philippine Regions Using ggplot2 and Seaborn**

Group 1 · ITD112 Data Visualization Techniques and ITD105 Big Data Analytics

## Members

| Full Name | Student ID | Section |
|---|---|---|
| Kc Jane Abirin | 2023-3771 | IT4D |
| Shirley Mae S. Derong | 2023-0866 | IT4D |
| Manuel John R. Mabalod | 2023 - 1271 | IT4D |
| Alsodais Manungering | 2023- | IT4D |
Instructor: Johnny Logronio Curaza

![Dashboard overview](docs/screenshots/01_overview.png)

## Overview

This repository holds the data, code, charts and dashboard for our case study on basic education in the 17 regions of the Philippines from SY 2014–2015 to SY 2020–2021. We combine three kinds of DepEd indicators, published by the Philippine Statistics Authority (PSA):

- **Participation:** net enrolment rate (NER) for elementary, junior high and senior high school
- **Retention:** cohort survival rate (CSR) for elementary and junior high school
- **Achievement:** National Achievement Test (NAT) mean percentage scores for Grades 6 and 10 (overall, mathematics, English, science)

Each of four chart types (scatterplot, line plot, heatmap and cluster map) is built twice from the same CSV: once with **ggplot2 in R** and once with **Seaborn in Python**. A Streamlit dashboard presents the dataset, the charts, our interpretations and the R vs Python comparison.

## Files

| Path | What it is |
|---|---|
| `data/raw/psy2019/` | Revised Tables 10.2, 10.3a, 10.3b, 10.4, 10.5, 10.8, 10.9 of the 2019 Philippine Statistical Yearbook (PSA errata page), transcribed to CSV |
| `data/raw/psy2022/` | Tables 10.2b, 10.3a, 10.3b, 10.4, 10.5 of the 2022 Philippine Statistical Yearbook (original Excel files) |
| `data/processed/group1_education_wide.csv` | **Main dataset**: 126 rows × 16 columns, one row per region and school year |
| `data/processed/group1_education_long.csv` | Every value with its sex breakdown and source table |
| `data/processed/region_lookup.csv` | Short region names, island groups and colours shared by R and Python |
| `data/processed/indicator_labels.csv` | Labels for the 13 indicators |
| `scripts/clean_psy2022.py` | Reshapes the 2022 Excel tables into long form |
| `scripts/build_dataset.py` | Merges both yearbooks, checks overlaps and writes the processed CSVs |
| `r/01_scatterplot.R` … `r/04_clustermap.R` | ggplot2 and pheatmap charts (`r/common.R` holds shared settings) |
| `python/01_scatterplot.py` … `python/04_clustermap.py` | Seaborn charts (`python/common.py` holds shared settings) |
| `outputs/figures/` | The 10 chart images (`R_*` and `PY_*`) |
| `outputs/*_cluster_membership.csv` | Cluster groups from R and from Python |
| `app/` | Streamlit dashboard (`app/streamlit_app.py` is the entry point) |
| `run_all.sh` | Rebuilds the dataset and every chart from the raw tables |

## Method

1. **Collect** the PSA yearbook tables (2019 revised and 2022).
2. **Reshape** each table from wide (one column per year and sex) to long form.
3. **Standardize** region names: ARMM and BARMM become one series, ARMM/BARMM; NIR and "Unknown" rows are dropped.
4. **Reconcile** the two yearbooks: 540 values appear in both; 539 match, and the 2022 value is kept for the one that differs.
5. **Merge** into one row per region and school year with 13 indicator columns, both sexes.
6. **Chart** the same data in R and in Python, then compare.

| Chart | Data | Settings |
|---|---|---|
| Scatterplot | Elementary CSR vs Grade 6 NAT overall, SY 2015–16 and 2016–17 (34 points) | Least-squares line per year, Pearson r in legend |
| Line plot | Elementary CSR, SY 2015–16 to 2020–21 | One panel per island group, national series dashed |
| Heatmap 3a | Elementary CSR, 17 regions × 6 school years | YlGnBu, values in cells |
| Heatmap 3b | 13 × 13 indicators, SY 2016–17 | Spearman correlation, BrBG, limits −1 to 1 |
| Cluster map | 17 regions × 13 indicators, SY 2016–17 | z-scores (sample SD), Ward's linkage, Euclidean distance, 3 groups |

SY 2016–2017 is the only school year with all 13 indicators for every region, so the correlation heatmap and cluster map use it. NAT scores are compared only within a school year, because the national Grade 6 score fell from 69.10 to 41.45 between SY 2014–15 and SY 2015–16.

## How to run

You need Python 3.10 or newer and R 4.x.

```bash
# 1. Install Python packages
pip install -r requirements.txt

# 2. Install R packages (once)
Rscript r/install_packages.R

# 3. Rebuild the dataset and all charts (optional; outputs are already in the repo)
bash run_all.sh

# 4. Start the dashboard
streamlit run app/streamlit_app.py
```

Run every command from the repository root. On Windows without bash, run the lines inside `run_all.sh` one by one.

The dashboard opens in dark mode; switch to light mode with the toggle in the sidebar.

## Results

| | |
|---|---|
| ![Scatterplot page](docs/screenshots/04_scatterplot.png) | ![Heatmap page](docs/screenshots/05_heatmap.png) |
| ![Cluster map page](docs/screenshots/06_clustermap.png) | ![R vs Python page](docs/screenshots/07_r_vs_python.png) |

### Preliminary findings

1. **Retention and achievement are not positively linked.** Across regions, elementary survival and Grade 6 NAT are weakly negatively related (r = −0.38 in SY 2015–16, −0.45 in SY 2016–17; neither significant). BARMM has the lowest survival but among the highest scores.
2. **SY 2020–2021 broke a four-year rise in survival.** National elementary survival rose from 87.52% to 97.18% by SY 2019–20, then fell to 83.02%. Survival fell in 16 of 17 regions, most in NCR (−25.34 points), Davao, CALABARZON and Bicol.
3. **Senior high enrolment grew but remains the weakest level.** National SHS NER rose from 37.38% (SY 2016–17) to 49.48% (SY 2020–21).
4. **Participation indicators move together.** Junior and senior high NER correlate at ρ = 0.96; Grade 6 NAT moves the other way.
5. **Three regional profiles.** BARMM alone; Bicol, Cagayan Valley, Caraga, MIMAROPA, SOCCSKSARGEN and Zamboanga Peninsula; and ten regions including NCR and CALABARZON. R and Python give identical groups.

### R vs Python

Both tools read the same CSV, give the same Spearman correlations (largest difference 2.2 × 10⁻¹⁶) and the same cluster groups. ggplot2 needed less code for facets and theming; Seaborn needed less for annotated heatmaps and has a built-in cluster map, while R needs the pheatmap package.

## Limitations

- Regional averages hide differences among divisions, schools and learners.
- Regional NAT results stop at SY 2016–17; Grade 10 NAT for SY 2015–16 covers only four regions.
- SY 2020–21 figures may reflect changes in how schools operated and reported during distance learning.
- With 17 regions, one outlier can change a correlation's sign.
- The charts describe patterns; they cannot establish cause and effect.

## Data source

DepEd data published by the Philippine Statistics Authority: *2019 Philippine Statistical Yearbook* (revised tables, errata page) and *2022 Philippine Statistical Yearbook*, Chapter 10. https://psa.gov.ph/philippine-statistical-yearbook

## Credits

Group 1, IT4D, College of Computer Studies, MSU-IIT. Charts made with ggplot2 (Wickham, 2016), pheatmap (Kolde, 2019), Seaborn (Waskom, 2021) and pandas (McKinney, 2010). Dashboard built with Streamlit and Plotly.
