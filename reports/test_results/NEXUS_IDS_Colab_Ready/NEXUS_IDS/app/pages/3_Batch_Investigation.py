"""Batch Investigation & Phase 11 Analytics Dashboard."""

import pandas as pd
import streamlit as st
from components.charts import plot_class_counts, plot_confidence_hist
from components.theme import apply_custom_css, get_loaded_model, is_normal_class
from src.prediction import predict_records

st.set_page_config(page_title="Batch Investigation | NEXUS IDS", layout="wide")
apply_custom_css()

st.title("📂 Batch Investigation & Threat Analytics")
st.write("Upload a compatible CSV file (max 25 MB) containing the 82 raw input features.")

pipe, meta = get_loaded_model()
uploaded = st.file_uploader("Upload Network Traffic CSV", type=["csv"], max_upload_size=25)

if uploaded is not None:
    if uploaded.size > 25 * 1024 * 1024:
        st.error("File exceeds 25 MB limit. Please upload a smaller CSV.")
    else:
        try:
            df_in = pd.read_csv(uploaded)
            preds_df = predict_records(pipe, df_in, meta)
            result_df = pd.concat([df_in.reset_index(drop=True), preds_df], axis=1)
            result_df["traffic_category"] = result_df["predicted_attack_type"].apply(
                lambda x: "Normal" if is_normal_class(x) else "Attack"
            )

            # Phase 11 Analytics Summary
            st.subheader("Batch Threat Analytics Summary")
            k1, k2, k3, k4 = st.columns(4)
            k1.metric("Records Analyzed", f"{len(result_df):,}")
            k2.metric("Predicted Attack", f"{(result_df['traffic_category'] == 'Attack').sum():,}")
            k3.metric("Predicted Normal", f"{(result_df['traffic_category'] == 'Normal').sum():,}")
            k4.metric("Avg Confidence", f"{result_df['confidence'].mean():.2%}")

            c1, c2 = st.columns(2)
            with c1:
                st.plotly_chart(
                    plot_class_counts(result_df["predicted_attack_type"], "Uploaded CSV: Predicted Class Distribution"),
                    use_container_width=True,
                )
            with c2:
                st.plotly_chart(plot_confidence_hist(result_df["confidence"]), use_container_width=True)

            st.subheader("Filterable Prediction Results")
            selected_cls = st.multiselect(
                "Filter by Predicted Class",
                options=sorted(result_df["predicted_attack_type"].unique()),
                default=sorted(result_df["predicted_attack_type"].unique()),
            )
            filtered = result_df[result_df["predicted_attack_type"].isin(selected_cls)]
            st.dataframe(filtered[["predicted_attack_type", "confidence", "traffic_category"] + meta["input_features"][:8]].head(500), use_container_width=True)

            csv_bytes = filtered.to_csv(index=False).encode("utf-8")
            st.download_button(
                "Download Predictions CSV",
                data=csv_bytes,
                file_name="nexus_ids_batch_predictions.csv",
                mime="text/csv",
            )
        except Exception as exc:
            st.error(f"Could not process CSV: {exc}")
