"""Shared NEXUS IDS design system and navigation."""

import sys
from html import escape
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.prediction import load_model  # noqa: E402

NORMAL_CLASSES = {"Thing_Speak", "MQTT_Publish", "Wipro_bulb"}
THEMES = {
    "Midnight Cyber": dict(
        bg="#0B1220", sidebar="#111C2E", card="#17263B", accent="#22D3EE",
        secondary="#818CF8", success="#34D399", warning="#F59E0B",
        critical="#F87171", text="#E2E8F0", muted="#94A3B8", border="#26364D",
        scheme="dark",
    ),
    "Arctic Professional": dict(
        bg="#F5F7FB", sidebar="#FFFFFF", card="#FFFFFF", accent="#0891B2",
        secondary="#6366F1", success="#059669", warning="#D97706",
        critical="#DC2626", text="#172033", muted="#64748B", border="#E2E8F0",
        scheme="light",
    ),
}
PAGES = [
    ("app.py", "Overview Dashboard", ":material/dashboard:"),
    ("pages/1_Traffic_Analysis.py", "Traffic Analysis", ":material/tune:"),
    ("pages/2_Intrusion_Detection.py", "Intrusion Detection", ":material/security:"),
    ("pages/3_Batch_Investigation.py", "Batch Investigation", ":material/folder_open:"),
    ("pages/4_Explainable_AI.py", "Explainable AI", ":material/insights:"),
    ("pages/5_Model_Performance.py", "Model Performance", ":material/query_stats:"),
    ("pages/6_Dataset_Insights.py", "Dataset Insights", ":material/database:"),
    ("pages/7_About_Project.py", "About Project", ":material/info:"),
]


def current_palette():
    return THEMES.get(st.session_state.get("nexus_theme", "Midnight Cyber"), THEMES["Midnight Cyber"])


def _save_theme():
    st.session_state["nexus_theme"] = st.session_state["_nexus_theme_picker"]


