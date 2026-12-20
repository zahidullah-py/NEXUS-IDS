# NEXUS IDS — Hyperparameter Optimization & Test Evaluation Report (Phase 7)

**Module:** `src/tune.py`  
**Tuning Results CSV:** `reports/tuning_results.csv`  
**Figures:** `reports/figures/13_hyperparameter_comparison.png`, `reports/figures/14_final_confusion_matrix.png`

---

## 1. Optimization Setup
- **Method:** `RandomizedSearchCV` (`n_iter=8`, `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`, `scoring="f1_macro"`, `random_state=42`)
- **Search Space (6 hyperparameters, 3 values each):**
  - `n_estimators`: `[100, 200, 300]`
  - `max_depth`: `[None, 20, 40]`
  - `min_samples_split`: `[2, 5, 10]`
  - `min_samples_leaf`: `[1, 2, 4]`
  - `max_features`: `["sqrt", 0.3, 0.5]`
  - `class_weight`: `[None, "balanced", "balanced_subsample"]`
- **Total Fits:** 40 (8 configurations × 5 folds) in `957.75s`.

## 2. Best Configuration & CV Performance
- **Best Hyperparameters:** `n_estimators=300`, `max_depth=None`, `min_samples_split=2`, `min_samples_leaf=1`, `max_features=0.3`, `class_weight="balanced_subsample"`
- **Best 5-Fold CV Macro-F1:** **0.9718** (vs. Default RF `0.9691`, DummyClassifier `0.0722`)

## 3. Overfitting Analysis
- **Training Accuracy / Macro-F1:** `1.0000` / `1.0000`
- **5-Fold CV Macro-F1:** `0.9718`
- **Test Macro-F1:** `0.9834`
- **Interpretation:** Although `max_depth=None` and `min_samples_leaf=1` allow the trees to fit the training set perfectly (`1.0000`), the ensemble generalizes strongly to both 5-fold CV (`0.9718`) and the untouched test set (`0.9834`). The small gap (`~0.017–0.028`) is primarily driven by the 2 rarest classes (`NMAP_FIN_SCAN` with 6 test samples, `Metasploit_Brute_Force_SSH` with 7 test samples).

## 4. Final Untouched 20% Test Set Evaluation (`n = 23,582`)
- **Accuracy:** `0.9989`
- **Macro Precision:** `0.9984`
- **Macro Recall:** `0.9707`
- **Macro-F1:** **`0.9834`**
- **Weighted-F1:** `0.9989`
- **Rarest Classes:**
  - `NMAP_FIN_SCAN` (6): Precision `1.0000`, Recall `0.8333`, F1 `0.9091`
  - `Metasploit_Brute_Force_SSH` (7): Precision `1.0000`, Recall `0.8571`, F1 `0.9231`
  - `Wipro_bulb` (44): Precision `1.0000`, Recall `1.0000`, F1 `1.0000`
