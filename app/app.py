"""NEXUS IDS overview dashboard."""

import pandas as pd
import streamlit as st

from components.charts import plot_class_counts, plot_traffic_mix, show_chart
from components.theme import (
    apply_custom_css, get_loaded_model, historical_counts, is_normal_class,
    render_header, render_kpi_grid,
)

st.set_page_config(
    page_title="NEXUS IDS — Threat Intelligence", page_icon="🛡️",
    layout="wide", initial_sidebar_state="expanded",
)
apply_custom_css()
render_header("Overview Dashboard", "Historical network traffic and model performance at a glance.", "Overview")

try:
    pipe, meta = get_loaded_model()
    counts = historical_counts()
except Exception as exc:
    st.error(f"Could not load project data: {exc}")
    st.stop()

normal = int(sum(n for label, n in counts.items() if is_normal_class(label)))
total = int(counts.sum())
attacks = total - normal
cards = [
    ("Analyzed records", f"{total:,}", "Raw dataset", "cyan"),
    ("Attack records", f"{attacks:,}", "Historical labels", "red"),
    ("Normal traffic", f"{normal:,}", "Historical labels", "green"),
    ("Test accuracy", f"{meta['test_metrics']['test_accuracy']:.2%}", "Held-out test set", "cyan"),
]
render_kpi_grid(cards)

st.subheader("Traffic intelligence")
st.caption("Class counts from RT-IoT2022 raw records. These figures describe the dataset, not live traffic.")
with st.container(key="nx_overview_charts"):
    left, right = st.columns([1.3, 1])
    with left:
        show_chart(plot_class_counts(counts, "Distribution by class", aggregated=True))
    with right:
        mix = pd.DataFrame({"Category": ["Normal", "Attack"], "Records": [normal, attacks]})
        show_chart(plot_traffic_mix(mix))

st.subheader("Model profile")
st.caption("Saved pipeline and evaluation metadata")
a, b, c = st.columns(3)
a.metric("Model", "Random Forest")
b.metric("Input features", len(meta["input_features"]))
c.metric("Target classes", len(meta["target_classes"]))
st.info("NEXUS IDS supports analyst review of historical or uploaded flows. Predictions require investigation and do not trigger blocking.")
