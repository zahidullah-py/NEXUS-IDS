"""Theme-aware Plotly visualizations for NEXUS IDS."""

import pandas as pd
import plotly.express as px
import streamlit as st

from components.theme import current_palette


def style_figure(fig, height=400):
    p = current_palette()
    fig.update_layout(
        template="none", paper_bgcolor=p["card"], plot_bgcolor=p["card"],
        font=dict(family="Inter, Arial, sans-serif", color=p["text"], size=12),
        margin=dict(l=16, r=20, t=50, b=24), height=height,
        hoverlabel=dict(bgcolor=p["card"], font_color=p["text"]),
        title_font=dict(size=16, color=p["text"]),
        legend=dict(bgcolor=p["card"], font=dict(color=p["muted"])),
        colorway=[p["accent"], p["secondary"], p["success"], p["warning"], p["critical"]],
    )
    fig.update_xaxes(gridcolor=p["border"], zerolinecolor=p["border"], tickfont_color=p["muted"], automargin=True)
    fig.update_yaxes(gridcolor=p["border"], zerolinecolor=p["border"], tickfont_color=p["muted"], automargin=True)
    return fig


def plot_probability_bar(classes, probs):
    p = current_palette()
    df = pd.DataFrame({"Attack_type": classes, "Probability": probs}).sort_values("Probability")
    fig = px.bar(df, x="Probability", y="Attack_type", orientation="h",
                 title="Class probabilities", color_discrete_sequence=[p["accent"]],
                 labels={"Attack_type": "Class"})
    fig.update_xaxes(range=[0, 1.05], tickformat=".0%")
    return style_figure(fig, 440)


def plot_class_counts(series, title, *, aggregated=False):
    p = current_palette()
    counts = series if aggregated else series.value_counts()
    df = counts.rename_axis("Class").reset_index(name="Records").sort_values("Records")
    fig = px.bar(df, x="Records", y="Class", orientation="h", title=title,
                 color_discrete_sequence=[p["accent"]])
    return style_figure(fig, 410)


def plot_confidence_hist(confidences):
    p = current_palette()
    fig = px.histogram(x=confidences, nbins=20, title="Prediction confidence",
                       labels={"x": "Confidence", "y": "Records"},
                       color_discrete_sequence=[p["secondary"]])
    return style_figure(fig, 360)


def plot_traffic_mix(counts):
    p = current_palette()
    fig = px.pie(counts, names="Category", values="Records", hole=.68,
                 title="Traffic classification", color="Category",
                 color_discrete_map={"Normal": p["success"], "Attack": p["critical"]})
    fig.update_traces(textinfo="percent", hovertemplate="%{label}: %{value:,} records (%{percent})<extra></extra>")
    return style_figure(fig, 410)


def plot_importance(names, values):
    p = current_palette()
    df = pd.DataFrame({"Feature": names, "Importance": values}).nlargest(10, "Importance").sort_values("Importance")
    fig = px.bar(df, x="Importance", y="Feature", orientation="h", title="Top global feature importances",
                 color_discrete_sequence=[p["secondary"]])
    return style_figure(fig, 410)


def show_chart(fig):
    """Render with the figure's own palette, avoiding Streamlit's default template."""
    st.plotly_chart(fig, use_container_width=True, theme=None)
