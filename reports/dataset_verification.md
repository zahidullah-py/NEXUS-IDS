# RT-IoT2022 Dataset Verification Report

**Dataset Source:** UCI Machine Learning Repository (ID: 942) — `https://archive.ics.uci.edu/dataset/942/rt-iot2022`  
**Local Raw File:** `data/raw/RT_IoT2022_raw.csv` (43,441,554 bytes, unmodified)  
**Environment:** Python 3.13.5 (`numpy 2.5.4`, `scipy 1.18.1`, `pandas 3.1.2`, `scikit-learn 1.9.1`)

---

## 1. Shape & Schema
- **Total Rows:** 123,117
- **Total Columns:** 85 (84 input features + 1 target column `Attack_type`)
- **Data Types:**
  - `float64`: 47 columns
  - `int64`: 35 columns
  - `str` / `object`: 3 columns (`proto`, `service`, `Attack_type`)
- **Input Features by Type:**
  - Numerical: 82 columns (including `id`, `id.orig_p`, `id.resp_p`, and 79 flow/packet/IAT/window features)
  - Categorical: 2 columns (`proto`, `service`)
- **Missing Values:** 0 across all 85 columns.

## 2. Target Variable (`Attack_type`) & Class Imbalance
There are **12 classes** (3 normal/IoT device traffic classes: `Thing_Speak`, `MQTT_Publish`, `Wipro_bulb`; and 9 attack classes):

| Attack_type | Count | Percentage |
|---|---:|---:|
| `DOS_SYN_Hping` | 94,659 | 76.8854% |
| `Thing_Speak` | 8,108 | 6.5856% |
| `ARP_poisioning` | 7,750 | 6.2948% |
| `MQTT_Publish` | 4,146 | 3.3675% |
| `NMAP_UDP_SCAN` | 2,590 | 2.1037% |
| `NMAP_XMAS_TREE_SCAN` | 2,010 | 1.6326% |
| `NMAP_OS_DETECTION` | 2,000 | 1.6245% |
| `NMAP_TCP_scan` | 1,002 | 0.8139% |
| `DDOS_Slowloris` | 534 | 0.4337% |
| `Wipro_bulb` | 253 | 0.2055% |
| `Metasploit_Brute_Force_SSH` | 37 | 0.0301% |
| `NMAP_FIN_SCAN` | 28 | 0.0227% |

**Class Imbalance Observation:** Severe class imbalance. `DOS_SYN_Hping` accounts for 76.89% of all records, whereas `Metasploit_Brute_Force_SSH` (37 rows, 0.03%) and `NMAP_FIN_SCAN` (28 rows, 0.02%) are very rare. This requires stratified splitting and Macro-F1 / per-class recall evaluation rather than relying on accuracy alone.

## 3. Duplicate & Leakage Investigation
- **Exact Duplicates (all 85 columns):** 0
- **Duplicates excluding `id` (84 columns):** 5,195 rows
- **Feature-only Duplicates excluding `id` and `Attack_type` (83 columns):** 5,202 rows
- **Critical Identifier/Target Leakage (`id` column):**
  - `id` is a per-class sequential index (`0` to `count - 1` within each `Attack_type`). For example, `ARP_poisioning` has `id` 0..7749, `DDOS_Slowloris` has `0..533`, and `DOS_SYN_Hping` has `0..94658`.
  - Keeping `id` would cause severe target leakage because the model could infer the class from the `id` range rather than network traffic behavior. `id` must be dropped during Phase 4 (Data Cleaning & Preprocessing).
- **Port Columns (`id.orig_p`, `id.resp_p`):** Should be monitored during EDA/feature engineering, as specific destination ports (e.g., SSH port 22, MQTT port 1883) are legitimate network features but can also act as strong shortcuts if not understood.

## 4. University Requirements Check
- **UCI/Kaggle Repository:** Yes (UCI ID 942)
- **Minimum 1,000 records:** Yes (123,117 records)
- **Minimum 8 input features:** Yes (84 input features; 83 after dropping `id`)
- **Tabular CSV:** Yes
- **Supervised Classification:** Yes (12-class multiclass classification)
- **No prohibited datasets:** Yes (RT-IoT2022 is an approved IoT cybersecurity dataset)
