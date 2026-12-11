"""Train/test split and the encoding pipeline (Module 2, Lessons 2.2 and 2.5)."""
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from .prepare import BINARY, NOMINAL, NUMERIC, TARGET

RANDOM_STATE = 42


def split(df: pd.DataFrame, test_size: float = 0.2):
    """Stratified 80/20 split. y is 1 for injury, 0 for property-only."""
    X = df[NUMERIC + BINARY + NOMINAL]
    y = (df[TARGET] == "injury").astype(int)
    return train_test_split(X, y, test_size=test_size, stratify=y, random_state=RANDOM_STATE)


def build_preprocessor(scale: bool = True) -> ColumnTransformer:
    """Impute + scale numerics, one-hot nominals, pass binaries through."""
    numeric_steps = [("impute", SimpleImputer(strategy="median"))]
    if scale:
        numeric_steps.append(("scale", StandardScaler()))
    return ColumnTransformer([
        ("num", Pipeline(numeric_steps), NUMERIC),
        ("bin", "passthrough", BINARY),
        ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False, min_frequency=20), NOMINAL),
    ], verbose_feature_names_out=False)
