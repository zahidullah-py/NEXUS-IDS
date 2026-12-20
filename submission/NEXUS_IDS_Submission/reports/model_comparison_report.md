# NEXUS IDS — Baseline & Model Comparison Report (Phase 6)

**Evaluation Method:** 5-Fold Stratified Cross-Validation (`StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`) on `X_train` (`n = 94,327`). `X_test` (`n = 23,582`) was **never** used.  
**Modules:** `src/train.py`, `src/evaluation.py`  
**Figures:** `reports/figures/11_model_comparison_metrics.png`, `reports/figures/12_macro_f1_cv_stability.png`

---

## 1. Audit of Phase 5 Feature Selection
In Phase 5, feature ranking was computed on the full `X_train` before 3-fold CV. In Phase 6, we corrected this by placing `NetworkFeatureEngineer`, `ColumnTransformer`, and `SelectFromModel` **inside** the scikit-learn `Pipeline` so each CV fold fits feature selection strictly on its own 4 training folds.

## 2. 5-Fold Stratified CV Results

| Model | Subset | Accuracy (Mean ± Std) | Macro-F1 (Mean ± Std) | Weighted-F1 (Mean ± Std) | Fit Time (s) |
|---|---|---:|---:|---:|---:|
| **Dummy (Most Frequent)** | A_Original | 0.7641 ± 0.0000 | 0.0722 ± 0.0000 | 0.6619 ± 0.0000 | 3.07 |
| **Decision Tree (Balanced)** | A_Original | 0.9967 ± 0.0006 | 0.9434 ± 0.0231 | 0.9967 ± 0.0005 | 4.17 |
| **Random Forest (Default)** | A_Original | **0.9984 ± 0.0004** | **0.9691 ± 0.0183** | **0.9984 ± 0.0004** | 15.08 |
| **Random Forest (Balanced)** | A_Original | 0.9982 ± 0.0002 | 0.9657 ± 0.0191 | 0.9982 ± 0.0002 | 21.99 |
| **Extra Trees (Balanced)** | A_Original | 0.9983 ± 0.0004 | 0.9634 ± 0.0219 | 0.9983 ± 0.0003 | 31.00 |
| **RF Balanced (Eng + In-CV Select)** | C_Eng_InCV | 0.9983 ± 0.0002 | 0.9648 ± **0.0166** | 0.9983 ± 0.0002 | 32.93 |

## 3. Key Observations & Model Selection
1. **Baseline Proof:** `DummyClassifier` achieves **76.41% accuracy** simply by predicting `DOS_SYN_Hping` every time, but its **Macro-F1 is 0.0722**. Every real model beats it by >0.87 Macro-F1.
2. **Class Weighting Comparison:** `Random Forest (Default)` (`0.9691` Macro-F1) slightly outperformed `Random Forest (Balanced)` (`0.9657` Macro-F1), showing that default Random Forest already separates the 12 classes well without over-penalizing majority classes.
3. **Minority-Class CV Variability:** The Macro-F1 standard deviation (~0.0166–0.0231) is driven by the rarest classes (`NMAP_FIN_SCAN` with 22 training rows, `Metasploit_Brute_Force_SSH` with 28 training rows), where 1 misclassified sample shifts fold recall noticeably.
4. **Best Candidates for Phase 7 Tuning:** **Random Forest Classifier** (highest Macro-F1 `0.9691`, fast 15s fit) and **Extra Trees Classifier** (`0.9634` Macro-F1).