def apply_custom_css():
    """Apply the selected palette and shared navigation on every page."""
    p = current_palette()
    variables = ";".join(f"--nx-{k}:{v}" for k, v in p.items())
    css = """
    <style>
    :root { VARIABLES; }
    .stApp, [data-testid="stAppViewContainer"] {
      background:var(--nx-bg); color:var(--nx-text); color-scheme:var(--nx-scheme);
    }
    [data-testid="stHeader"] { background:transparent; }
    [data-testid="stMainBlockContainer"] { max-width:1600px; padding:2rem 3rem 4rem; }
    section[data-testid="stSidebar"] { background:var(--nx-sidebar); border-right:1px solid var(--nx-border); }
    section[data-testid="stSidebar"] > div { background:var(--nx-sidebar); }
    [data-testid="stSidebarNav"] { display:none; }
    [data-testid="stSidebarContent"] { padding-top:1rem; }
    [data-testid="stMarkdownContainer"] p, [data-testid="stMarkdownContainer"] li,
    [data-testid="stWidgetLabel"] p, [data-testid="stCaptionContainer"] p,
    [data-testid="stMetricLabel"] p, h1,h2,h3,h4 { color:var(--nx-text); }
    [data-testid="stCaptionContainer"] p { color:var(--nx-muted); }
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p { color:var(--nx-muted) !important; }
    .nx-brand { display:flex; align-items:center; gap:12px; padding:0 0 18px; border-bottom:1px solid var(--nx-border); margin-bottom:10px; }
    .nx-mark { width:40px; height:40px; display:grid; place-items:center; border:1px solid var(--nx-accent); border-radius:12px; color:var(--nx-accent); }
    .nx-brand strong { display:block; color:var(--nx-text); font-size:1.15rem; letter-spacing:.08em; }
    .nx-brand small, .nx-eyebrow { color:var(--nx-muted); font-size:.70rem; font-weight:650; letter-spacing:.11em; text-transform:uppercase; }
    .nx-hero { padding:1.25rem 0 1.5rem; margin-bottom:1rem; border-bottom:1px solid var(--nx-border); }
    .nx-eyebrow { color:var(--nx-accent); margin-bottom:.55rem; }
    .nx-hero h1 { color:var(--nx-text); font-size:clamp(1.65rem,3vw,2.65rem); line-height:1.15; margin:0; letter-spacing:-.045em; }
    .nx-hero p { color:var(--nx-muted); margin:.55rem 0 0; line-height:1.55; max-width:760px; }
    .nexus-kpi, [data-testid="stMetric"] { background:var(--nx-card); border:1px solid var(--nx-border); border-radius:14px; padding:1rem 1.15rem; }
    .nexus-kpi { margin-bottom:.7rem; border-top:2px solid var(--nx-accent); min-height:112px; }
    .nexus-kpi-label, [data-testid="stMetricLabel"] p { color:var(--nx-muted); font-size:.8rem; font-weight:600; }
    .nexus-kpi-val, [data-testid="stMetricValue"] { color:var(--nx-text); font-size:1.7rem; font-weight:700; letter-spacing:-.035em; }
    .nexus-kpi-sub { font-size:.78rem; margin-top:.25rem; }
    .tone-cyan { color:var(--nx-accent); } .tone-green { color:var(--nx-success); }
    .tone-amber { color:var(--nx-warning); } .tone-red { color:var(--nx-critical); }
    .badge-attack,.badge-normal { display:inline-block; border:1px solid currentColor; border-radius:999px; padding:.25rem .7rem; font-weight:600; }
    .badge-attack { color:var(--nx-critical); } .badge-normal { color:var(--nx-success); }
    [data-testid="stExpander"], [data-testid="stForm"], [data-testid="stDataFrame"] {
      border:1px solid var(--nx-border); border-radius:12px; background:var(--nx-card);
    }
    [data-testid="stExpander"] summary { background:var(--nx-sidebar) !important; color:var(--nx-text) !important; }
    [data-testid="stAlertContainer"] { background:var(--nx-card) !important; color:var(--nx-text) !important; border:1px solid var(--nx-border); border-left:3px solid var(--nx-accent); }
    [data-testid="stAlertContainer"] svg { color:var(--nx-accent) !important; }
    [data-testid="stMarkdownContainer"] code { background:var(--nx-sidebar) !important; color:var(--nx-accent) !important; }
    [data-baseweb="input"], [data-baseweb="textarea"], [data-baseweb="select"] > div,
    [data-testid="stNumberInputContainer"], [data-testid="stFileUploaderDropzone"] {
      background:var(--nx-card) !important; color:var(--nx-text) !important; border-color:var(--nx-border) !important;
    }
    input, textarea, [data-baseweb="select"] span { color:var(--nx-text) !important; }
    [data-testid="stSelectbox"] [role="group"] {
      background:var(--nx-card) !important; color:var(--nx-text) !important;
      border-color:var(--nx-border) !important;
    }
    [data-testid="stSelectbox"] input, [data-testid="stSelectbox"] [role="group"] * {
      color:var(--nx-text) !important;
    }
    .nx-kpi-grid { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:12px; }
    .nx-kpi-grid .nexus-kpi { margin:0; min-width:0; }
    .nexus-kpi-val { white-space:nowrap; font-size:clamp(1.25rem,2.4vw,1.7rem); }
    .nx-kpi-grid .nexus-kpi-label { overflow-wrap:normal; }
    @media(max-width:1100px) {
      [data-testid="stMainBlockContainer"] { padding:2rem 1.5rem 3rem; }
      .nx-kpi-grid { grid-template-columns:repeat(2,minmax(0,1fr)); }
      .st-key-nx_overview_charts [data-testid="stHorizontalBlock"] { flex-wrap:wrap; }
      .st-key-nx_overview_charts [data-testid="stColumn"] { flex:1 1 100% !important; width:100% !important; }
    }
    @media(max-width:480px) { .nx-kpi-grid { grid-template-columns:1fr; } }
    [data-baseweb="popover"] [role="listbox"], [data-baseweb="menu"], [role="option"] {
      background:var(--nx-card) !important; color:var(--nx-text) !important;
    }
    [data-testid="stButton"] button, [data-testid="stDownloadButton"] button,
    [data-testid="stFormSubmitButton"] button, [data-testid="stFileUploader"] button {
      border-radius:9px; border-color:var(--nx-border); color:var(--nx-text); background:var(--nx-card);
    }
    [data-testid="stButton"] button:hover, [data-testid="stDownloadButton"] button:hover { border-color:var(--nx-accent); color:var(--nx-accent); }
    button[kind="primary"], [data-testid="stBaseButton-primary"] {
      background:var(--nx-accent) !important; color:#071522 !important; border-color:var(--nx-accent) !important;
    }
    [data-testid="stPageLink"] a { border-radius:9px; padding:.35rem .55rem; color:var(--nx-text); }
    [data-testid="stPageLink"] a:hover, [data-testid="stPageLink"] a[aria-current="page"] {
      background:var(--nx-card); color:var(--nx-accent);
    }
    @media(max-width:800px) {
      [data-testid="stMainBlockContainer"] { padding:1.25rem 1rem 3rem; }
      .nexus-kpi { min-height:unset; }
    }
    </style>
    """.replace("VARIABLES", variables)
    st.markdown(css, unsafe_allow_html=True)
    with st.sidebar:
        st.markdown(
            '<div class="nx-brand"><div class="nx-mark">'
            '<svg width="25" height="28" viewBox="0 0 25 28" fill="none" aria-hidden="true">'
            '<path d="M12.5 2 23 6v8c0 6-5 10-10.5 12C7 24 2 20 2 14V6L12.5 2Z" stroke="currentColor" stroke-width="1.8"/>'
            '<path d="m7 17 4-7 3 5 4-6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
            '</svg></div><div><strong>NEXUS IDS</strong><small>Threat intelligence</small></div></div>',
            unsafe_allow_html=True,
        )
        st.caption("WORKSPACE")
        for path, label, icon in PAGES:
            st.page_link(path, label=label, icon=icon)
        st.divider()
        st.caption("APPEARANCE")
        st.session_state["_nexus_theme_picker"] = st.session_state.get("nexus_theme", "Midnight Cyber")
        st.selectbox("Interface theme", list(THEMES), key="_nexus_theme_picker", on_change=_save_theme)


