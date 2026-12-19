"""Text shown on the dashboard. Every number here was computed from
data/processed/group1_education_wide.csv or read off the charts in outputs/figures."""

TITLE = ("Visualization of Basic Education Participation, Retention and Achievement "
         "Indicators Across Philippine Regions Using ggplot2 and Seaborn")
SHORT_TITLE = "Basic Education Across Philippine Regions"
COURSE = "ITD112 Data Visualization Techniques · ITD105 Big Data Analytics · IT4D"
GROUP = "Group 1 · Education and Student Academic Performance"
MEMBERS = ["Kc Jane Abirin", "Shirley Mae S. Derong", "Manuel John R. Mabalod", "Alsodais Manungering"]
INSTRUCTOR = "Johnny Logronio Curaza"
SOURCE = "DepEd data published by PSA, 2019 and 2022 Philippine Statistical Yearbooks (Ch. 10)"

RESEARCH_QUESTIONS = [
    "Do regions with higher cohort survival rates also have higher NAT mean percentage scores, "
    "and which regions depart from this pattern?",
    "How did net enrolment and cohort survival rates change in each region between SY 2015–2016 "
    "and SY 2020–2021, and did SY 2020–2021 differ from earlier years?",
    "Which regions and school years stand out as high or low on the heatmaps, and which "
    "indicators are most strongly correlated?",
    "Into what groups do the regions fall when clustered on their standardized indicators, "
    "and what sets each group apart?",
    "In what ways do ggplot2 and Seaborn differ when producing the same four charts, in terms "
    "of code, customization and readability?",
]

