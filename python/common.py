"""Shared settings for the Python (Seaborn) charts.

Dataset: group1_education_wide.csv, built from DepEd data published by the
Philippine Statistics Authority (PSA) in the 2019 and 2022 Philippine
Statistical Yearbooks, Chapter 10. One row = one region in one school year.

The R scripts in ../r use the same CSV files and the same settings, so the
R and Python outputs can be compared fairly.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # draw to files, no window needed
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
FIGURES = ROOT / "outputs" / "figures"
FIGURES.mkdir(parents=True, exist_ok=True)

SOURCE_NOTE = "Source: DepEd data published by PSA, 2019 and 2022 Philippine Statistical Yearbooks (Ch. 10)."

# Official region order used by PSA tables (NCR, CAR, then Regions I to XIII, then BARMM)
REGION_ORDER = [
    "NCR", "CAR", "I - Ilocos Region", "II - Cagayan Valley", "III - Central Luzon",
    "IV-A CALABARZON", "MIMAROPA", "V - Bicol Region", "VI - Western Visayas",
    "VII - Central Visayas", "VIII - Eastern Visayas", "IX - Zamboanga Peninsula",
    "X - Northern Mindanao", "XI - Davao Region", "XII - SOCCSKSARGEN",
    "XIII - Caraga", "ARMM/BARMM",
]
ISLAND_ORDER = ["Luzon", "Visayas", "Mindanao"]
YEAR_COLORS = {"2015-2016": "#0F9D8F", "2016-2017": "#E9A23B"}


def load_data():
    """Return (regions, national, lookup, labels).

    regions  : the 119 regional rows, with short names and island groups added
    national : the 7 rows for the whole Philippines (used only as a reference line)
    """
    wide = pd.read_csv(DATA / "group1_education_wide.csv")
    lookup = pd.read_csv(DATA / "region_lookup.csv")
    labels = pd.read_csv(DATA / "indicator_labels.csv")

    national = wide[wide["is_national"]].copy()
    regions = wide[~wide["is_national"]].merge(lookup, on="region", how="left")

    # Every region must have a lookup row; stop early if a name does not match
    missing = regions.loc[regions["short_name"].isna(), "region"].unique()
    if len(missing):
        raise ValueError(f"Regions missing from region_lookup.csv: {missing}")
    return regions, national, lookup, labels


def short_year(sy):
    """'2015-2016' -> '2015–16' for compact axis labels."""
    start, end = sy.split("-")
    return f"{start}–{end[2:]}"


def set_style():
    """White background and readable font sizes (the same images go into the paper)."""
    sns.set_theme(style="whitegrid", context="notebook", font_scale=1.05)
    plt.rcParams.update({
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "axes.titleweight": "bold",
        "axes.titlesize": 14,
        "axes.labelsize": 12,
        "savefig.dpi": 200,
        "savefig.bbox": "tight",
    })


def spread_labels(values, min_gap, low, high):
    """Nudge label positions apart so end-of-line labels do not overlap.

    Same rule as spread_labels() in r/common.R: sort, push each label at
    least `min_gap` above the one below it, then shift down if the top
    label goes past `high`.
    """
    order = sorted(range(len(values)), key=lambda i: values[i])
    placed = [0.0] * len(values)
    previous = low - min_gap
    for i in order:
        y = max(values[i], previous + min_gap)
        placed[i] = y
        previous = y
    overflow = max(placed) - high if placed else 0
    if overflow > 0:
        placed = [y - overflow for y in placed]
    return placed


def save(fig, name):
    path = FIGURES / name
    fig.savefig(path)
    plt.close(fig)
    print(f"saved {path.relative_to(ROOT)}")
