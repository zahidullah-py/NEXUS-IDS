"""Exploratory Data Analysis (EDA) module for NEXUS IDS (RT-IoT2022)."""

from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


sns.set_theme(style="whitegrid", context="notebook")


def load_raw_dataset(csv_path: str = "data/raw/RT_IoT2022_raw.csv") -> pd.DataFrame:
    """Load the unmodified RT-IoT2022 dataset into a DataFrame."""
    return pd.read_csv(csv_path)


def analyze_overview(df: pd.DataFrame) -> dict:
    """Compute dataset overview, dtypes, missing values, and unique counts."""
    cat_cols = df.select_dtypes(include=["object", "category", "str"]).columns.tolist()
    num_cols = df.select_dtypes(include=["number"]).columns.tolist()
    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "numerical_features": [c for c in num_cols if c != "Attack_type"],
        "categorical_features": [c for c in cat_cols if c != "Attack_type"],
        "missing_total": int(df.isna().sum().sum()),
        "dtype_counts": {str(k): int(v) for k, v in df.dtypes.value_counts().items()},
        "unique_counts_top10_lowest": df.nunique().sort_values().head(10).to_dict(),
    }


def analyze_target_distribution(df: pd.DataFrame, target_col: str = "Attack_type") -> pd.DataFrame:
    """Return frequency and percentage table for the target variable."""
    counts = df[target_col].value_counts()
    pct = (df[target_col].value_counts(normalize=True) * 100).round(4)
    return pd.DataFrame({"Count": counts, "Percentage": pct})


def analyze_duplicates(df: pd.DataFrame, target_col: str = "Attack_type") -> dict:
    """Investigate duplicates with/without id and check for label conflicts."""
    exact_all = int(df.duplicated().sum())
    no_id = df.drop(columns=["id"])
    dup_no_id_mask = no_id.duplicated(keep=False)
    dup_no_id_extra = int(no_id.duplicated(keep="first").sum())

    feat_cols = [c for c in no_id.columns if c != target_col]
    dup_feat_mask = no_id.duplicated(subset=feat_cols, keep=False)
    dup_feat_extra = int(no_id.duplicated(subset=feat_cols, keep="first").sum())

    # Check feature-only groups that have >1 distinct Attack_type
    grouped = no_id[dup_feat_mask].groupby(feat_cols, dropna=False)[target_col].nunique()
    conflicting_groups = int((grouped > 1).sum())
    total_dup_groups_feat = int(len(grouped))
    total_records_in_dup_feat = int(dup_feat_mask.sum())

    grouped_no_id = no_id[dup_no_id_mask].groupby(list(no_id.columns), dropna=False).size()
    total_dup_groups_no_id = int(len(grouped_no_id))
    total_records_in_dup_no_id = int(dup_no_id_mask.sum())

    return {
        "exact_all_cols": exact_all,
        "dup_excluding_id_extra_rows": dup_no_id_extra,
        "dup_excluding_id_groups": total_dup_groups_no_id,
        "dup_excluding_id_total_records": total_records_in_dup_no_id,
        "dup_features_only_extra_rows": dup_feat_extra,
        "dup_features_only_groups": total_dup_groups_feat,
        "dup_features_only_total_records": total_records_in_dup_feat,
        "conflicting_label_groups": conflicting_groups,
    }


def analyze_id_leakage(df: pd.DataFrame, target_col: str = "Attack_type") -> pd.DataFrame:
    """Show how `id` is sequentially numbered per Attack_type."""
    summary = df.groupby(target_col)["id"].agg(["count", "min", "max", "nunique"]).sort_values("count", ascending=False)
    summary["matches_0_to_count_minus_1"] = (summary["min"] == 0) & (summary["max"] == summary["count"] - 1)
    return summary


def find_high_correlations(df: pd.DataFrame, threshold: float = 0.95) -> list[tuple[str, str, float]]:
    """Find pairs of numerical features with absolute Pearson correlation >= threshold."""
    num_df = df.select_dtypes(include=["number"]).drop(columns=["id"], errors="ignore")
    # Drop constant columns before correlation
    non_const = num_df.loc[:, num_df.nunique() > 1]
    corr = non_const.corr().abs()
    upper = corr.where(np.triu(np.ones(corr.shape), k=1).astype(bool))
    pairs = []
    for col in upper.columns:
        high = upper[col][upper[col] >= threshold]
        for idx, val in high.items():
            pairs.append((idx, col, round(float(val), 4)))
    pairs.sort(key=lambda x: x[2], reverse=True)
    return pairs


