"""Model Performance Center — Verified CV & Test Metrics."""

import streamlit as st
from components.theme import ROOT_DIR, apply_custom_css, get_loaded_model, render_header

st.set_page_config(page_title="Model Performance | NEXUS IDS", layout="wide")
apply_custom_css()

render_header("Model Performance", "Held-out evaluation metrics and class-level performance artifacts.", "Model intelligence")
pipe, meta = get_loaded_model()
tm = meta.get("test_metrics", {})
cv_res = meta.get("cv_results", {})

def _fmt(val):
    return f"{val:.4f}" if isinstance(val, (int, float)) else "N/A"

m1, m2, m3, m4, m5 = st.columns(5)
m1.metric("Test Accuracy", _fmt(tm.get("test_accuracy")))
m2.metric("Macro Precision", _fmt(tm.get("test_macro_precision")))
m3.metric("Macro Recall", _fmt(tm.get("test_macro_recall")))
m4.metric("Test Macro-F1", _fmt(tm.get("test_macro_f1")))
m5.metric("5-Fold CV Macro-F1", _fmt(cv_res.get("cv_macro_f1")))

st.warning(
    "Rare-class limitation: `NMAP_FIN_SCAN` (6 test samples, recall 0.8333) and "
    "`Metasploit_Brute_Force_SSH` (7 test samples, recall 0.8571) have very small sample counts, "
    "so a single misclassified flow shifts recall noticeably."
)

c1, c2 = st.columns(2)
with c1:
    p15 = ROOT_DIR / "reports" / "figures" / "15_final_classification_report.png"
    if p15.exists():
        st.image(str(p15), caption="Per-Class Classification Report", use_container_width=True)
with c2:
    p16 = ROOT_DIR / "reports" / "figures" / "16_final_confusion_matrix.png"
    if p16.exists():
        st.image(str(p16), caption="Test Set Confusion Matrix", use_container_width=True)
