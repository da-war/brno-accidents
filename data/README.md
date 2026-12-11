# Data

Source: "Dopravní nehody" (traffic accidents), Brno open data portal, https://data.brno.cz,
Police of the Czech Republic records, downloaded 15 October 2026. Open data of the City of Brno.

| File | Rows × cols | Made by | Description |
|---|---|---|---|
| nehody.csv (not committed, 63 MB) | 74,099 × 69 | portal | raw export, one row per person involved |
| accidents.csv | 34,802 × 34 | src/aggregate.py | one row per accident, English names |
| accidents_clean.csv | 34,802 × 38 | src/prepare.py | cleaned, derived attributes |
| train.csv / test.csv | 27,841 / 6,961 | src/features.py | stratified 80/20 split, seed 42 |
| features_rfe30.csv | 30 | notebook 02 | selected feature names (RFE) |
| clusters_kmeans4.csv | 34,802 | notebook 04 | cluster id per accident |
| rules_injury.csv | ~300 | notebook 05 | association rules with injury consequent |
| results_*.csv | — | notebooks 03, 06 and the experiment scripts | every results table in the report |

Known issues in the raw data (handled in src/prepare.py): hour code 25 = unknown time (26 % of
accidents, mislabelled as "night" by the provider); two spellings of "no injury"; coordinates in
S-JTSK; uncoded fields p48a, p59d dropped; nine outcome columns removed as label leakage.

Rebuild everything: `python -m src.build_data` from the project root.
