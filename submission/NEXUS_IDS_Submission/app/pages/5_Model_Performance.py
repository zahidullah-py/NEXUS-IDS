"""Model Performance Center — Verified CV & Test Metrics."""

import streamlit as st
from components.theme import ROOT_DIR, apply_custom_css, get_loaded_model

st.set_page_config(page_title="Model Performance | NEXUS IDS", layout="wide")
apply_custom_css()

st.title("📊 Model Performance Center")
pipe, meta = get_loaded_model()
tm = meta["test_metrics"]

m1, m2, m3, m4, m5 = st.columns(5)
m1.metric("Test Accuracy", f"{tm['test_accuracy']:.4f}")
m2.metric("Macro Precision", f"{tm['test_macro_precision']:.4f}")
m3.metric("Macro Recall", f"{tm['test_macro_recall']:.4f}")
m4.metric("Test Macro-F1", f"{tm['test_f1_macro']:.4f}")
m5.metric("5-Fold CV Macro-F1", f"{meta['cv_results']['cv_macro_f1']:.4f}")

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
