"""Explainable AI (XAI) — Global, Permutation, and Individual Explanations."""

import pandas as pd
import streamlit as st
from components.theme import ROOT_DIR, apply_custom_css, get_loaded_model, render_header
from components.charts import plot_importance, show_chart
from src.explainability import explain_single_prediction, get_transformed_feature_names

st.set_page_config(page_title="Explainable AI | NEXUS IDS", layout="wide")
apply_custom_css()

render_header("Explainable AI", "Inspect model feature influence and individual prediction context.", "Model intelligence")
st.info(
    "Feature importance shows statistical influence/association used by the Random Forest model, **not** causal proof."
)

pipe, meta = get_loaded_model()

c1, c2 = st.columns(2)
with c1:
    st.subheader("Top 10 Global Feature Importances")
    names = get_transformed_feature_names(pipe.named_steps["preprocessor"])
    show_chart(plot_importance(names, pipe.named_steps["classifier"].feature_importances_))
with c2:
    st.subheader("Permutation Importance (Test Subsample)")
    p18 = ROOT_DIR / "reports" / "figures" / "18_permutation_importance.png"
    if p18.exists():
        st.image(str(p18), use_container_width=True)

st.markdown("---")
st.subheader("Individual Prediction Explanation")
pred = st.session_state.get("last_prediction")
if not pred:
    st.warning("Run a prediction in **Traffic Analysis** to see its individual feature explanation.")
else:
    feat_names = get_transformed_feature_names(pipe.named_steps["preprocessor"])
    exp = explain_single_prediction(pipe, pred["row"], feat_names, top_k=5)
    st.write(f"**Predicted Class:** `{exp['predicted_class']}` | **Confidence:** `{exp['confidence']:.2%}`")
    st.dataframe(pd.DataFrame(exp["top_influential_features"]), use_container_width=True)
