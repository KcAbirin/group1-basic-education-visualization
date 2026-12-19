"""Combine PSA 2022 Philippine Statistical Yearbook Chapter 10 tables
(10.2b, 10.3a, 10.3b, 10.4, 10.5) into tidy long and wide CSV files."""
import sys, glob, re, pandas as pd

src, out = sys.argv[1], sys.argv[2]
INDICATOR = {
    "T10_2b": "ner_elementary", "T10_3a": "ner_jhs", "T10_3b": "ner_shs",
    "T10_4": "csr_elementary", "T10_5": "csr_jhs",
}
rows = []
for f in sorted(glob.glob(src + "/*.xlsx")):
    key = re.search(r"(T10_\w+)\.xlsx$", f).group(1)
    df = pd.read_excel(f, header=None)
    hdr_row = df.index[df[0].astype(str).str.strip() == "Region"][0]
    years = df.iloc[hdr_row].ffill()          # school year spans 3 columns
    sexes = df.iloc[hdr_row + 1]
    body = df.iloc[hdr_row + 2:]
    for _, r in body.iterrows():
        name = r[0]
        if pd.isna(name) or str(name).startswith(("Notes", "Source")) or str(name).strip()[:2] in ("2.", "3."):
            continue
        if r[1:].isna().all():
            continue
        region = re.sub(r"\s+", " ", str(name)).strip()
        for c in range(1, df.shape[1]):
            if pd.isna(r[c]):
                continue
            rows.append({
                "region": region,
                "is_national": region == "Philippines",
                "school_year": str(years[c]).strip(),
                "indicator": INDICATOR[key],
                "sex": str(sexes[c]).strip().lower(),
                "value_pct": float(r[c]),
                "source_table": "PSY 2022 Table " + key.replace("T", "").replace("_", "."),
            })

long = pd.DataFrame(rows)
long.to_csv(out + "/psy2022_education_long.csv", index=False)
wide = (long[long.sex == "total"]
        .pivot_table(index=["region", "is_national", "school_year"],
                     columns="indicator", values="value_pct")
        .reset_index())
wide.columns.name = None
wide.to_csv(out + "/psy2022_education_wide_total.csv", index=False)

print("long rows:", len(long), "| wide rows:", len(wide))
print("regions (excl. national):", long.loc[~long.is_national, "region"].nunique())
print("school years:", sorted(long.school_year.unique()))
print("indicators:", sorted(long.indicator.unique()))
print("missing cells in wide:", int(wide.isna().sum().sum()))
print("duplicate keys:", int(long.duplicated(["region","school_year","indicator","sex"]).sum()))
print(wide.head(6).to_string())
