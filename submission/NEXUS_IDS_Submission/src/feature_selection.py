"""Feature engineering and feature selection module for NEXUS IDS (RT-IoT2022)."""

from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_selection import VarianceThreshold, mutual_info_classif
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier

from src.preprocessing import build_preprocessor, clean_dataset, split_data


class NetworkFeatureEngineer(BaseEstimator, TransformerMixin):
    """Add domain-grounded network traffic interaction features safely."""

    def fit(self, X: pd.DataFrame, y=None):
        return self

    def transform(self, X: pd.DataFrame) -> pd.DataFrame:
        df = X.copy()
        eps = 1e-6
        df["total_pkts"] = df["fwd_pkts_tot"] + df["bwd_pkts_tot"]
        df["fwd_bwd_pkt_ratio"] = df["fwd_pkts_tot"] / (df["bwd_pkts_tot"] + 1.0)
        df["total_payload_bytes"] = df["fwd_pkts_payload.tot"] + df["bwd_pkts_payload.tot"]
        df["fwd_bwd_payload_ratio"] = df["fwd_pkts_payload.tot"] / (df["bwd_pkts_payload.tot"] + 1.0)
        df["log1p_flow_duration"] = np.log1p(df["flow_duration"].clip(lower=0))
        return df


def rank_features_on_train(X_train: pd.DataFrame, y_train: pd.Series) -> pd.DataFrame:
    """Rank input features using Mutual Information and Random Forest importance on training data only."""
    # Stratified subsample of 20,000 rows for fast MI calculation
    sample_size = min(20000, len(X_train))
    rng = np.random.RandomState(42)
    idx = rng.choice(len(X_train), size=sample_size, replace=False)
    X_sub = X_train.iloc[idx].copy()
    y_sub = y_train.iloc[idx].copy()

    # Encode categoricals numerically just for MI/RF ranking on raw input columns
    X_enc = X_sub.copy()
    for col in X_enc.select_dtypes(include=["object", "category", "str"]).columns:
        X_enc[col] = X_enc[col].astype("category").cat.codes

    vt = VarianceThreshold(threshold=0.0)
    vt.fit(X_enc)

    mi = mutual_info_classif(X_enc, y_sub, random_state=42)

    rf = RandomForestClassifier(
        n_estimators=50,
        max_depth=15,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1,
    )
    rf.fit(X_enc, y_sub)

    ranking = pd.DataFrame({
        "feature": X_train.columns,
        "variance_pass": vt.get_support(),
        "mutual_info": mi,
        "rf_importance": rf.feature_importances_,
    })
    ranking["combined_rank"] = (
        ranking["mutual_info"].rank(ascending=False)
        + ranking["rf_importance"].rank(ascending=False)
    ) / 2.0
    return ranking.sort_values("combined_rank").reset_index(drop=True)


def evaluate_subset_cv(X_train: pd.DataFrame, y_train: pd.Series, name: str) -> dict:
    """Evaluate a feature subset using 3-fold stratified CV on X_train only."""
    pre = build_preprocessor(X_train)
    clf = DecisionTreeClassifier(max_depth=15, class_weight="balanced", random_state=42)
    pipe = Pipeline([("preprocessor", pre), ("classifier", clf)])
    cv = StratifiedKFold(n_splits=3, shuffle=True, random_state=42)
    scores = cross_validate(
        pipe,
        X_train,
        y_train,
        cv=cv,
        scoring=["accuracy", "f1_macro", "f1_weighted"],
        n_jobs=-1,
    )
    n_transformed = pre.fit(X_train).transform(X_train[:1]).shape[1]
    return {
        "subset": name,
        "n_input_features": int(X_train.shape[1]),
        "n_transformed_features": int(n_transformed),
        "cv_accuracy_mean": round(float(scores["test_accuracy"].mean()), 4),
        "cv_f1_macro_mean": round(float(scores["test_f1_macro"].mean()), 4),
        "cv_f1_weighted_mean": round(float(scores["test_f1_weighted"].mean()), 4),
    }


def run_feature_selection() -> dict:
    """Run Phase 5 feature engineering & selection experiment on training data only."""
    df_raw = pd.read_csv("data/raw/RT_IoT2022_raw.csv")
    df_clean, _ = clean_dataset(df_raw)
    X_train, X_test, y_train, y_test = split_data(df_clean)

    # Subset A: Original cleaned features (82)
    res_a = evaluate_subset_cv(X_train, y_train, "A_Original_Cleaned")

    # Rank original features on train only
    ranking_orig = rank_features_on_train(X_train, y_train)
    top30_cols = ranking_orig.head(30)["feature"].tolist()
    for cat in ["proto", "service"]:
        if cat not in top30_cols:
            top30_cols.append(cat)
    res_b = evaluate_subset_cv(X_train[top30_cols], y_train, "B_Reduced_Top30")

    # Subset C: Engineered + Selected (top 35)
    eng = NetworkFeatureEngineer()
    X_train_eng = eng.transform(X_train)
    ranking_eng = rank_features_on_train(X_train_eng, y_train)
    top35_eng = ranking_eng.head(35)["feature"].tolist()
    for cat in ["proto", "service"]:
        if cat not in top35_eng:
            top35_eng.append(cat)
    res_c = evaluate_subset_cv(X_train_eng[top35_eng], y_train, "C_Engineered_Top35")

    # Plot top 15 features by RF importance
    Path("reports/figures").mkdir(parents=True, exist_ok=True)
    top15 = ranking_eng.sort_values("rf_importance", ascending=False).head(15)
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(data=top15, x="rf_importance", y="feature", hue="feature", palette="viridis", legend=False, ax=ax)
    ax.set_title("Top 15 Features by Random Forest Importance (Training Data Only)", fontsize=13, fontweight="bold")
    ax.set_xlabel("Importance Score")
    ax.set_ylabel("Feature")
    plt.tight_layout()
    fig.savefig("reports/figures/10_feature_importance_mi_rf.png", dpi=150)
    plt.close(fig)

    results = [res_a, res_b, res_c]
    print("=== SUBSET COMPARISON (3-FOLD CV ON X_TRAIN) ===")
    print(json.dumps(results, indent=2))
    print("\n=== TOP 15 RANKED FEATURES (ENGINEERED SET) ===")
    print(ranking_eng.head(15).to_string(index=False))
    return {"results": results, "top15": top15["feature"].tolist()}


if __name__ == "__main__":
    run_feature_selection()
