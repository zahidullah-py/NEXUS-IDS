"""Model training and 5-fold CV comparison for NEXUS IDS (Phase 6)."""

import json
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import ExtraTreesClassifier, RandomForestClassifier
from sklearn.feature_selection import SelectFromModel
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier

from src.evaluation import evaluate_cv, plot_model_comparison
from src.feature_selection import NetworkFeatureEngineer
from src.preprocessing import build_preprocessor, clean_dataset, split_data


def run_phase6_comparison() -> pd.DataFrame:
    """Run unbiased 5-fold stratified CV across baseline and candidate models."""
    df_raw = pd.read_csv("data/raw/RT_IoT2022_raw.csv")
    df_clean, _ = clean_dataset(df_raw)
    X_train, _, y_train, _ = split_data(df_clean)

    pre_orig = build_preprocessor(X_train)

    # Engineered preprocessor for Subset C (with in-CV SelectFromModel)
    eng = NetworkFeatureEngineer()
    X_train_eng_sample = eng.transform(X_train.head(5))
    pre_eng = build_preprocessor(X_train_eng_sample)

    models = [
        ("Dummy (Most Frequent)", "A_Original", Pipeline([
            ("preprocessor", pre_orig),
            ("classifier", DummyClassifier(strategy="most_frequent")),
        ])),
        ("Decision Tree (Balanced)", "A_Original", Pipeline([
            ("preprocessor", pre_orig),
            ("classifier", DecisionTreeClassifier(max_depth=15, class_weight="balanced", random_state=42)),
        ])),
        ("Random Forest (Default)", "A_Original", Pipeline([
            ("preprocessor", pre_orig),
            ("classifier", RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)),
        ])),
        ("Random Forest (Balanced)", "A_Original", Pipeline([
            ("preprocessor", pre_orig),
            ("classifier", RandomForestClassifier(n_estimators=100, class_weight="balanced", random_state=42, n_jobs=-1)),
        ])),
        ("Extra Trees (Balanced)", "A_Original", Pipeline([
            ("preprocessor", pre_orig),
            ("classifier", ExtraTreesClassifier(n_estimators=100, class_weight="balanced", random_state=42, n_jobs=-1)),
        ])),
        ("RF Balanced (Eng + In-CV Select)", "C_Eng_InCV", Pipeline([
            ("engineer", NetworkFeatureEngineer()),
            ("preprocessor", pre_eng),
            ("selector", SelectFromModel(
                RandomForestClassifier(n_estimators=50, max_depth=12, class_weight="balanced", random_state=42, n_jobs=-1),
                max_features=40,
            )),
            ("classifier", RandomForestClassifier(n_estimators=100, class_weight="balanced", random_state=42, n_jobs=-1)),
        ])),
    ]

    results = []
    for name, subset, pipe in models:
        print(f"Evaluating: {name} [{subset}]...")
        res = evaluate_cv(pipe, X_train, y_train, model_name=name, subset_name=subset)
        results.append(res)
        print(" ", json.dumps(res))

    results_df = pd.DataFrame(results)
    figs = plot_model_comparison(results_df)
    print("\n=== SUMMARY TABLE ===")
    print(results_df.to_string(index=False))
    print("\n=== FIGURES SAVED ===", figs)
    return results_df


if __name__ == "__main__":
    run_phase6_comparison()
