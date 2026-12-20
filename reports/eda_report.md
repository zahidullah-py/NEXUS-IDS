# NEXUS IDS — Exploratory Data Analysis (EDA) Report

**Dataset:** RT-IoT2022 (`data/raw/RT_IoT2022_raw.csv`, unmodified)  
**Script:** `src/eda.py`  
**Visualizations:** Saved in `reports/figures/`

---

## 1. Dataset Overview
- **Dimensions:** 123,117 rows × 85 columns (84 input features + 1 target `Attack_type`)
- **Data Types:** `float64` (47), `int64` (35), `str` (3: `proto`, `service`, `Attack_type`)
- **Feature Breakdown:** 82 numerical input features, 2 categorical input features (`proto`, `service`)
- **Missing Values:** 0 across all 85 columns
- **Constant Feature:** `bwd_URG_flag_count` has only 1 unique value across all 123,117 rows.

## 2. Target Distribution (`Attack_type`)
There are **12 classes** with severe class imbalance:
- **Dominant Class:** `DOS_SYN_Hping` — 94,659 records (**76.89%**)
- **Rarest Classes:** `Metasploit_Brute_Force_SSH` — 37 records (**0.03%**), `NMAP_FIN_SCAN` — 28 records (**0.02%**)
- **Implication:** Accuracy alone is misleading (a majority-class baseline achieves 76.89% accuracy). Evaluation must prioritize **Macro-F1**, **Weighted-F1**, and **per-class recall**, using **stratified splitting**.

*(See `01_target_distribution_log.png` and `02_target_distribution_pct.png`)*

## 3. Categorical Feature Analysis (`proto`, `service`)
- `proto` has 3 unique values (`tcp`, `udp`, `icmp`).
- `proto` strongly aligns with specific attack types (e.g., `DOS_SYN_Hping` and `NMAP_TCP_scan` are TCP-based, while `NMAP_UDP_SCAN` is UDP-based).
- `service` captures application-layer protocols (e.g., `mqtt`, `http`, `dns`, `-` for none), which also correlate with specific IoT traffic and attack patterns.

*(See `03_categorical_proto_service.png` and `04_proto_vs_attack_heatmap.png`)*

## 4. Numerical Feature Analysis & Redundancy
- Network traffic features (`flow_duration`, `fwd_pkts_tot`, `flow_pkts_per_sec`, `fwd_pkts_payload.tot`) are heavily right-skewed, spanning several orders of magnitude.
- **52 feature pairs** have absolute Pearson correlation `>= 0.95`, including:
  - `fwd_pkts_per_sec` ↔ `bwd_pkts_per_sec` (1.0000)
  - `flow_duration` ↔ `flow_iat.tot` (1.0000)
  - `bwd_bulk_bytes` ↔ `bwd_bulk_packets` (0.9998)
  - `flow_duration` ↔ `fwd_iat.tot` (0.9997)

*(See `05_numerical_histograms.png`, `06_flow_duration_boxplot.png`, `07_correlation_heatmap.png`)*

## 5. Duplicate Investigation
- **All 85 columns (with `id`):** 0 exact duplicates.
- **Excluding `id` (84 columns):** **5,195** extra duplicate rows (4,959 unique groups; 10,154 total records).
- **Features only (83 columns, excluding `id` & `Attack_type`):** **5,202** extra duplicate rows (4,956 unique groups; 10,158 total records).
- **Label Conflicts:** **6** feature-only duplicate groups have conflicting `Attack_type` labels (identical network features appearing under different attack/traffic labels).
- **Leakage Risk:** If duplicate rows are split across train and test sets during random 80/20 splitting, test performance can be slightly inflated. We will document this and handle duplicates carefully in Phase 4.

## 6. `id` Column Investigation (Target/Identifier Leakage)
For **all 12 classes**, `id` ranges from `0` to `count - 1` within each `Attack_type` (`matches_0_to_count_minus_1 == True` for 12/12 classes). Keeping `id` would allow a model to memorize per-class index ranges rather than learning network behavior. `id` **must be dropped** in Phase 4.

## 7. Major EDA Observations & Recommendations for Phase 4
1. **Severe Class Imbalance:** 76.89% `DOS_SYN_Hping` vs. 0.02% `NMAP_FIN_SCAN` requires stratified splitting and Macro-F1 evaluation.
2. **Per-Class `id` Leakage:** `id` must be removed before modeling.
3. **High Feature Redundancy & Constant Column:** `bwd_URG_flag_count` (constant) and 52 highly correlated pairs (`>= 0.95`) should be addressed in preprocessing/feature selection.
4. **Duplicate Flows:** 5,195 duplicate rows (excluding `id`) and 6 conflicting-label groups should be documented and handled cleanly in Phase 4.
