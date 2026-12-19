#!/usr/bin/env bash
# Rebuild the dataset and all charts from the raw PSA tables. Run from the repository root.
set -euo pipefail
mkdir -p data/interim outputs/figures
python scripts/clean_psy2022.py data/raw/psy2022 data/interim
python scripts/build_dataset.py data/raw/psy2019 data/interim/psy2022_education_long.csv data/processed
for f in python/0*.py; do echo "Python: $f"; python "$f"; done
for f in r/0*.R; do echo "R: $f"; Rscript "$f"; done
echo "Done. Charts are in outputs/figures/. Start the dashboard with: streamlit run app/streamlit_app.py"