# ---------------------------------------------------------------- charts
CHARTS = {
    "scatter": {
        "num": 1,
        "name": "Scatterplot",
        "rq": 0,
        "question": "Do regions that keep more pupils until Grade 6 also score higher on the Grade 6 NAT?",
        "variables": [("x", "Elementary cohort survival rate (%)"),
                      ("y", "Grade 6 NAT mean percentage score, overall"),
                      ("colour", "School year (SY 2015–2016 and SY 2016–2017)"),
                      ("points", "17 regions × 2 school years = 34")],
        "files": [("R_01_scatterplot.png", "PY_01_scatterplot.png")],
        "r_script": "r/01_scatterplot.R",
        "py_script": "python/01_scatterplot.py",
        "functions": ("ggplot() + geom_point() + geom_smooth(method = \"lm\")",
                      "sns.scatterplot() + sns.regplot()"),
        "method": "Only the two school years that have both survival and Grade 6 NAT data are used. "
                  "NAT scores are compared within a year, never across years, because the national "
                  "score fell from 69.10 to 41.45 between SY 2014–2015 and SY 2015–2016. "
                  "A dashed least-squares line is drawn for each year and Pearson's r is shown in the legend.",
        "reading": [
            "The expected pattern does not appear. In both years the fitted line slopes down, not up: "
            "Pearson r = −0.38 in SY 2015–2016 (p = 0.137) and −0.45 in SY 2016–2017 (p = 0.069). "
            "Neither is significant at the 5% level with 17 regions.",
            "BARMM drives most of that slope. It has by far the lowest survival rate (39.36% and 67.83%) "
            "yet one of the highest NAT scores (45.32 in both years). With BARMM removed, r becomes −0.35 "
            "and +0.06, and the Spearman rank correlation is close to zero (−0.18 and −0.01).",
            "Regions that keep almost all pupils do not score best. CALABARZON reached 100.00% survival "
            "in SY 2016–2017 but scored 37.67, and Central Visayas (95.65%) had the lowest NAT score that "
            "year (35.30). Caraga had the top score (45.39) with 92.73% survival, just below the median.",
        ],
        "takeaway": "Across regions, keeping pupils in school and their Grade 6 test scores are not "
                    "positively related in this data. Region-level averages cannot tell us why; one "
                    "possibility to test later is that low-survival regions test a more selected group of pupils.",
        "numbers": [("r, SY 2016–17", "−0.45"), ("r without BARMM", "+0.06"), ("p-value", "0.069")],
    },
    "line": {
        "num": 2,
        "name": "Line plot",
        "rq": 1,
        "question": "How did elementary cohort survival move in each region from SY 2015–2016 to SY 2020–2021?",
        "variables": [("x", "School year, SY 2015–2016 to SY 2020–2021"),
                      ("y", "Elementary cohort survival rate (%)"),
                      ("lines", "One per region, grouped into Luzon, Visayas and Mindanao panels"),
                      ("dashed", "National (Philippines) series")],
        "files": [("R_02_lineplot.png", "PY_02_lineplot.png")],
        "r_script": "r/02_lineplot.R",
        "py_script": "python/02_lineplot.py",
        "functions": ("ggplot() + geom_line() + facet_wrap(~ island_group)",
                      "sns.lineplot() on three matplotlib subplots"),
        "method": "Regions are split into three panels by island group so that 17 lines stay readable. "
                  "Each line is labelled at its end instead of using a legend, and the national series is "
                  "repeated as a dashed black line in every panel for reference.",
        "reading": [
            "From SY 2015–2016 to SY 2019–2020 most regions rose. The national rate climbed from 87.52% "
            "to 97.18%, and the number of regions at 95% or above grew from 0 to 16.",
            "SY 2020–2021 breaks the trend. Survival fell in 16 of 17 regions and the national rate dropped "
            "14.16 points to 83.02%. The steepest falls were in NCR (−25.34 points, to 69.83%), Davao (−21.94), "
            "CALABARZON (−21.47) and Bicol (−18.18).",
            "A few regions barely moved: Cagayan Valley (+0.60, to 98.89%), Eastern Visayas (−0.13) and "
            "Ilocos (−1.59). BARMM stays the lowest line in every year.",
        ],
        "takeaway": "The 2020–2021 drop is sharp and uneven: largest in NCR, Davao and CALABARZON, smallest in "
                    "Cagayan Valley and Eastern Visayas. It coincides "
                    "with the first year of distance learning, but the chart cannot separate a real change in "
                    "retention from changes in how enrolment was counted that year.",
        "numbers": [("National, SY 2019–20", "97.18%"), ("National, SY 2020–21", "83.02%"), ("Regions that fell", "16 of 17")],
    },
    "heatmap": {
        "num": 3,
        "name": "Heatmap",
        "rq": 2,
        "question": "Which regions and years stand out, and which indicators move together?",
        "variables": [("3a rows × columns", "17 regions × 6 school years, elementary cohort survival (%)"),
                      ("3b rows × columns", "13 indicators × 13 indicators, SY 2016–2017"),
                      ("3b cell value", "Spearman rank correlation across the 17 regions")],
        "files": [("R_03a_heatmap_survival.png", "PY_03a_heatmap_survival.png"),
                  ("R_03b_heatmap_correlation.png", "PY_03b_heatmap_correlation.png")],
        "r_script": "r/03_heatmap.R",
        "py_script": "python/03_heatmap.py",
        "functions": ("ggplot() + geom_tile() + scale_fill_distiller()",
                      "sns.heatmap(annot=True)"),
        "method": "Heatmap 3a keeps the PSA region order so it reads like the source table. Heatmap 3b uses "
                  "SY 2016–2017, the only school year with all 13 indicators for every region, and Spearman "
                  "correlation because 17 regions are too few to assume normality.",
        "reading": [
            "3a: BARMM is the lowest cell in every school year (39.36% to 76.72%). CALABARZON is the highest "
            "from SY 2016–2017 to SY 2019–2020, peaking at 100.00%. The SY 2020–2021 column is visibly lighter "
            "than SY 2019–2020; the median region fell from 96.44% to 85.07%.",
            "3b: the strongest positive pairs are junior high and senior high enrolment (ρ = 0.96) and the four "
            "Grade 10 NAT subjects with each other (0.90 to 0.98). Senior high enrolment also tracks junior high "
            "survival (0.81).",
            "3b also shows negative pairs: Grade 6 NAT against Grade 10 NAT (−0.42) and Grade 6 mathematics against "
            "elementary survival (−0.47). Elementary enrolment, by contrast, goes with Grade 10 NAT (0.54).",
        ],
        "takeaway": "Participation indicators move together, and Grade 10 scores go with them. Grade 6 scores "
                    "behave differently, which matches the scatterplot: higher retention at elementary level "
                    "does not come with higher Grade 6 scores.",
        "numbers": [("JHS NER ~ SHS NER", "0.96"), ("G6 NAT ~ G10 NAT", "−0.42"), ("Median, SY 2020–21", "85.07%")],
    },
    "cluster": {
        "num": 4,
        "name": "Cluster map",
        "rq": 3,
        "question": "Which regions have similar profiles across all 13 indicators?",
        "variables": [("rows", "17 regions"), ("columns", "13 indicators, SY 2016–2017"),
                      ("cell value", "z-score (indicator mean 0, sample SD 1)"),
                      ("method", "Ward's linkage, Euclidean distance, cut into 3 groups")],
        "files": [("R_04_clustermap.png", "PY_04_clustermap.png")],
        "r_script": "r/04_clustermap.R",
        "py_script": "python/04_clustermap.py",
        "functions": ("pheatmap(clustering_method = \"ward.D2\")",
                      "sns.clustermap(method = \"ward\")"),
        "method": "Each indicator is converted to a z-score so that enrolment rates near 95 and NAT scores near "
                  "40 count equally. Regions and indicators are both clustered. R's ward.D2 and SciPy's ward "
                  "use the same criterion, and cutting each tree into three groups gave the same regions in "
                  "both tools.",
        "reading": [
            "Group A is BARMM alone. It sits more than 2 SD below the mean on all three enrolment rates and on "
            "elementary survival (elementary NER 77.3%, SHS NER 6.0%) and about 2.5 SD below on Grade 10 NAT (37.2), "
            "yet about 2 SD above the mean on Grade 6 NAT (45.3). Its junior high survival (80.9%) is close to average.",
            "Group B (Bicol, Cagayan Valley, Caraga, MIMAROPA, SOCCSKSARGEN, Zamboanga Peninsula) is near the "
            "average on elementary enrolment and survival, below it on junior high survival (79.0%) and "
            "Grade 10 NAT, and above it on Grade 6 NAT (mean 40.5).",
            "Group C (CALABARZON, CAR, Central Luzon, Central Visayas, Davao, Eastern Visayas, Ilocos, NCR, "
            "Northern Mindanao, Western Visayas) is above average on enrolment, survival and Grade 10 NAT, "
            "and below average on Grade 6 NAT (mean 38.1).",
        ],
        "takeaway": "The regions split less by island group than by a trade-off between Grade 6 scores and "
                    "everything else. Groups B and C each combine regions from more than one island group.",
        "numbers": [("Groups", "3"), ("Group C size", "10 regions"), ("R = Python", "same groups")],
    },
}

