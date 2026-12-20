# NEXUS IDS — Model Saving & Testing Report (Phase 9)

**Model Artifact:** `models/model.pkl` (4.57 MB, Joblib compressed)  
**Metadata:** `models/model_metadata.json`  
**Prediction Module:** `src/prediction.py`  
**Test Suite:** `tests/test_pipeline.py`, `tests/test_predictions.py`

---

## 1. Saved Pipeline Verification
- Complete scikit-learn `Pipeline` (`ColumnTransformer` + `RandomForestClassifier` with `n_estimators=300`, `max_features=0.3`, `class_weight="balanced_subsample"`, `random_state=42`).
- Accepts raw 82-feature records (`id` and `bwd_URG_flag_count` excluded) and handles imputation, scaling, and one-hot encoding internally.
- All 12 `Attack_type` target classes preserved.

## 2. Automated Test Results (`python -m pytest -v`)
**Result:** **8 passed in 5.46s**

| Test Case | Outcome |
|---|---|
| `test_model_artifacts_exist` | PASSED |
| `test_reload_pipeline_and_metadata` | PASSED |
| `test_single_and_batch_prediction` | PASSED |
| `test_reordered_and_extra_columns` | PASSED |
| `test_missing_required_column_raises` | PASSED |
| `test_empty_input_raises` | PASSED |
| `test_invalid_numeric_type_raises` | PASSED |
| `test_missing_values_and_unknown_category_handled` | PASSED |
