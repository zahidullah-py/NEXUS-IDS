"""Final evaluation and Explainable AI (XAI) module for NEXUS IDS (Phase 8)."""

from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.pipeline import Pipeline

from src.preprocessing import build_preprocessor, clean_dataset, split_data


def get_transformed_feature_names(preprocessor) -> list[str]:
    """Extract clean feature names from fitted ColumnTransformer."""
    names = []
    for name, trans, cols in preprocessor.transformers_:
        if name == "num":
            names.extend(cols)
        elif name == "cat":
            enc = trans.named_steps["encoder"]
            names.extend(enc.get_feature_names_out(cols).tolist())
    return names


def explain_single_prediction(pipe: Pipeline, X_row: pd.DataFrame, feature_names: list[str], top_k: int = 5) -> dict:
    """Return predicted class, probability, and top globally influential features for a single record."""
    pred_class = pipe.predict(X_row)[0]
    probs = pipe.predict_proba(X_row)[0]
    classes = pipe.classes_
    top_prob = float(np.max(probs))

    rf = pipe.named_steps["classifier"]
    importances = rf.feature_importances_
    x_trans = pipe.named_steps["preprocessor"].transform(X_row)[0]

    top_idx = np.argsort(importances)[::-1][:top_k]
    top_features = [
        {
            "feature": feature_names[i],
            "global_importance": round(float(importances[i]), 4),
            "scaled_value": round(float(x_trans[i]), 4),
        }
        for i in top_idx
    ]
    return {
        "predicted_class": str(pred_class),
        "confidence": round(top_prob, 4),
        "top_influential_features": top_features,
    }


def run_phase8_xai() -> dict:
    """Train final selected RF configuration on X_train, evaluate on X_test, and generate XAI artifacts."""
    df_raw = pd.read_csv("data/raw/RT_IoT2022_raw.csv")
    df_clean, _ = clean_dataset(df_raw)
    X_train, X_test, y_train, y_test = split_data(df_clean)

    pre = build_preprocessor(X_train)
    pipe = Pipeline([
        ("preprocessor", pre),
        ("classifier", RandomForestClassifier(
            n_estimators=300,
            max_depth=None,
            min_samples_split=2,
            min_samples_leaf=1,
            max_features=0.3,
            class_weight="balanced_subsample",
            random_state=42,
            n_jobs=-1,
        )),
    ])
    pipe.fit(X_train, y_train)
    y_pred = pipe.predict(X_test)

    out = Path("reports/figures")
    out.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")

    # 15: Classification Report Heatmap
    rep_dict = classification_report(y_test, y_pred, output_dict=True)
    classes = sorted(y_test.unique())
    rep_df = pd.DataFrame(rep_dict).T.loc[classes, ["precision", "recall", "f1-score"]]
    fig, ax = plt.subplots(figsize=(9, 7))
    sns.heatmap(rep_df, annot=True, fmt=".4f", cmap="YlGnBu", vmin=0.8, vmax=1.0, ax=ax)
    ax.set_title("Final Tuned Random Forest — Per-Class Classification Report", fontsize=12, fontweight="bold")
    plt.tight_layout()
    fig.savefig(out / "15_final_classification_report.png", dpi=150)
    plt.close(fig)

    # 16: Confusion Matrix
    cm = confusion_matrix(y_test, y_pred, labels=classes)
    fig, ax = plt.subplots(figsize=(12, 10))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=classes, yticklabels=classes, ax=ax)
    ax.set_title("Final Tuned Random Forest — Test Set Confusion Matrix", fontsize=13, fontweight="bold")
    ax.set_xlabel("Predicted Label")
    ax.set_ylabel("True Label")
    plt.xticks(rotation=45, ha="right")
    plt.yticks(rotation=0)
    plt.tight_layout()
    fig.savefig(out / "16_final_confusion_matrix.png", dpi=150)
    plt.close(fig)

    # 17: Top 10 Global RF Feature Importance
    feat_names = get_transformed_feature_names(pipe.named_steps["preprocessor"])
    rf_imp = pd.DataFrame({
        "feature": feat_names,
        "importance": pipe.named_steps["classifier"].feature_importances_,
    }).sort_values("importance", ascending=False)
    top10_rf = rf_imp.head(10)

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(data=top10_rf, x="importance", y="feature", hue="feature", palette="viridis", legend=False, ax=ax)
    ax.set_title("Top 10 Global Feature Importances (Tuned Random Forest)", fontsize=13, fontweight="bold")
    ax.set_xlabel("Mean Decrease in Impurity (Gini Importance)")
    ax.set_ylabel("Feature")
    plt.tight_layout()
    fig.savefig(out / "17_top10_feature_importance.png", dpi=150)
    plt.close(fig)

    # 18: Permutation Importance on stratified 5,000-row subsample of X_test
    rng = np.random.RandomState(42)
    sub_idx = rng.choice(len(X_test), size=min(5000, len(X_test)), replace=False)
    X_test_sub = X_test.iloc[sub_idx]
    y_test_sub = y_test.iloc[sub_idx]
    perm = permutation_importance(
        pipe, X_test_sub, y_test_sub, n_repeats=5, scoring="f1_macro", random_state=42, n_jobs=-1
    )
    perm_df = pd.DataFrame({
        "feature": X_test.columns,
        "importance_mean": perm.importances_mean,
        "importance_std": perm.importances_std,
    }).sort_values("importance_mean", ascending=False)
    top10_perm = perm_df.head(10)

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(data=top10_perm, x="importance_mean", y="feature", hue="feature", palette="magma", legend=False, ax=ax)
    ax.set_title("Top 10 Permutation Importances (Test Subsample n=5,000, Macro-F1)", fontsize=12, fontweight="bold")
    ax.set_xlabel("Mean Decrease in Macro-F1")
    ax.set_ylabel("Input Feature")
    plt.tight_layout()
    fig.savefig(out / "18_permutation_importance.png", dpi=150)
    plt.close(fig)

    # Individual prediction explanation on first test row
    single_exp = explain_single_prediction(pipe, X_test.iloc[[0]], feat_names, top_k=5)

    print("=== TOP 10 GLOBAL RF FEATURES ===")
    print(top10_rf.to_string(index=False))
    print("\n=== TOP 10 PERMUTATION IMPORTANCE FEATURES ===")
    print(top10_perm.to_string(index=False))
    print("\n=== SAMPLE INDIVIDUAL PREDICTION EXPLANATION ===")
    print(json.dumps(single_exp, indent=2))

    return {
        "top10_rf": top10_rf.to_dict(orient="records"),
        "top10_perm": top10_perm.to_dict(orient="records"),
        "single_exp": single_exp,
    }


if __name__ == "__main__":
    run_phase8_xai()