CLUSTER_NAMES = {
    "A": ("BARMM", "Very low enrolment and elementary survival, high Grade 6 NAT"),
    "B": ("Bicol, Cagayan Valley, Caraga, MIMAROPA, SOCCSKSARGEN, Zamboanga Pen.",
          "Below-average participation, above-average Grade 6 NAT"),
    "C": ("CALABARZON, CAR, Central Luzon, Central Visayas, Davao, Eastern Visayas, Ilocos, NCR, "
          "Northern Mindanao, Western Visayas",
          "Above-average participation, retention and Grade 10 NAT"),
}

COLOUR_SCALES = [
    ("3a · YlGnBu (sequential)",
     "Light yellow marks the lowest survival rates (about 40%) and dark blue the highest (close to 100%). "
     "Each cell also prints its value, so colour shows the pattern and the number gives the exact rate. "
     "Both tools use the same palette, stretched from the lowest value in the grid (39.36) to the highest (100.00)."),
    ("3b · BrBG (diverging, centred at 0)",
     "Teal and green mean two indicators rise together across regions (positive ρ); brown means one rises while "
     "the other falls (negative ρ); near-white means little relationship. The scale is fixed from −1 to +1 so "
     "the strength of a colour means the same thing in every cell."),
    ("Cluster map · RdBu (diverging, centred at 0)",
     "Red cells are above the regional average for that indicator and blue cells below it, in standard "
     "deviations (z-scores from −3 to +3)."),
]

