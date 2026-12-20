"""Reusable Plotly chart builders for NEXUS IDS."""

import pandas as pd
import plotly.express as px


def plot_probability_bar(classes: list[str], probs: list[float]):
    """Plot 12-class probability distribution for a single prediction."""
    df_p = pd.DataFrame({"Attack_type": classes, "Probability": probs}).sort_values(
        "Probability", ascending=True
    )
    fig = px.bar(
        df_p,
        x="Probability",
        y="Attack_type",
        orientation="h",
        title="Predicted Class Probability Distribution",
        color="Probability",
        color_continuous_scale="Teal",
    )
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B1120",
        plot_bgcolor="#111827",
        height=420,
        xaxis_range=[0, 1.05],
        coloraxis_showscale=False,
    )
    return fig


def plot_class_counts(series: pd.Series, title: str):
    """Plot horizontal bar chart of class counts."""
    vc = series.value_counts().reset_index()
    vc.columns = ["Attack_type", "Count"]
    vc = vc.sort_values("Count", ascending=True)
    fig = px.bar(
        vc,
        x="Count",
        y="Attack_type",
        orientation="h",
        title=title,
        color_discrete_sequence=["#06B6D4"],
    )
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B1120",
        plot_bgcolor="#111827",
        height=400,
    )
    return fig


def plot_confidence_hist(confidences: pd.Series):
    """Plot histogram of model confidence scores."""
    fig = px.histogram(
        confidences,
        nbins=20,
        title="Prediction Confidence Distribution",
        labels={"value": "Confidence", "count": "Records"},
        color_discrete_sequence=["#3B82F6"],
    )
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B1120",
        plot_bgcolor="#111827",
        showlegend=False,
        height=350,
    )
    return fig
