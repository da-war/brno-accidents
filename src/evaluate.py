"""Shared evaluation helpers (Module 3)."""
import numpy as np
import pandas as pd
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
                             roc_auc_score, confusion_matrix)
from sklearn.model_selection import StratifiedKFold, cross_validate

CV = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
SCORING = {"accuracy": "accuracy", "precision": "precision", "recall": "recall",
           "f1": "f1", "roc_auc": "roc_auc"}


def cv_report(model, X, y, name):
    """5-fold stratified CV; returns one row of mean ± std per metric."""
    r = cross_validate(model, X, y, cv=CV, scoring=SCORING, n_jobs=-1)
    row = {"model": name}
    for m in SCORING:
        s = r[f"test_{m}"]
        row[m] = s.mean()
        row[m + "_std"] = s.std()
    row["fit_s"] = r["fit_time"].mean()
    row["predict_s"] = r["score_time"].mean()
    return row


def test_report(model, X_test, y_test, name, threshold=0.5):
    """Metrics on the held-out test set for a fitted model."""
    proba = model.predict_proba(X_test)[:, 1]
    pred = (proba >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_test, pred).ravel()
    return {"model": name, "accuracy": accuracy_score(y_test, pred),
            "precision": precision_score(y_test, pred), "recall": recall_score(y_test, pred),
            "f1": f1_score(y_test, pred), "roc_auc": roc_auc_score(y_test, proba),
            "tn": tn, "fp": fp, "fn": fn, "tp": tp}


def fmt(rows):
    df = pd.DataFrame(rows).set_index("model")
    cols = [c for c in df.columns if not c.endswith("_std")]
    return df[cols].round(3)