STRENGTHS = [
    ("ggplot2 (R)",
     ["One grammar for every chart: data, aesthetics and layers, so the four scripts share one structure.",
      "facet_wrap() split the line plot into island-group panels in one line.",
      "One theme() call controlled fonts, grid and legend for the whole chart."],
     ["No built-in clustered heatmap: the cluster map needed pheatmap, which is not a ggplot2 object and is "
      "styled differently.",
      "Numbers inside heatmap cells need a separate geom_text() layer and a rule for white text on dark cells.",
      "pheatmap's PNG output needed the Cairo device to print the en dash in the title."]),
    ("Seaborn (Python)",
     ["sns.heatmap(annot=True) and sns.clustermap() produce the annotated heatmap and the cluster map directly.",
      "Works on pandas DataFrames, and clustering uses SciPy's tested linkage functions.",
      "Short code for single-panel charts."],
     ["Multi-panel layouts, shared axes and end-of-line labels needed matplotlib code written by hand.",
      "Fit lines per school year needed a loop of sns.regplot() calls.",
      "The cluster map's colour bar overlapped the dendrogram until its position was set manually."]),
]

SUITABILITY = ("Both tools produced every required chart from the same CSV, with identical correlations and "
               "cluster groups, so either is suitable for this case study. ggplot2 fit the faceted regional "
               "trend chart best; Seaborn needed less code for the correlation heatmap and the cluster map. "
               "Neither was better overall: each was easier for different charts.")

# ---------------------------------------------------------------- R vs Python
TOOL_ROWS = [
    ("Scatterplot", "geom_point() + geom_smooth(method = \"lm\")", "scatterplot() + regplot()",
     "Both need an extra layer for the fit line. ggplot2 maps colour and shape to year in one aes() call; "
     "Seaborn needs a loop to add one regplot per year."),
    ("Line plot", "facet_wrap(~ island_group)", "three plt.subplots() axes",
     "Facets are one line in ggplot2. In Python the panels, shared y-axis and national line are set up by hand."),
    ("Heatmap", "geom_tile() + geom_text()", "heatmap(annot=True)",
     "Seaborn writes the numbers in each cell with one argument. ggplot2 needs a text layer and a rule for "
     "white text on dark cells."),
    ("Cluster map", "pheatmap() (extra package)", "clustermap() (built in)",
     "ggplot2 has no cluster map, so R uses pheatmap. Seaborn has it built in. Both produce the same tree "
     "and the same three groups."),
]

TOOL_NOTES = [
    ("Code length", "Counting non-blank, non-comment lines, the R scripts are shorter for the scatterplot (38 vs 53 lines) and cluster map (33 vs 41); "
     "the Python scripts are shorter for the heatmaps (45 vs 47). Shared settings live in r/common.R and python/common.py."),
    ("Customization", "ggplot2 changes the whole look through one theme() call. Seaborn sets the style, then "
     "matplotlib calls adjust individual parts such as tick rotation and colour-bar position."),
    ("Readability of output", "Defaults differ: ggplot2 gives a grey grid and legend outside the plot; Seaborn's "
     "whitegrid style puts the legend inside. After matching colours and labels, the two sets look alike."),
    ("Same numbers", "Both tools read the same CSV. Spearman correlations agree to 2.2 × 10⁻¹⁶ and the "
     "three cluster groups are identical, so differences between the charts are visual only."),
]

