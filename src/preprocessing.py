"""Data cleaning and preprocessing module for NEXUS IDS (RT-IoT2022)."""

from typing import Tuple
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


LEAKAGE_COLS = ["id"]
CONSTANT_COLS = ["bwd_URG_flag_count"]
TARGET_COL = "Attack_type"


def clean_dataset(df: pd.DataFrame) -> Tuple[pd.DataFrame, dict]:
    """Clean raw RT-IoT2022 DataFrame without modifying the original.

    Steps:
    1. Drop leakage/identifier columns (`id`) and constant columns (`bwd_URG_flag_count`).
    2. Identify feature-only duplicate groups with conflicting target labels and exclude them.
    3. Remove exact duplicate (features + target) rows, keeping the first occurrence.
    """
    initial_rows = len(df)
    drop_cols = [c for c in LEAKAGE_COLS + CONSTANT_COLS if c in df.columns]
    cleaned = df.drop(columns=drop_cols).copy()

    feat_cols = [c for c in cleaned.columns if c != TARGET_COL]
    dup_feat_mask = cleaned.duplicated(subset=feat_cols, keep=False)
    label_nunique = cleaned[dup_feat_mask].groupby(feat_cols, dropna=False)[TARGET_COL].nunique()
    conflict_keys = label_nunique[label_nunique > 1].index

    is_conflict = cleaned.set_index(feat_cols).index.isin(conflict_keys)
    conflict_rows_removed = int(is_conflict.sum())
    cleaned = cleaned[~is_conflict].copy()

    before_dedup = len(cleaned)
    cleaned = cleaned.drop_duplicates(keep="first").reset_index(drop=True)
    exact_dups_removed = before_dedup - len(cleaned)

    audit = {
        "initial_rows": initial_rows,
        "dropped_columns": drop_cols,
        "conflict_groups_excluded": len(conflict_keys),
        "conflict_rows_removed": conflict_rows_removed,
        "exact_duplicates_removed": exact_dups_removed,
        "final_rows": len(cleaned),
        "final_features": len(feat_cols),
    }
    return cleaned, audit


def split_data(
    df: pd.DataFrame,
    target_col: str = TARGET_COL,
    test_size: float = 0.2,
    random_state: int = 42,
) -> Tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    """Perform stratified 80/20 train-test split."""
    X = df.drop(columns=[target_col])
    y = df[target_col]
    return train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )


def build_preprocessor(X_train: pd.DataFrame) -> ColumnTransformer:
    """Build a ColumnTransformer for numeric and categorical features.

    Note: Must be fitted on training data only.
    """
    cat_cols = X_train.select_dtypes(include=["object", "category", "str"]).columns.tolist()
    num_cols = X_train.select_dtypes(include=["number"]).columns.tolist()

    num_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )
    cat_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
        ]
    )

    return ColumnTransformer(
        transformers=[
            ("num", num_pipeline, num_cols),
            ("cat", cat_pipeline, cat_cols),
        ],
        remainder="drop",
    )


def verify_no_leakage(
    X_train: pd.DataFrame,
    X_test: pd.DataFrame,
    y_train: pd.Series,
    y_test: pd.Series,
) -> dict:
    """Verify that no target or leakage columns exist in X and shapes align."""
    forbidden = set(LEAKAGE_COLS + CONSTANT_COLS + [TARGET_COL])
    train_overlap = forbidden.intersection(X_train.columns)
    test_overlap = forbidden.intersection(X_test.columns)
    return {
        "train_shape": X_train.shape,
        "test_shape": X_test.shape,
        "forbidden_in_X_train": list(train_overlap),
        "forbidden_in_X_test": list(test_overlap),
        "y_train_classes": int(y_train.nunique()),
        "y_test_classes": int(y_test.nunique()),
        "leakage_free": len(train_overlap) == 0 and len(test_overlap) == 0,
    }
