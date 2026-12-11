"""Rebuild every file in data/ from the raw download. Run: python -m src.build_data"""
import pandas as pd
from .translate import translate
from .aggregate import aggregate
from .prepare import prepare
from .features import split

raw = pd.read_csv("data/nehody.csv", encoding="utf-8-sig", low_memory=False)
acc = aggregate(translate(raw));            acc.to_csv("data/accidents.csv", index=False)
clean = prepare(acc);                       clean.to_csv("data/accidents_clean.csv", index=False)
X_tr, X_te, y_tr, y_te = split(clean)
X_tr.assign(severity=y_tr.values).to_csv("data/train.csv", index=False)
X_te.assign(severity=y_te.values).to_csv("data/test.csv", index=False)
print("done:", acc.shape, clean.shape, X_tr.shape, X_te.shape)