# ---------------------------------------------------------------- findings
FINDINGS = [
    ("Retention and achievement are not positively linked",
     "Across 17 regions, higher elementary survival does not come with higher Grade 6 NAT scores "
     "(r = −0.38 and −0.45, both not significant). BARMM is the clearest exception: lowest survival, "
     "among the highest scores."),
    ("SY 2020–2021 broke a four-year rise in survival",
     "National elementary survival rose from 87.52% to 97.18% by SY 2019–2020, then fell to 83.02%. "
     "16 of 17 regions declined, the most in NCR, Davao, CALABARZON and Bicol."),
    ("Senior high enrolment grew but stays the weakest level",
     "National senior high NER rose from 37.38% in SY 2016–2017 to 49.48% in SY 2020–2021, while elementary "
     "NER eased from 96.15% to 89.11%. In SY 2016–2017 regional SHS NER ranged from 6.02% (BARMM) to 55.32% (NCR)."),
    ("Participation indicators move together",
     "Regions with high junior high enrolment also have high senior high enrolment (ρ = 0.96) and higher "
     "Grade 10 scores. Grade 6 scores move the other way."),
    ("Three regional profiles, not three island groups",
     "Clustering puts BARMM alone; Bicol, Cagayan Valley, Caraga, MIMAROPA, SOCCSKSARGEN and Zamboanga "
     "Peninsula in a second group; and ten regions, including NCR and CALABARZON, in a third. R and Python give identical groups."),
]

CONCLUSION = (
    "The charts show wide and persistent regional gaps in participation and retention, a sharp fall in "
    "elementary survival in SY 2020–2021 and no positive link between retention and Grade 6 test scores. "
    "These are descriptive findings from regional averages: they point to where to look, not to causes."
)

RECOMMENDATIONS = [
    "Read regional NAT results next to enrolment and survival, not on their own; a high score in a "
    "low-retention region may reflect who is still in school to take the test.",
    "Check SY 2020–2021 survival figures against later school years before treating the drop as lasting.",
    "Extend the study to division level and to NAT results after SY 2016–2017 once PSA publishes them by region.",
]

CHALLENGES = [
    ("Two yearbooks, overlapping years",
     "SY 2017–2018 and SY 2018–2019 appear in both the 2019 and 2022 yearbooks. 539 of 540 overlapping values "
     "matched. The one difference (Caraga, male elementary NER 2017–18: 96.89 vs 96.69) was resolved by "
     "keeping the 2022 value."),
    ("Uneven coverage",
     "Regional NAT stops at SY 2016–2017, and Grade 10 NAT for SY 2015–2016 covers only four regions. "
     "SY 2016–2017 is the only year with all 13 indicators, so the correlation heatmap and cluster map use it."),
    ("A break in the NAT series",
     "The national Grade 6 score fell from 69.10 to 41.45 in one year, too large to reflect learning alone. "
     "NAT scores are therefore compared only within a school year."),
    ("Values above 100%",
     "Net enrolment exceeds 100% in four cases (e.g. Central Visayas 101.55% in SY 2016–2017). These are kept "
     "as published, since they come from population estimates used as denominators."),
    ("Region names that changed",
     "ARMM became BARMM in 2019 and is treated as one series, ARMM/BARMM. The Negros Island Region and "
     "'Unknown' rows, reported only in some years, were dropped."),
    ("Making R and Python agree",
     "Both tools read one processed CSV and share a region lookup (order, island group, colour). Cluster "
     "groups were compared as sets, because R and Python number the groups differently."),
    ("Small n",
     "With 17 regions, a single outlier such as BARMM can change a correlation's sign. Spearman rank "
     "correlation and results with and without BARMM are reported."),
]

