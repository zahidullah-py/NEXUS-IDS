"""Hyperparameter optimization and final test evaluation for NEXUS IDS (Phase 7)."""

import json
import time
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import RandomizedSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline

from src.preprocessing import build_preprocessor, clean_dataset, split_data


def run_tuning() -> dict:
    """Run 5-fold RandomizedSearchCV on X_train, then evaluate once on X_test."""
    df_raw = pd.read_csv("data/raw/RT_IoT2022_raw.csv")
    df_clean, _ = clean_dataset(df_raw)
    X_train, X_test, y_train, y_test = split_data(df_clean)

    pre = build_preprocessor(X_train)
    pipe = Pipeline([
        ("preprocessor", pre),
        ("classifier", RandomForestClassifier(random_state=42, n_jobs=-1)),
    ])

    param_dist = {
        "classifier__n_estimators": [100, 200, 300],
        "classifier__max_depth": [None, 20, 40],
        "classifier__min_samples_split": [2, 5, 10],
        "classifier__min_samples_leaf": [1, 2, 4],
        "classifier__max_features": ["sqrt", 0.3, 0.5],
        "classifier__class_weight": [None, "balanced", "balanced_subsample"],
    }

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    search = RandomizedSearchCV(
        estimator=pipe,
        param_distributions=param_dist,
        n_iter=8,
        scoring="f1_macro",
        cv=cv,
        random_state=42,
        n_jobs=-1,
        verbose=1,
        return_train_score=True,
    )

    t0 = time.time()
    search.fit(X_train, y_train)
    elapsed = round(time.time() - t0, 2)

    Path("reports/figures").mkdir(parents=True, exist_ok=True)
    cv_results = pd.DataFrame(search.cv_results_)
    cv_results.to_csv("reports/tuning_results.csv", index=False)

    # Plot 13: Hyperparameter Comparison
    fig, ax = plt.subplots(figsize=(10, 5))
    idx = np.arange(len(cv_results))
    ax.bar(
        idx,
        cv_results["mean_test_score"],
        yerr=cv_results["std_test_score"],
        capsize=4,
        color="#2b6cb0",
        alpha=0.85,
    )
    ax.set_xticks(idx)
    ax.set_xticklabels([f"Config {i+1}" for i in idx])
    ax.set_title("RandomizedSearchCV: 5-Fold Macro-F1 Across Configurations", fontsize=13, fontweight="bold")
    ax.set_ylabel("Mean CV Macro-F1")
    ax.set_ylim(0.85, 1.01)
    for i, m in enumerate(cv_results["mean_test_score"]):
        ax.text(i, m + 0.005, f"{m:.4f}", ha="center", fontsize=8)
    plt.tight_layout()
    fig.savefig("reports/figures/13_hyperparameter_comparison.png", dpi=150)
    plt.close(fig)

    best_pipe = search.best_estimator_
    y_train_pred = best_pipe.predict(X_train)
    train_acc = round(float(accuracy_score(y_train, y_train_pred)), 4)
    train_f1_macro = round(float(f1_score(y_train, y_train_pred, average="macro")), 4)

    # Final untouched test evaluation
    y_test_pred = best_pipe.predict(X_test)
    test_metrics = {
        "test_accuracy": round(float(accuracy_score(y_test, y_test_pred)), 4),
        "test_precision_macro": round(float(precision_score(y_test, y_test_pred, average="macro")), 4),
        "test_recall_macro": round(float(recall_score(y_test, y_test_pred, average="macro")), 4),
        "test_f1_macro": round(float(f1_score(y_test, y_test_pred, average="macro")), 4),
        "test_f1_weighted": round(float(f1_score(y_test, y_test_pred, average="weighted")), 4),
    }

    # Plot 14: Confusion Matrix
    labels = sorted(y_test.unique())
    cm = confusion_matrix(y_test, y_test_pred, labels=labels)
    fig, ax = plt.subplots(figsize=(12, 10))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=labels, yticklabels=labels, ax=ax)
    ax.set_title("Final Tuned Random Forest — Test Set Confusion Matrix", fontsize=13, fontweight="bold")
    ax.set_xlabel("Predicted Label")
    ax.set_ylabel("True Label")
    plt.xticks(rotation=45, ha="right")
    plt.yticks(rotation=0)
    plt.tight_layout()
    fig.savefig("reports/figures/14_final_confusion_matrix.png", dpi=150)
    plt.close(fig)

    print("=== BEST PARAMS ===")
    print(json.dumps(search.best_params_, indent=2))
    print(f"Best CV Macro-F1: {search.best_score_:.4f} | Search Time: {elapsed}s")
    print(f"Train Accuracy: {train_acc} | Train Macro-F1: {train_f1_macro}")
    print("=== TEST METRICS (UNTOUCHED 20% SPLIT) ===")
    print(json.dumps(test_metrics, indent=2))
    print("\n=== CLASSIFICATION REPORT (TEST SET) ===")
    print(classification_report(y_test, y_test_pred, digits=4))

    return {
        "best_params": search.best_params_,
        "best_cv_f1_macro": round(float(search.best_score_), 4),
        "elapsed_sec": elapsed,
        "train_acc": train_acc,
        "train_f1_macro": train_f1_macro,
        "test_metrics": test_metrics,
    }


if __name__ == "__main__":
    run_tuning()
