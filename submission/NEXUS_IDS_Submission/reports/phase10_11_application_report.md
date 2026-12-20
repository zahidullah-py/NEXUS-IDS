# NEXUS IDS — Phase 10 & 11 Application Report

**Entry Point:** `app/app.py`  
**Run Command:** `streamlit run app/app.py`

---

## 1. Files Created
- `.streamlit/config.toml` — Dark cybersecurity theme (`#0B1120` background, `#06B6D4` cyan accent).
- `app/components/theme.py` — Shared CSS, `@st.cache_resource` loader for `models/model.pkl` & `models/model_metadata.json`, and normal/attack class helpers.
- `app/components/charts.py` — Plotly dark-themed charts (probability bar, class counts, confidence histogram).
- `app/app.py` — Overview Dashboard.
- `app/pages/1_Traffic_Analysis.py` — Full 82-feature grouped input form with reset and validation.
- `app/pages/2_Intrusion_Detection.py` — Single-record prediction, confidence, and 12-class probability chart.
- `app/pages/3_Batch_Investigation.py` — CSV upload (25 MB limit), validation, Phase 11 threat analytics, filterable table, and CSV download.
- `app/pages/4_Explainable_AI.py` — Global Top 10 RF & Permutation Importance + individual prediction explanation.
- `app/pages/5_Model_Performance.py` — Verified CV (`0.9718` Macro-F1) and Test metrics (`0.9989` Acc, `0.9834` Macro-F1), confusion matrix, and classification report.
- `app/pages/6_Dataset_Insights.py` — RT-IoT2022 statistics, cleaning policy, and EDA figures.
- `app/pages/7_About_Project.py` — Academic scope, tech stack, UCI URL, and defensive limitations.

## 2. Verification & Test Results
- **Syntax Check (`python -m py_compile ...`):** Passed (exit code 0 across all 10 files).
- **Pytest Suite (`python -m pytest -v`):** **8 passed in 3.20s**.

## 3. Known Limitations
- Analyzes historical RT-IoT2022 records and compatible CSVs only; does not perform live packet capture or automatic blocking.
- Predictions are decision-support indicators for security analysts, not confirmed security incidents.
