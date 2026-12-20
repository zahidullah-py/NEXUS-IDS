"""Midnight Cyber SOC theme, model loader, and reusable UI helpers for NEXUS IDS."""

import sys
from pathlib import Path
import streamlit as st

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.prediction import load_model  # noqa: E402

NORMAL_CLASSES = {"Thing_Speak", "MQTT_Publish", "Wipro_bulb"}


def apply_custom_css() -> None:
    """Apply Midnight Cyber SOC styling across all pages."""
    st.markdown(
        """
        <style>
        .stApp { background-color: #0B1220; color: #E2E8F0; }
        section[data-testid="stSidebar"] {
            background-color: #111C2E;
            border-right: 1px solid #26364D;
        }
        .nexus-header {
            background-color: #17263B;
            border: 1px solid #26364D;
            border-left: 4px solid #22D3EE;
            border-radius: 8px;
            padding: 1.1rem 1.4rem;
            margin-bottom: 1.25rem;
        }
        .nexus-header h1 {
            margin: 0;
            font-size: 1.65rem;
            color: #E2E8F0;
            font-weight: 700;
        }
        .nexus-header p {
            margin: 0.35rem 0 0 0;
            color: #94A3B8;
            font-size: 0.95rem;
        }
        .nexus-kpi {
            background-color: #17263B;
            border: 1px solid #26364D;
            border-radius: 8px;
            padding: 0.95rem 1.1rem;
            margin-bottom: 0.75rem;
        }
        .nexus-kpi-label {
            color: #94A3B8;
            font-size: 0.8rem;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }
        .nexus-kpi-val {
            color: #E2E8F0;
            font-size: 1.5rem;
            font-weight: 700;
            margin-top: 0.2rem;
        }
        .nexus-kpi-sub { font-size: 0.8rem; margin-top: 0.2rem; }
        .tone-cyan { color: #22D3EE; }
        .tone-green { color: #34D399; }
        .tone-amber { color: #F59E0B; }
        .tone-red { color: #F87171; }
        .badge-attack {
            background-color: rgba(248, 113, 113, 0.14);
            color: #F87171;
            border: 1px solid #F87171;
            padding: 0.25rem 0.7rem;
            border-radius: 4px;
            font-weight: 600;
            display: inline-block;
        }
        .badge-normal {
            background-color: rgba(52, 211, 153, 0.14);
            color: #34D399;
            border: 1px solid #34D399;
            padding: 0.25rem 0.7rem;
            border-radius: 4px;
            font-weight: 600;
            display: inline-block;
        }
        .sidebar-brand {
            padding: 0.5rem 0 0.75rem 0;
            border-bottom: 1px solid #26364D;
            margin-bottom: 0.75rem;
        }
        .sidebar-brand-title {
            color: #22D3EE;
            font-weight: 700;
            font-size: 1.1rem;
            margin: 0;
        }
        .sidebar-brand-sub {
            color: #94A3B8;
            font-size: 0.78rem;
            margin: 0.15rem 0 0 0;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    with st.sidebar:
        st.markdown(
            '<div class="sidebar-brand">'
            '<p class="sidebar-brand-title">🛡️ NEXUS IDS</p>'
            '<p class="sidebar-brand-sub">IoT Threat Intelligence SOC</p>'
            "</div>",
            unsafe_allow_html=True,
        )


def render_header(title: str, subtitle: str) -> None:
    """Render a consistent Midnight Cyber page header."""
    st.markdown(
        f'<div class="nexus-header"><h1>{title}</h1><p>{subtitle}</p></div>',
        unsafe_allow_html=True,
    )


def render_kpi_card(label: str, value: str, subtext: str = "", tone: str = "cyan") -> None:
    """Render a styled SOC KPI card."""
    st.markdown(
        f'<div class="nexus-kpi">'
        f'<div class="nexus-kpi-label">{label}</div>'
        f'<div class="nexus-kpi-val">{value}</div>'
        f'<div class="nexus-kpi-sub tone-{tone}">{subtext}</div>'
        f"</div>",
        unsafe_allow_html=True,
    )


@st.cache_resource
def get_loaded_model():
    """Load and cache the trusted project pipeline and metadata."""
    model_path = ROOT_DIR / "models" / "model.pkl"
    meta_path = ROOT_DIR / "models" / "model_metadata.json"
    return load_model(model_path=model_path, metadata_path=meta_path)


def is_normal_class(label: str) -> bool:
    """Return True if label is one of the verified normal IoT traffic classes."""
    return label in NORMAL_CLASSES
