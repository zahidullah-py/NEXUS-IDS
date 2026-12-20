"""Traffic Analysis — Full 82-Feature Manual Input Form."""

import pandas as pd
import streamlit as st
from components.theme import apply_custom_css, get_loaded_model, render_header
from src.prediction import predict_records

st.set_page_config(page_title="Traffic Analysis | NEXUS IDS", layout="wide")
apply_custom_css()

render_header("Traffic Analysis", "Enter a single network flow using the 82 required model inputs.", "Investigation")
st.subheader("Single-record input")
st.caption("Expand each group to review its fields. Submit the completed form to classify the flow.")

pipe, meta = get_loaded_model()
features = meta["input_features"]
cat_features = set(meta["categorical_features"])

PROTO_OPTIONS = ["tcp", "udp", "icmp"]
SERVICE_OPTIONS = ["-", "mqtt", "http", "dns", "ssh", "ssl", "ntp", "dhcp", "irc", "radius"]

if st.button("Reset Form to Defaults"):
    for f in features:
        st.session_state.pop(f"input_{f}", None)
    st.rerun()

assigned = set()
groups = {}
group_specs = [
    ("Protocol & Ports", lambda f: f in {"proto", "service", "id.orig_p", "id.resp_p", "flow_duration"}),
    ("Packet Counts & Rates", lambda f: "pkts" in f or "ratio" in f or "per_sec" in f),
    ("Headers & TCP Flags", lambda f: "header" in f or "flag" in f or "window" in f),
    ("Payload, Subflow & Bulk", lambda f: "payload" in f or "subflow" in f or "bulk" in f),
    ("IAT, Active & Idle Timers", lambda f: "iat" in f or "active" in f or "idle" in f),
]
for grp_name, pred in group_specs:
    cols = [f for f in features if f not in assigned and pred(f)]
    groups[grp_name] = cols
    assigned.update(cols)
remaining = [f for f in features if f not in assigned]
if remaining:
    groups["Other Flow Features"] = remaining

user_values = {}
with st.form("traffic_input_form"):
    for grp_name, cols in groups.items():
        with st.expander(f"{grp_name} ({len(cols)} features)", expanded=(grp_name == "Protocol & Ports")):
            grid = st.columns(3)
            for idx, col in enumerate(cols):
                with grid[idx % 3]:
                    key = f"input_{col}"
                    if col == "proto":
                        user_values[col] = st.selectbox(col, PROTO_OPTIONS, key=key)
                    elif col == "service":
                        user_values[col] = st.selectbox(col, SERVICE_OPTIONS, key=key)
                    else:
                        user_values[col] = st.number_input(col, value=0.0, format="%.4f", key=key)

    submitted = st.form_submit_button("Run Intrusion Detection", type="primary")

if submitted:
    try:
        df_row = pd.DataFrame([user_values])[features]
        res = predict_records(pipe, df_row, meta)
        probs = pipe.predict_proba(df_row)[0]
        st.session_state["last_prediction"] = {
            "row": df_row,
            "predicted_class": str(res["predicted_attack_type"].iloc[0]),
            "confidence": float(res["confidence"].iloc[0]),
            "classes": [str(c) for c in pipe.classes_],
            "probs": [float(p) for p in probs],
        }
        st.success(
            f"Prediction complete: **{res['predicted_attack_type'].iloc[0]}** "
            f"(Confidence: {res['confidence'].iloc[0]:.2%}). Open **Intrusion Detection** or **Explainable AI** to inspect."
        )
    except Exception as exc:
        st.error(f"Prediction failed: {exc}")