def generate_figures(df: pd.DataFrame, out_dir: str = "reports/figures") -> list[str]:
    """Generate and save 7 publication-quality EDA figures."""
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    saved = []

    # 1. Target Distribution (Bar Chart - Log Scale for readability)
    target_counts = df["Attack_type"].value_counts()
    fig, ax = plt.subplots(figsize=(11, 6))
    sns.barplot(x=target_counts.values, y=target_counts.index, hue=target_counts.index, palette="viridis", legend=False, ax=ax)
    ax.set_xscale("log")
    ax.set_title("RT-IoT2022 Target Class Distribution (Log Scale)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Number of Records (Log Scale)", fontsize=11)
    ax.set_ylabel("Attack_type", fontsize=11)
    for i, v in enumerate(target_counts.values):
        ax.text(v * 1.05, i, f"{v:,}", va="center", fontsize=9)
    plt.tight_layout()
    p1 = out / "01_target_distribution_log.png"
    fig.savefig(p1, dpi=150)
    plt.close(fig)
    saved.append(str(p1))

    # 2. Normalized Target Distribution (%)
    target_pct = (df["Attack_type"].value_counts(normalize=True) * 100)
    fig, ax = plt.subplots(figsize=(11, 6))
    sns.barplot(x=target_pct.values, y=target_pct.index, hue=target_pct.index, palette="magma", legend=False, ax=ax)
    ax.set_title("RT-IoT2022 Normalized Class Distribution (%)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Percentage of Dataset (%)", fontsize=11)
    ax.set_ylabel("Attack_type", fontsize=11)
    for i, v in enumerate(target_pct.values):
        ax.text(v + 0.8, i, f"{v:.2f}%", va="center", fontsize=9)
    ax.set_xlim(0, max(target_pct.values) + 10)
    plt.tight_layout()
    p2 = out / "02_target_distribution_pct.png"
    fig.savefig(p2, dpi=150)
    plt.close(fig)
    saved.append(str(p2))

    # 3. Categorical Features: proto and service
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    proto_counts = df["proto"].value_counts()
    sns.barplot(x=proto_counts.index, y=proto_counts.values, hue=proto_counts.index, palette="crest", legend=False, ax=axes[0])
    axes[0].set_title("Protocol (proto) Distribution", fontsize=13, fontweight="bold")
    axes[0].set_xlabel("Protocol")
    axes[0].set_ylabel("Record Count")

    svc_counts = df["service"].value_counts()
    sns.barplot(x=svc_counts.values, y=svc_counts.index, hue=svc_counts.index, palette="flare", legend=False, ax=axes[1])
    axes[1].set_title("Service Distribution", fontsize=13, fontweight="bold")
    axes[1].set_xlabel("Record Count")
    axes[1].set_ylabel("Service")
    plt.tight_layout()
    p3 = out / "03_categorical_proto_service.png"
    fig.savefig(p3, dpi=150)
    plt.close(fig)
    saved.append(str(p3))

    # 4. Categorical vs Target Heatmap (proto vs Attack_type)
    ct_proto = pd.crosstab(df["Attack_type"], df["proto"], normalize="index") * 100
    fig, ax = plt.subplots(figsize=(9, 6))
    sns.heatmap(ct_proto, annot=True, fmt=".1f", cmap="YlGnBu", ax=ax)
    ax.set_title("Protocol Share (%) per Attack_type", fontsize=13, fontweight="bold")
    ax.set_xlabel("Protocol (proto)")
    ax.set_ylabel("Attack_type")
    plt.tight_layout()
    p4 = out / "04_proto_vs_attack_heatmap.png"
    fig.savefig(p4, dpi=150)
    plt.close(fig)
    saved.append(str(p4))

    # 5. Selected Numerical Feature Histograms (log1p for skewed network traffic)
    selected_num = ["flow_duration", "fwd_pkts_tot", "bwd_pkts_tot", "flow_pkts_per_sec", "fwd_pkts_payload.tot", "id.resp_p"]
    fig, axes = plt.subplots(2, 3, figsize=(15, 8))
    for ax, col in zip(axes.flat, selected_num):
        vals = np.log1p(df[col].clip(lower=0))
        sns.histplot(vals, bins=40, kde=False, color="#2b6cb0", ax=ax)
        ax.set_title(f"log1p({col})", fontsize=11, fontweight="bold")
        ax.set_xlabel(f"log1p({col})")
        ax.set_ylabel("Count")
    plt.suptitle("Distributions of Selected Network Traffic Features (log1p Scale)", fontsize=14, fontweight="bold", y=1.02)
    plt.tight_layout()
    p5 = out / "05_numerical_histograms.png"
    fig.savefig(p5, dpi=150, bbox_inches="tight")
    plt.close(fig)
    saved.append(str(p5))

    # 6. Boxplot of flow_duration (log1p) across top 6 Attack_type classes
    top6 = df["Attack_type"].value_counts().head(6).index
    sub = df[df["Attack_type"].isin(top6)].copy()
    sub["log_flow_duration"] = np.log1p(sub["flow_duration"].clip(lower=0))
    fig, ax = plt.subplots(figsize=(11, 6))
    sns.boxplot(data=sub, x="log_flow_duration", y="Attack_type", hue="Attack_type", palette="Set2", legend=False, ax=ax)
    ax.set_title("Flow Duration (log1p) Across Top 6 Traffic Classes", fontsize=13, fontweight="bold")
    ax.set_xlabel("log1p(flow_duration)")
    ax.set_ylabel("Attack_type")
    plt.tight_layout()
    p6 = out / "06_flow_duration_boxplot.png"
    fig.savefig(p6, dpi=150)
    plt.close(fig)
    saved.append(str(p6))

    # 7. Correlation Heatmap of 12 Key Numerical Features
    corr_cols = [
        "id.orig_p", "id.resp_p", "flow_duration", "fwd_pkts_tot", "bwd_pkts_tot",
        "flow_pkts_per_sec", "fwd_header_size_tot", "bwd_header_size_tot",
        "flow_SYN_flag_count", "flow_ACK_flag_count", "fwd_pkts_payload.tot", "bwd_pkts_payload.tot"
    ]
    corr_mat = df[corr_cols].corr()
    fig, ax = plt.subplots(figsize=(11, 9))
    sns.heatmap(corr_mat, annot=True, fmt=".2f", cmap="coolwarm", center=0, square=True, ax=ax)
    ax.set_title("Correlation Heatmap of 12 Selected Network Features", fontsize=13, fontweight="bold")
    plt.tight_layout()
    p7 = out / "07_correlation_heatmap.png"
    fig.savefig(p7, dpi=150)
    plt.close(fig)
    saved.append(str(p7))

    return saved


