"""About Project — Academic Scope, Architecture & Limitations."""

import streamlit as st
from components.theme import apply_custom_css, render_header

st.set_page_config(page_title="About Project | NEXUS IDS", layout="wide")
apply_custom_css()

render_header("About NEXUS IDS", "Project scope, architecture, and responsible use.", "Project")
st.markdown(
    """
    ### Design and Development of an Explainable Machine Learning-Based Network Intrusion Detection System for IoT Networks

    - **Academic Purpose:** BS Computer Science AI Lab Final Semester Project.
    - **Dataset Source:** UCI Machine Learning Repository — [RT-IoT2022 (ID: 942)](https://archive.ics.uci.edu/dataset/942/rt-iot2022)
    - **Technology Stack:** Python 3.13, Scikit-learn, Pandas, NumPy, Plotly, Streamlit, Joblib, Pytest.
    - **ML Architecture:** Stratified 80/20 split (`random_state=42`) → `ColumnTransformer` (Median/Most-Frequent Imputation, StandardScaler, OneHotEncoder) → Tuned `RandomForestClassifier` (`n_estimators=300`, `max_features=0.3`, `class_weight='balanced_subsample'`).
    - **Defensive Cybersecurity Scope & Limitations:**
      - Analyzes historical RT-IoT2022 records and compatible user-provided CSVs.
      - Does **not** perform live packet capture, real-time monitoring, or automatic attack blocking.
      - Predictions are decision-support indicators for security analysts, not confirmed security incidents.
    """
)
