# NEXUS IDS — Final Project Report

**Project Title:** Design and Development of an Explainable Machine Learning-Based Network Intrusion Detection System for IoT Networks  
**Product Name:** NEXUS IDS (Intelligent Network Intrusion Detection & Threat Intelligence System)  
**Course:** BS Computer Science — Artificial Intelligence Lab Final Project  
**Dataset:** RT-IoT2022 (UCI Machine Learning Repository, ID: 942)

---

## 1. Abstract
NEXUS IDS is a supervised machine learning-based network intrusion detection prototype designed for IoT network traffic analysis. Using the RT-IoT2022 dataset (123,117 raw records; 117,909 cleaned records across 12 classes), we built a leakage-free scikit-learn pipeline combining `ColumnTransformer` preprocessing with a tuned `RandomForestClassifier`. Evaluated on an untouched 20% stratified test split (`n = 23,582`), the final model achieved **99.89% Accuracy**, **0.9834 Macro-F1**, and **0.9989 Weighted-F1**, outperforming the `DummyClassifier` baseline (76.41% Accuracy, 0.0722 Macro-F1). Explainable AI (global and permutation importance) and a modular dark-themed Streamlit dashboard provide analyst-oriented decision support.

## 2. Problem Statement & Objectives
IoT networks are vulnerable to DoS/DDoS floods, port scans, ARP poisoning, and brute-force attacks. Traditional signature-based systems struggle with evolving traffic patterns. Our objective was to build an end-to-end, reproducible, explainable ML prototype that classifies historical RT-IoT2022 flow records, compares multiple algorithms via 5-fold stratified cross-validation, and delivers an interactive Streamlit interface for single-record and CSV batch investigation.

## 3. Dataset & Exploratory Data Analysis
- **Source:** UCI ML Repository (`https://archive.ics.uci.edu/dataset/942/rt-iot2022`)
- **Raw Shape:** 123,117 rows × 85 columns (84 input features + `Attack_type` target), 0 missing values.
- **Severe Class Imbalance:** `DOS_SYN_Hping` accounts for 76.89% of records, while `NMAP_FIN_SCAN` (28 rows) and `Metasploit_Brute_Force_SSH` (37 rows) are rare.
- **`id` Leakage Discovery:** `id` was numbered `0 .. count-1` within each `Attack_type` for all 12 classes, which would cause severe target leakage if retained.

## 4. Data Cleaning & Preprocessing
- **Excluded Columns:** `id` (target leakage) and `bwd_URG_flag_count` (constant).
- **Duplicate Policy:** Excluded 6 conflicting-label feature groups (128 rows) and 5,080 exact duplicates, yielding **117,909** clean rows × **82** input features (80 numeric, 2 categorical: `proto`, `service`).
- **Pipeline:** Stratified 80/20 split (`random_state=42`; 94,327 train / 23,582 test). `ColumnTransformer` applies median imputation + `StandardScaler` to numeric features and most-frequent imputation + `OneHotEncoder(handle_unknown="ignore")` to categorical features, fitted **only** on training data.

## 5. Model Comparison & Hyperparameter Optimization
5-Fold Stratified CV on `X_train`:
- `DummyClassifier` (most frequent): Accuracy `0.7641`, Macro-F1 `0.0722`
- `DecisionTreeClassifier` (balanced): Accuracy `0.9967`, Macro-F1 `0.9434`
- `RandomForestClassifier` (default): Accuracy `0.9984`, Macro-F1 `0.9691`
- `ExtraTreesClassifier` (balanced): Accuracy `0.9983`, Macro-F1 `0.9634`

`RandomizedSearchCV` (8 configs × 5 folds = 40 fits, `scoring="f1_macro"`) selected `n_estimators=300`, `max_depth=None`, `min_samples_split=2`, `min_samples_leaf=1`, `max_features=0.3`, `class_weight="balanced_subsample"`, achieving **0.9718 CV Macro-F1**.

## 6. Final Test Evaluation & Explainable AI
On the untouched 20% test set (`n = 23,582`):
- **Accuracy:** `0.9989` | **Macro Precision:** `0.9984` | **Macro Recall:** `0.9707` | **Macro-F1:** `0.9834` | **Weighted-F1:** `0.9989`
- **Top Influential Features:** `service_mqtt`, `id.resp_p`, `fwd_URG_flag_count`, `fwd_last_window_size`, `flow_iat.min`.

## 7. Limitations & Defensive Scope
- **No Live Monitoring:** Analyzes historical RT-IoT2022 records and compatible CSVs only; does not perform live packet capture or automatic blocking.
- **Rare-Class Sample Size:** `NMAP_FIN_SCAN` (6 test samples) and `Metasploit_Brute_Force_SSH` (7 test samples) have small support, making per-class recall sensitive to single misclassifications.
- **Decision Support Only:** Predictions are model classifications for analyst review, not confirmed security incidents.

## 8. References
1. UCI Machine Learning Repository: RT-IoT2022 Dataset (`https://archive.ics.uci.edu/dataset/942/rt-iot2022`).
2. Scikit-learn Documentation (`https://scikit-learn.org/`).
3. Streamlit Documentation (`https://docs.streamlit.io/`).