def run_eda() -> dict:
    """Execute full Phase 3 EDA and return structured results."""
    df = load_raw_dataset()
    overview = analyze_overview(df)
    target_dist = analyze_target_distribution(df)
    duplicates = analyze_duplicates(df)
    id_leakage = analyze_id_leakage(df)
    high_corr = find_high_correlations(df, threshold=0.95)
    figures = generate_figures(df)

    print("=== OVERVIEW ===")
    print(json.dumps(overview, indent=2))
    print("\n=== TARGET DISTRIBUTION ===")
    print(target_dist.to_string())
    print("\n=== DUPLICATE INVESTIGATION ===")
    print(json.dumps(duplicates, indent=2))
    print("\n=== ID COLUMN PER-CLASS CHECK ===")
    print(id_leakage.to_string())
    print(f"\n=== HIGH CORRELATION PAIRS (>=0.95): {len(high_corr)} pairs ===")
    for a, b, r in high_corr[:15]:
        print(f"  {a} <-> {b}: {r}")
    print("\n=== FIGURES SAVED ===")
    for f in figures:
        print(" ", f)

    return {
        "overview": overview,
        "duplicates": duplicates,
        "high_corr_count": len(high_corr),
        "figures": figures,
    }


if __name__ == "__main__":
    run_eda()
