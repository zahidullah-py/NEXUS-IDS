# NEXUS IDS — Intelligent Network Intrusion Detection & Threat Intelligence System

**Project Title:** Design and Development of an Explainable Machine Learning-Based Network Intrusion Detection System for IoT Networks

## Overview
NEXUS IDS is a supervised machine learning-based network intrusion detection prototype built on the **RT-IoT2022** dataset (UCI Machine Learning Repository). It classifies network traffic records into normal activity and recognized cyberattack categories (`Attack_type`), providing explainable AI (XAI) insights, batch investigation, and security analyst-oriented reporting.

## Dataset (Verified)
- **Source:** UCI Machine Learning Repository — [RT-IoT2022 (ID: 942)](https://archive.ics.uci.edu/dataset/942/rt-iot2022)
- **Raw File:** `data/raw/RT_IoT2022_raw.csv` (preserved unmodified)
- **Records:** 123,117 rows
- **Columns:** 85 total (84 input features + `Attack_type` target; 82 numeric, 2 categorical: `proto`, `service`)
- **Target Classes:** 12 classes (severely imbalanced: `DOS_SYN_Hping` 76.89% down to `NMAP_FIN_SCAN` 0.02%)
- **Missing Values:** 0

## Project Structure
- `notebooks/` — Google Colab-compatible Jupyter notebook (`NEXUS_IDS_Complete_Analysis.ipynb`)
- `data/` — Raw and processed datasets (`raw/`, `processed/`)
- `src/` — Modular Python source code (data loading, validation, EDA, preprocessing, training, evaluation, explainability, prediction)
- `models/` — Saved scikit-learn pipeline (`model.pkl`) and metadata (`model_metadata.json`)
- `app/` — Streamlit cybersecurity analytics application (`app.py`, `components/`, `pages/`)
- `reports/` — Generated figures and final academic report (`final_report.pdf`)
- `tests/` — Unit and integration tests (`pytest`)

## Setup
```bash
pip install -r requirements.txt
```
