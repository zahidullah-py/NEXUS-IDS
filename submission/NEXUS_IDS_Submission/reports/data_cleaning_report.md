# NEXUS IDS — Data Cleaning & Preprocessing Report

**Raw Dataset:** `data/raw/RT_IoT2022_raw.csv` (123,117 rows × 85 columns, preserved unmodified)  
**Module:** `src/preprocessing.py`

---

## 1. Duplicate-Handling Impact Analysis
We compared three policies:
- **Policy A (Keep all records):** 123,117 rows. Risk: 5,195 exact feature+label duplicates can cross the train/test split and inflate test metrics.
- **Policy B (Drop exact feature+label duplicates, keep first):** 117,922 rows (removes 5,195 rows).
- **Policy C (Recommended — Drop exact duplicates + exclude 6 conflicting-label feature groups):** **117,909 rows** (removes 128 conflicting-label rows + 5,080 exact duplicate rows = 5,208 total removed).

### Impact on Minority Classes (Policy A → Policy C)
- `NMAP_FIN_SCAN`: 28 → **28** (unchanged; 22 in 80% train, 6 in 20% test)
- `Metasploit_Brute_Force_SSH`: 37 → **35** (28 in 80% train, 7 in 20% test)
- `Wipro_bulb`: 253 → **219**
- `DDOS_Slowloris`: 534 → **532**

All 12 classes remain intact and **5-fold stratified CV on the training set is feasible** (minimum 22 training samples for `NMAP_FIN_SCAN` → 4–5 samples per fold).

## 2. Leakage & Uninformative Feature Removal
- **`id` (dropped):** Encodes per-class sequential numbering (`0 .. count - 1`). Removing it prevents target leakage.
- **`bwd_URG_flag_count` (dropped):** Constant column (1 unique value across all rows).
- **Correlated features:** Retained for now; tree-based models handle collinearity well, and we will evaluate feature importance in Phase 5/8.

## 3. Preprocessing Pipeline (`ColumnTransformer`)
- **Split:** 80% training (`94,327` rows) / 20% testing (`23,582` rows), `random_state=42`, `stratify=y`.
- **Numeric features (80):** `SimpleImputer(strategy="median")` → `StandardScaler()`
- **Categorical features (2: `proto`, `service`):** `SimpleImputer(strategy="most_frequent")` → `OneHotEncoder(handle_unknown="ignore")`
- **Transformed feature count:** **92** features.
- **Leakage Check:** `leakage_free = True` (fitted on `X_train` only; no `id`, no `bwd_URG_flag_count`, no `Attack_type` in `X`).

## 4. Class Imbalance Strategy
- We will use **class-weighted learning** (`class_weight="balanced"`) as our initial strategy rather than oversampling/SMOTE before splitting, avoiding synthetic data leakage.
