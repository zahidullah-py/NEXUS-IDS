"""Intrusion Detection — Single Prediction Result & Probability Breakdown."""

import streamlit as st
from components.charts import plot_probability_bar, show_chart
from components.theme import apply_custom_css, is_normal_class, render_header

st.set_page_config(page_title="Intrusion Detection | NEXUS IDS", layout="wide")
apply_custom_css()

render_header("Intrusion Detection", "Review the most recent single-record classification and class probabilities.", "Investigation")

pred = st.session_state.get("last_prediction")
if not pred:
    st.warning("No prediction has been run yet. Go to **Traffic Analysis** to submit a record.")
else:
    cls = pred["predicted_class"]
    conf = pred["confidence"]
    normal = is_normal_class(cls)

    c1, c2, c3 = st.columns(3)
    c1.metric("Predicted Class", cls)
    c2.metric("Model Confidence", f"{conf:.2%}")
    with c3:
        st.write("**Traffic Interpretation**")
        if normal:
            st.markdown('<span class="badge-normal">Normal IoT Traffic Pattern</span>', unsafe_allow_html=True)
        else:
            st.markdown('<span class="badge-attack">Potential Attack Pattern</span>', unsafe_allow_html=True)

    st.info(
        "Note: This is a machine learning classification, not proof of a confirmed security incident. "
        "A security analyst should investigate suspicious predictions."
    )
    show_chart(plot_probability_bar(pred["classes"], pred["probs"]))
