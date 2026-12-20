"""Model evaluation and visualization utilities for NEXUS IDS."""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import StratifiedKFold, cross_validate


def evaluate_cv(
    pipeline,
    X_train: pd.DataFrame,
    y_train: pd.Series,
    model_name: str,
    subset_name: str = "A_Original",
    n_splits: int = 5,
    random_state: int = 42,
) -> dict:
    """Run stratified k-fold CV and return mean/std metrics."""
    cv = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=random_state)
    scores = cross_validate(
        pipeline,
        X_train,
        y_train,
        cv=cv,
        scoring=["accuracy", "f1_macro", "f1_weighted"],
        n_jobs=-1,
    )
    return {
        "model": model_name,
        "subset": subset_name,
        "accuracy_mean": round(float(scores["test_accuracy"].mean()), 4),
        "accuracy_std": round(float(scores["test_accuracy"].std()), 4),
        "f1_macro_mean": round(float(scores["test_f1_macro"].mean()), 4),
        "f1_macro_std": round(float(scores["test_f1_macro"].std()), 4),
        "f1_weighted_mean": round(float(scores["test_f1_weighted"].mean()), 4),
        "f1_weighted_std": round(float(scores["test_f1_weighted"].std()), 4),
        "fit_time_sec": round(float(scores["fit_time"].mean()), 2),
    }


def plot_model_comparison(results_df: pd.DataFrame, out_dir: str = "reports/figures") -> list[str]:
    """Generate model comparison and CV stability charts."""
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")

    # 1. Grouped bar chart of Accuracy, Macro-F1, Weighted-F1
    melted = results_df.melt(
        id_vars=["model"],
        value_vars=["accuracy_mean", "f1_macro_mean", "f1_weighted_mean"],
        var_name="Metric",
        value_name="Score",
    )
    melted["Metric"] = melted["Metric"].replace({
        "accuracy_mean": "Accuracy",
        "f1_macro_mean": "Macro-F1",
        "f1_weighted_mean": "Weighted-F1",
    })
    fig, ax = plt.subplots(figsize=(11, 6))
    sns.barplot(data=melted, x="model", y="Score", hue="Metric", palette="viridis", ax=ax)
    ax.set_title("5-Fold Stratified CV: Model Performance Comparison", fontsize=13, fontweight="bold")
    ax.set_xlabel("Model")
    ax.set_ylabel("Mean CV Score")
    ax.set_ylim(0, 1.08)
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    p1 = out / "11_model_comparison_metrics.png"
    fig.savefig(p1, dpi=150)
    plt.close(fig)

    # 2. Macro-F1 with +/- std error bars
    fig, ax = plt.subplots(figsize=(10, 5))
    x = np.arange(len(results_df))
    ax.bar(
        x,
        results_df["f1_macro_mean"],
        yerr=results_df["f1_macro_std"],
        capsize=5,
        color="#2b6cb0",
        alpha=0.85,
    )
    ax.set_xticks(x)
    ax.set_xticklabels(results_df["model"], rotation=20, ha="right")
    ax.set_title("5-Fold CV Macro-F1 Stability (Mean ± Std Dev)", fontsize=13, fontweight="bold")
    ax.set_ylabel("Macro-F1 Score")
    ax.set_ylim(0, 1.08)
    for i, (m, s) in enumerate(zip(results_df["f1_macro_mean"], results_df["f1_macro_std"])):
        ax.text(i, m + s + 0.02, f"{m:.3f}", ha="center", fontsize=9)
    plt.tight_layout()
    p2 = out / "12_macro_f1_cv_stability.png"
    fig.savefig(p2, dpi=150)
    plt.close(fig)

    return [str(p1), str(p2)]
