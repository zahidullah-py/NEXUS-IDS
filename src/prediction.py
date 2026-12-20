"""Model persistence, input validation, and prediction module for NEXUS IDS (Phase 9)."""

import json
import sys
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline

from src.preprocessing import build_preprocessor, clean_dataset, split_data


MODEL_PATH = Path("models/model.pkl")
METADATA_PATH = Path("models/model_metadata.json")


def train_and_save_final_model(
    model_path: Path = MODEL_PATH,
    metadata_path: Path = METADATA_PATH,
) -> tuple[Pipeline, dict]:
    """Train the selected tuned Random Forest pipeline on X_train and save to disk."""
    df_raw = pd.read_csv("data/raw/RT_IoT2022_raw.csv")
    df_clean, audit = clean_dataset(df_raw)
    X_train, X_test, y_train, y_test = split_data(df_clean)

    pre = build_preprocessor(X_train)
    hyperparams = {
        "n_estimators": 300,
        "max_depth": None,
        "min_samples_split": 2,
        "min_samples_leaf": 1,
        "max_features": 0.3,
        "class_weight": "balanced_subsample",
        "random_state": 42,
        "n_jobs": -1,
    }
    pipe = Pipeline([
        ("preprocessor", pre),
        ("classifier", RandomForestClassifier(**hyperparams)),
    ])
    pipe.fit(X_train, y_train)

    model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipe, model_path, compress=3)

    cat_cols = X_train.select_dtypes(include=["object", "category", "str"]).columns.tolist()
    num_cols = X_train.select_dtypes(include=["number"]).columns.tolist()

    metadata = {
        "project_name": "NEXUS IDS — Intelligent Network Intrusion Detection & Threat Intelligence System",
        "model_name": "Tuned Random Forest Classifier",
        "dataset_name": "RT-IoT2022",
        "dataset_source": "https://archive.ics.uci.edu/dataset/942/rt-iot2022",
        "target_column": "Attack_type",
        "target_classes": [str(c) for c in pipe.classes_],
        "selected_hyperparameters": hyperparams,
        "input_features": X_train.columns.tolist(),
        "numeric_features": num_cols,
        "categorical_features": cat_cols,
        "preprocessing_steps": [
            "Drop leakage column `id` and constant column `bwd_URG_flag_count`",
            "Numeric: SimpleImputer(strategy='median') + StandardScaler()",
            "Categorical: SimpleImputer(strategy='most_frequent') + OneHotEncoder(handle_unknown='ignore')",
        ],
        "cv_results": {"cv_folds": 5, "cv_macro_f1": 0.9718},
        "test_metrics": {
            "test_accuracy": 0.9989,
            "test_macro_precision": 0.9984,
            "test_macro_recall": 0.9707,
            "test_macro_f1": 0.9834,
            "test_weighted_f1": 0.9989,
        },
        "cleaning_audit": audit,
        "python_version": sys.version.split()[0],
        "sklearn_version": sklearn.__version__,
    }
    metadata_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    return pipe, metadata


def load_model(
    model_path: Path = MODEL_PATH,
    metadata_path: Path = METADATA_PATH,
) -> tuple[Pipeline, dict]:
    """Load saved pipeline and metadata from disk."""
    pipe = joblib.load(model_path)
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    return pipe, metadata


def validate_input(df_in: pd.DataFrame, metadata: dict) -> pd.DataFrame:
    """Validate input DataFrame against expected schema and types."""
    if df_in is None or len(df_in) == 0:
        raise ValueError("Input DataFrame is empty. At least 1 record is required.")

    expected = metadata["input_features"]
    missing = [c for c in expected if c not in df_in.columns]
    if missing:
        raise ValueError(f"Missing required columns ({len(missing)}): {missing[:10]}")

    df_aligned = df_in[expected].copy()

    # Validate numeric columns can be parsed as numbers
    for col in metadata["numeric_features"]:
        if not pd.api.types.is_numeric_dtype(df_aligned[col]):
            try:
                df_aligned[col] = pd.to_numeric(df_aligned[col], errors="raise")
            except Exception as exc:
                raise ValueError(f"Column '{col}' contains non-numeric values.") from exc

    return df_aligned


def predict_records(pipe: Pipeline, df_in: pd.DataFrame, metadata: dict) -> pd.DataFrame:
    """Validate input and return predictions with confidence scores."""
    df_valid = validate_input(df_in, metadata)
    preds = pipe.predict(df_valid)
    probs = pipe.predict_proba(df_valid)
    confidences = np.max(probs, axis=1)

    out = pd.DataFrame({
        "predicted_attack_type": preds,
        "confidence": np.round(confidences, 4),
    })
    return out


if __name__ == "__main__":
    pipe, meta = train_and_save_final_model()
    size_mb = round(MODEL_PATH.stat().st_size / (1024 * 1024), 2)
    print(f"Saved {MODEL_PATH} ({size_mb} MB) and {METADATA_PATH}")
