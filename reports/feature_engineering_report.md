# NEXUS IDS — Feature Engineering & Feature Selection Report

**Module:** `src/feature_selection.py`  
**Figure:** `reports/figures/10_feature_importance_mi_rf.png`  
**Leakage Policy:** All ranking and 3-fold stratified CV comparisons were performed **strictly on `X_train`, `y_train` (`n = 94,327`)**; `X_test` was never touched.

---

## 1. Engineered Features (`NetworkFeatureEngineer`)
We added 5 domain-grounded network traffic features using only existing columns, with zero-division guards:
1. `total_pkts` = `fwd_pkts_tot + bwd_pkts_tot` (total bidirectional packet volume)
2. `fwd_bwd_pkt_ratio` = `fwd_pkts_tot / (bwd_pkts_tot + 1.0)` (asymmetry ratio; SYN/UDP floods have very high forward-to-backward ratios)
3. `total_payload_bytes` = `fwd_pkts_payload.tot + bwd_pkts_payload.tot` (total application payload volume)
4. `fwd_bwd_payload_ratio` = `fwd_pkts_payload.tot / (bwd_pkts_payload.tot + 1.0)` (payload asymmetry)
5. `log1p_flow_duration` = `log1p(clip(flow_duration, 0))` (compresses right-skewed flow durations)

## 2. Feature Selection Methodology (Training Data Only)
We combined:
- `VarianceThreshold(0.0)` to confirm no remaining constant features.
- **Mutual Information (`mutual_info_classif`)** on a 20,000-row training subsample to measure non-linear dependency with `Attack_type`.
- **Random Forest Importance** (`class_weight="balanced"`) to capture multiclass and minority-class splits.

## 3. Subset Comparison (3-Fold Stratified CV on `X_train`)

| Subset | Input Features | Transformed Features | CV Accuracy | CV Macro-F1 | CV Weighted-F1 |
|---|---:|---:|---:|---:|---:|
| **A: Original Cleaned** | 82 | 92 | 0.9961 | **0.9347** | 0.9963 |
| **B: Reduced Top 30** | 31 | 41 | 0.9788 | 0.8448 | 0.9787 |
| **C: Engineered + Top 35** | 36 | 46 | 0.9958 | 0.9303 | 0.9958 |

## 4. Recommendation
- **Subset C (`C_Engineered_Top35`, 36 input features)** is the best balance for **NEXUS IDS**:
  - Achieves nearly identical Macro-F1 (`0.9303` vs `0.9347`) and Accuracy (`0.9958` vs `0.9961`) to the full 82-feature set.
  - Cuts input features by **56%** (from 82 to 36), making the Streamlit manual prediction form much cleaner and faster to train/explain.
  - Two engineered features (`total_payload_bytes` and `fwd_bwd_payload_ratio`) ranked in the **Top 15** overall.
