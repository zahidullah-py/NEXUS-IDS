"""NEXUS IDS — Overview Dashboard (Midnight Cyber SOC)."""

import streamlit as st
from components.theme import ROOT_DIR, apply_custom_css, get_loaded_model, render_header, render_kpi_card

st.set_page_config(
    page_title="NEXUS IDS — Threat Intelligence",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)
apply_custom_css()

render_header(
    "🛡️ NEXUS IDS — Threat Intelligence Overview",
    "Explainable Machine Learning-Based Network Intrusion Detection Prototype for IoT Networks (RT-IoT2022)",
)

try:
    pipe, meta = get_loaded_model()
    model_loaded = True
except Exception as exc:
    model_loaded = False
    st.error(f"Model unavailable: {exc}")

if model_loaded:
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_kpi_card("Model Status", "LOADED", "Pipeline Ready", tone="green")
    with c2:
        render_kpi_card("Target Classes", str(len(meta["target_classes"])), "Multiclass Attack_type", tone="cyan")
    with c3:
        render_kpi_card("Input Features", str(len(meta["input_features"])), "80 Numeric + 2 Cat", tone="cyan")
    with c4:
        render_kpi_card("Test Macro-F1", f"{meta['test_metrics']['test_macro_f1']:.4f}", "Untouched 20% Split", tone="green")

    c_left, c_right = st.columns([1.2, 1])
    with c_left:
        st.subheader("System Scope & Architecture")
        st.info(
            "NEXUS IDS is a supervised ML decision-support prototype trained on historical **RT-IoT2022** "
            "network flow records. It does **not** perform live packet capture, real-time monitoring, "
            "or automatic firewall blocking. All predictions should be reviewed by a security analyst."
        )
        st.markdown(
            f"""
            - **Selected Model:** `{meta['model_name']}` (`n_estimators=300`, `class_weight='balanced_subsample'`)
            - **5-Fold CV Macro-F1:** `{meta['cv_results']['cv_macro_f1']:.4f}`
            - **Test Accuracy:** `{meta['test_metrics']['test_accuracy']:.4f}` | **Weighted-F1:** `{meta['test_metrics']['test_weighted_f1']:.4f}`
            - **Dataset:** `{meta['dataset_name']}` (123,117 raw → 117,909 cleaned records)
            """
        )
    with c_right:
        st.subheader("Historical Dataset Class Distribution")
        fig_path = ROOT_DIR / "reports" / "figures" / "08_cleaned_class_distribution.png"
        if fig_path.exists():
            st.image(str(fig_path), use_container_width=True)
