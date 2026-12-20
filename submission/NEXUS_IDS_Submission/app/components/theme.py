"""Shared styling, model loading, and UI helpers for NEXUS IDS."""

import sys
from pathlib import Path
import streamlit as st

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.prediction import load_model  # noqa: E402

NORMAL_CLASSES = {"Thing_Speak", "MQTT_Publish", "Wipro_bulb"}


def apply_custom_css() -> None:
    """Apply restrained dark cybersecurity styling."""
    st.markdown(
        """
        <style>
        .nexus-card {
            background-color: #111827;
            border: 1px solid #1F2937;
            border-radius: 8px;
            padding: 1rem 1.25rem;
            margin-bottom: 1rem;
        }
        .badge-attack {
            background-color: rgba(239, 68, 68, 0.15);
            color: #F87171;
            border: 1px solid #EF4444;
            padding: 0.25rem 0.65rem;
            border-radius: 4px;
            font-weight: 600;
            display: inline-block;
        }
        .badge-normal {
            background-color: rgba(16, 185, 129, 0.15);
            color: #34D399;
            border: 1px solid #10B981;
            padding: 0.25rem 0.65rem;
            border-radius: 4px;
            font-weight: 600;
            display: inline-block;
        }
        .badge-warn {
            background-color: rgba(245, 158, 11, 0.15);
            color: #FBBF24;
            border: 1px solid #F59E0B;
            padding: 0.25rem 0.65rem;
            border-radius: 4px;
            font-weight: 600;
            display: inline-block;
        }
        </style>
        """,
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
