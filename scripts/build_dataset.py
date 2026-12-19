"""Build the Group 1 region-by-school-year dataset.

Inputs:
  psy2019/  CSVs of PSA 2019 PSY Tables 10.2, 10.3a, 10.3b, 10.4, 10.5, 10.8, 10.9
            (transcribed from https://psa.gov.ph/content/errata-2019-philippine-statistical-yearbook-psy)
  psy2022_education_long.csv  built by clean_psy2022.py from the 2022 PSY Excel files
Rule: where both yearbooks give a value (SY 2017-2018, 2018-2019), the 2022 value is kept
and any difference is reported.
"""
import sys, re, pandas as pd

d2019, long2022, out = sys.argv[1], sys.argv[2], sys.argv[3]

def sy(y):                      # "2016" -> "2016-2017"
    y = int(y); return f"{y}-{y+1}"

def norm_region(name):
    name = re.sub(r"\s+", " ", str(name)).strip()
    return "ARMM/BARMM" if name in ("ARMM", "BARMM") else name

ENROL = {"T10_2": "ner_elementary", "T10_3a": "ner_jhs", "T10_3b": "ner_shs",
         "T10_4": "csr_elementary", "T10_5": "csr_jhs"}
NAT = {"T10_8": "nat_g6", "T10_9": "nat_g10"}

rows = []
for key, ind in {**ENROL, **NAT}.items():
    df = pd.read_csv(f"{d2019}/{key}.csv")
    for _, r in df.iterrows():
        for col in df.columns[1:]:
            if pd.isna(r[col]):
                continue
            year, part = col.split("_", 1)
            rows.append({
                "region": norm_region(r["region"]),
                "school_year": sy(year),
                "indicator": ind if key in ENROL else f"{ind}_{part}",
                "sex": part if key in ENROL else "total",
                "value_pct": float(r[col]),
                "source_table": "PSY 2019 Table " + key[1:].replace("_", "."),
            })
l19 = pd.DataFrame(rows)
l19 = l19[~l19.region.isin(["NIR", "Unknown"])]   # rows exist for some years only

l22 = pd.read_csv(long2022).drop(columns="is_national")
l22["region"] = l22.region.map(norm_region)

keys = ["region", "school_year", "indicator", "sex"]
both = l19.merge(l22, on=keys, suffixes=("_2019", "_2022"))
diff = both[(both.value_pct_2019 - both.value_pct_2022).abs() > 0.005]
print("overlapping values checked:", len(both), "| differences:", len(diff))
if len(diff):
    print(diff[keys + ["value_pct_2019", "value_pct_2022"]].to_string())

combined = pd.concat([l22, l19.merge(l22[keys], on=keys, how="left", indicator=True)
                      .query("_merge == 'left_only'").drop(columns="_merge")])
combined["is_national"] = combined.region.eq("Philippines")
combined = combined.sort_values(keys).reset_index(drop=True)
combined.to_csv(f"{out}/group1_education_long.csv", index=False)

wide = (combined[combined.sex == "total"]
        .pivot_table(index=["region", "is_national", "school_year"], columns="indicator", values="value_pct")
        .reset_index())
wide.columns.name = None
order = ["region", "is_national", "school_year", "ner_elementary", "ner_jhs", "ner_shs",
         "csr_elementary", "csr_jhs"] + sorted(c for c in wide.columns if c.startswith("nat_"))
wide = wide[order].sort_values(["is_national", "region", "school_year"])
wide.to_csv(f"{out}/group1_education_wide.csv", index=False)

reg = wide[~wide.is_national]
print("regions:", reg.region.nunique(), "| school years:", sorted(reg.school_year.unique()))
print("wide rows (incl. national):", len(wide), "| long rows:", len(combined))
print("\nnon-missing regional values per indicator and school year:")
print(reg.groupby("school_year")[order[3:]].count().T.to_string())