def render_header(title, subtitle, section="Threat intelligence"):
    st.markdown(
        f'<div class="nx-hero"><div class="nx-eyebrow">NEXUS IDS / {escape(section)}</div>'
        f'<h1>{escape(title)}</h1><p>{escape(subtitle)}</p></div>', unsafe_allow_html=True,
    )


def render_kpi_card(label, value, subtext="", tone="cyan"):
    tone = tone if tone in {"cyan", "green", "amber", "red"} else "cyan"
    st.markdown(
        f'<div class="nexus-kpi"><div class="nexus-kpi-label">{escape(str(label))}</div>'
        f'<div class="nexus-kpi-val">{escape(str(value))}</div>'
        f'<div class="nexus-kpi-sub tone-{tone}">{escape(str(subtext))}</div></div>',
        unsafe_allow_html=True,
    )


def render_kpi_grid(cards):
    parts = []
    for label, value, subtext, tone in cards:
        tone = tone if tone in {"cyan", "green", "amber", "red"} else "cyan"
        parts.append(
            f'<div class="nexus-kpi"><div class="nexus-kpi-label">{escape(str(label))}</div>'
            f'<div class="nexus-kpi-val">{escape(str(value))}</div>'
            f'<div class="nexus-kpi-sub tone-{tone}">{escape(str(subtext))}</div></div>'
        )
    st.markdown('<div class="nx-kpi-grid">' + ''.join(parts) + '</div>', unsafe_allow_html=True)


@st.cache_resource
def get_loaded_model():
    return load_model(model_path=ROOT_DIR / "models/model.pkl", metadata_path=ROOT_DIR / "models/model_metadata.json")


@st.cache_data
def historical_counts():
    return pd.read_csv(ROOT_DIR / "data/raw/RT_IoT2022_raw.csv", usecols=["Attack_type"])["Attack_type"].value_counts()


def is_normal_class(label):
    return label in NORMAL_CLASSES
