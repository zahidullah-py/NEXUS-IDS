# NEXUS IDS — Streamlit Runtime Fixes Report

## 1. Error 1: `StreamlitDuplicateElementKey` (`input_flow_duration`) in `app/pages/1_Traffic_Analysis.py`
- **Root Cause:** Feature grouping predicates were evaluated independently without tracking already-assigned features, allowing a feature to match more than one group.
- **Fix Applied:** Built `groups` sequentially with an `assigned` set so every one of the 82 raw input features is assigned to at most one group and rendered exactly once with a unique `input_<feature>` key.

## 2. Error 2: `KeyError: 'test_f1_macro'` in `app/pages/5_Model_Performance.py`
- **Root Cause:** `models/model_metadata.json` stores the metric under `test_metrics["test_macro_f1"]`, whereas `5_Model_Performance.py` accessed `tm["test_f1_macro"]`.
- **Fix Applied:** Updated the key to `tm.get("test_macro_f1")` and added a safe `_fmt()` helper for all 5 metrics so missing optional keys display `"N/A"` instead of crashing.

## 3. Verification Results
- **Syntax Check (`python -m py_compile ...`):** Passed (exit code 0).
- **Pytest Suite (`python -m pytest tests/ -v`):** **8 passed in 3.39s** (no model or dataset files modified).
