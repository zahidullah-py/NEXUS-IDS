# NEXUS IDS — Final Application Quality Audit

**Audit Date:** 2026-12-08  
**Scope:** All 7 Streamlit pages, `app/app.py`, `src/prediction.py`, `models/model.pkl`, `models/model_metadata.json`, `submission/test_data/nexus_ids_batch_test.csv`.

---

## PASS / FAIL Audit Table

| Check | Status | Evidence |
|---|---|---|
| 1. All 7 pages + `app/app.py` compile without syntax errors | **PASS** | `python -m py_compile` exited with code 0 across all 8 files |
| 2. Single-record prediction & validation | **PASS** | `tests/test_predictions.py::test_single_and_batch_prediction` PASSED |
| 3. Batch prediction with 20-row test CSV | **PASS** | `predict_records()` returned 20 predictions on `nexus_ids_batch_test.csv` |
| 4. Batch result count is exactly 20 | **PASS** | `len(preds) == 20` verified |
| 5. Prediction probabilities sum to 1.0 | **PASS** | `np.allclose(probs.sum(axis=1), 1.0)` verified |
| 6. CSV download includes filtered/all 20 predictions | **PASS** | `3_Batch_Investigation.py` exports `filtered.to_csv(index=False)` |
| 7. Filters do not alter underlying predictions | **PASS** | `filtered = result_df[result_df["predicted_attack_type"].isin(selected_cls)]` |
| 8. Raw dataset, `model.pkl`, and metadata unmodified | **PASS** | Read-only audit; no model or dataset changes |
| 9. Displayed metrics match `model_metadata.json` | **PASS** | `5_Model_Performance.py` reads `test_accuracy`, `test_macro_precision`, `test_macro_recall`, `test_macro_f1`, `cv_macro_f1` directly |
| 10. Project limitations clearly documented | **PASS** | Documented in `app/app.py`, `2_Intrusion_Detection.py`, `5_Model_Performance.py`, `7_About_Project.py` |

## Pytest Suite Results
- **Command:** `python -m pytest tests/ -v`
- **Result:** **8 passed in 6.73s**

## Known Limitations & Recommendations
- **Limitations:** Analyzes historical RT-IoT2022 records and compatible CSVs only (no live packet capture or automatic blocking); rare classes (`NMAP_FIN_SCAN`, `Metasploit_Brute_Force_SSH`) have small test support.
- **Recommendations:** Capture 3–5 live UI screenshots, deploy to Streamlit Community Cloud for a public URL, export `NEXUS_IDS_Final_Project_Report.md` to PDF, and refresh `submission/NEXUS_IDS_Submission.zip` once those manual items are ready.
