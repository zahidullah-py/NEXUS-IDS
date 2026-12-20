"""Midnight Cyber Plotly chart builders for NEXUS IDS."""

import pandas as pd
import plotly.express as px

_LAYOUT = dict(
    template="plotly_dark",
    paper_bgcolor="#17263B",
    plot_bgcolor="#0B1220",
    font=dict(color="#E2E8F0", size=12),
    margin=dict(l=20, r=20, t=45, b=20),
)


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
        color_continuous_scale=["#1E3A8A", "#22D3EE"],
    )
    fig.update_layout(**_LAYOUT, height=420, xaxis_range=[0, 1.05], coloraxis_showscale=False)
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
        color_discrete_sequence=["#22D3EE"],
    )
    fig.update_layout(**_LAYOUT, height=400)
    return fig


def plot_confidence_hist(confidences: pd.Series):
    """Plot histogram of model confidence scores."""
    fig = px.histogram(
        confidences,
        nbins=20,
        title="Prediction Confidence Distribution",
        labels={"value": "Confidence", "count": "Records"},
        color_discrete_sequence=["#818CF8"],
    )
    fig.update_layout(**_LAYOUT, showlegend=False, height=360)
    return fig
