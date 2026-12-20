"""Dataset Insights — Verified RT-IoT2022 Statistics & EDA."""

import streamlit as st
from components.theme import ROOT_DIR, apply_custom_css, render_header

st.set_page_config(page_title="Dataset Insights | NEXUS IDS", layout="wide")
apply_custom_css()

render_header("Dataset Insights", "Explore the historical RT-IoT2022 dataset and cleaning results.", "Data")
st.info(
    "RT-IoT2022 is a historical IoT network traffic dataset from the UCI Machine Learning Repository. "
    "Its class distribution may not represent every real-world production network."
)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Raw Records", "123,117")
c2.metric("Cleaned Records", "117,909")
c3.metric("Input Features", "82")
c4.metric("Missing Values", "0")

st.markdown(
    """
    - **Cleaning Policy:** Dropped `id` (per-class sequential leakage) and `bwd_URG_flag_count` (constant),
      excluded 6 conflicting-label duplicate groups (128 rows), and removed 5,080 exact duplicate rows.
    - **Class Imbalance:** `DOS_SYN_Hping` accounts for ~76.9% of records, while `NMAP_FIN_SCAN` has 28 records.
    """
)

col_a, col_b = st.columns(2)
with col_a:
    p1 = ROOT_DIR / "reports" / "figures" / "01_target_distribution_log.png"
    if p1.exists():
        st.image(str(p1), caption="Target Class Distribution (Log Scale)", use_container_width=True)
with col_b:
    p4 = ROOT_DIR / "reports" / "figures" / "04_proto_vs_attack_heatmap.png"
    if p4.exists():
        st.image(str(p4), caption="Protocol Share (%) per Attack_type", use_container_width=True)