PREP_STEPS = [
    ("Collect", "Downloaded the five Chapter 10 Excel tables from the 2022 Philippine Statistical Yearbook and "
     "transcribed seven revised tables (10.2, 10.3a, 10.3b, 10.4, 10.5, 10.8, 10.9) from the PSA errata page "
     "for the 2019 yearbook.", "data/raw/"),
    ("Reshape", "Turned each table from wide form (one column per year and sex) into long form: one row per "
     "region, school year, indicator and sex. Header rows, notes and blank rows were skipped.",
     "scripts/clean_psy2022.py"),
    ("Standardize regions", "Trimmed spaces in region names, merged ARMM and BARMM into ARMM/BARMM, and dropped "
     "the NIR and 'Unknown' rows.", "scripts/build_dataset.py"),
    ("Reconcile yearbooks", "Compared the 540 values found in both yearbooks: 539 identical, 1 different. "
     "The 2022 value was kept wherever both exist.", "scripts/build_dataset.py"),
    ("Merge", "Kept the both-sexes figures and pivoted to one row per region and school year with 13 indicator "
     "columns: 17 regions × 7 years + 7 national rows = 126 rows.", "data/processed/group1_education_wide.csv"),
    ("Label", "Added a shared lookup of short names, island groups and colours, and a table of indicator labels, "
     "read by both R and Python.", "data/processed/region_lookup.csv"),
    ("Standardize for clustering", "Converted the 13 indicators for SY 2016–2017 to z-scores (sample SD) "
     "inside the cluster-map scripts only. The CSV keeps the original percentages.", "r/04_clustermap.R"),
]

REFERENCES = [
    "Albert, J. R. G., & Raymundo, M. J. M. (2016). <i>Trends in out-of-school children and other basic "
    "education statistics</i> (PIDS Discussion Paper Series No. 2016-39). Philippine Institute for Development Studies.",
    "David, C. C., Albert, J. R. G., & Vizmanos, J. F. V. (2018). <i>Out-of-school children: Changing landscape "
    "of school attendance and barriers to completion</i> (PIDS Discussion Paper Series No. 2018-25). "
    "Philippine Institute for Development Studies.",
    "Kolde, R. (2019). <i>pheatmap: Pretty heatmaps</i> (R package version 1.0.12) [Computer software]. "
    "https://CRAN.R-project.org/package=pheatmap",
    "McKinney, W. (2010). Data structures for statistical computing in Python. In S. van der Walt & J. Millman "
    "(Eds.), <i>Proceedings of the 9th Python in Science Conference</i> (pp. 56–61). "
    "https://doi.org/10.25080/Majora-92bf1922-00a",
    "Philippine Statistics Authority. (n.d.-a). <i>Cohort survival rate</i>. https://psa.gov.ph/content/cohort-survival-rate",
    "Philippine Statistics Authority. (n.d.-b). <i>Errata: 2019 Philippine Statistical Yearbook (PSY)</i>. "
    "https://psa.gov.ph/content/errata-2019-philippine-statistical-yearbook-psy",
    "Philippine Statistics Authority. (2019). <i>2019 Philippine statistical yearbook</i> [Data set]. "
    "https://psa.gov.ph/philippine-statistical-yearbook",
    "Philippine Statistics Authority. (2022). <i>2022 Philippine statistical yearbook</i> [Data set]. "
    "https://psa.gov.ph/philippine-statistical-yearbook",
    "Waskom, M. L. (2021). seaborn: Statistical data visualization. <i>Journal of Open Source Software, 6</i>(60), "
    "Article 3021. https://doi.org/10.21105/joss.03021",
    "Wickham, H. (2016). <i>ggplot2: Elegant graphics for data analysis</i> (2nd ed.). Springer. "
    "https://doi.org/10.1007/978-3-319-24277-4",
    "World Bank. (2020). <i>Philippines basic education public expenditure review</i> (Report No. AUS0000920).",
]
