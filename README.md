# Predicting injury accidents in Brno (2010–2023)

Machine Learning course project, Mendel University in Brno.
Authors: Rana Dawar Abdullah, Muhammad Umer Ijaz. Supervisor: doc. Ing. František Dařena, Ph.D.

Data: "Dopravní nehody" open dataset, City of Brno (Police ČR records), 74,099 rows / 34,802 accidents.
Question: can we tell from the circumstances of an accident whether somebody got hurt?

## Folders

```
data/        nehody.csv (raw download, not in git), accidents.csv, accidents_clean.csv,
             my_train.csv, my_test.csv, result tables
notebooks/   my_01_data, my_02_prepare, my_03_classification, my_04_clustering,
             my_05_rules, my_06_advanced   (run in this order)
src/         helper code imported by the notebooks
report/      Project_Report.pdf, Project_Proposal.pdf, figures/
```

## Run

```bash
python3.12 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
# put the raw CSV from https://data.brno.cz into data/nehody.csv
python -m src.build_data
```

Then open the notebooks in VS Code and run them top to bottom. Seed 42 everywhere.