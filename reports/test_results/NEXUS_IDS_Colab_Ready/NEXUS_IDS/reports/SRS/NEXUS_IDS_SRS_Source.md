# Software Requirements Specification (SRS)
## NEXUS IDS — Intelligent Network Intrusion Detection & Threat Intelligence System

**Version:** 1.0  
**Date:** December 18, 2026  
**Prepared By:** [Student Name] ([Student ID])  
**Submitted To:** [Instructor Name], [Department / Institution]  
**Course:** Artificial Intelligence — 4th Semester Project  

---

## 1. Introduction

### 1.1 Purpose
This Software Requirements Specification (SRS) defines the functional, non-functional, data, and interface requirements for **NEXUS IDS** (*Design and Development of an Explainable Machine Learning-Based Network Intrusion Detection System for IoT Networks*). It serves as the authoritative technical reference for developers, evaluators, and academic reviewers.

### 1.2 Scope
NEXUS IDS is a supervised machine learning-based **decision-support prototype** built on the **RT-IoT2022** dataset from the UCI Machine Learning Repository (ID: 942). It classifies historical network flow records into normal IoT activity (`MQTT_Publish`, `Thing_Speak`, `Wipro_bulb`) and 9 recognized cyberattack categories (`ARP_poisioning`, `DDOS_Slowloris`, `DOS_SYN_Hping`, `Metasploit_Brute_Force_SSH`, `NMAP_FIN_SCAN`, `NMAP_OS_DETECTION`, `NMAP_TCP_scan`, `NMAP_UDP_SCAN`, `NMAP_XMAS_TREE_SCAN`).

**Explicit Scope Boundaries (Implemented vs. Out-of-Scope):**
- **Implemented:** Offline data cleaning and preprocessing, 5-fold cross-validation, Tuned Random Forest classification (`n_estimators=300`, `class_weight='balanced_subsample'`), 82-feature single-record inference, batch CSV investigation (up to 25 MB), global/local Explainable AI (XAI), and a 7-page Streamlit Midnight Cyber SOC web application.
- **Not Implemented (Out-of-Scope):** Live network packet capture (e.g., PCAP sniffing), real-time inline traffic monitoring, automatic firewall blocking/prevention, relational database persistence, and user authentication/RBAC.

### 1.3 Definitions, Acronyms, and Abbreviations
- **IDS:** Intrusion Detection System
- **IoT:** Internet of Things
- **RF:** Random Forest
- **XAI:** Explainable Artificial Intelligence
- **SOC:** Security Operations Center
- **CV:** Cross-Validation
- **SRS:** Software Requirements Specification

### 1.4 References
1. UCI Machine Learning Repository — RT-IoT2022 Dataset (ID: 942): `https://archive.ics.uci.edu/dataset/942/rt-iot2022`
2. Project Source Code & Metadata: `NEXUS_IDS/models/model_metadata.json`, `NEXUS_IDS/src/`, `NEXUS_IDS/app/`
3. IEEE Std 830-1998 / ISO/IEC/IEEE 29148:2018 — Software Requirements Specifications

---

## 2. Overall Description

### 2.1 Product Perspective
NEXUS IDS operates as a standalone Python/Streamlit web application backed by a serialized scikit-learn `Pipeline` (`models/model.pkl`) and JSON metadata (`models/model_metadata.json`).

![Figure 1: System Context Diagram](NEXUS_IDS_SRS_Diagrams/01_system_context_diagram.png)

### 2.2 Product Functions
1. **Threat Intelligence Overview (`app/app.py`):** Displays model status, 12 target classes, 82 input features, test Macro-F1 (`0.9834`), and historical class distribution.
2. **Single-Record Traffic Analysis (`1_Traffic_Analysis.py` & `2_Intrusion_Detection.py`):** Provides an 82-feature manual input form, validates schema/types, and displays the predicted `Attack_type` with a 12-class probability breakdown.
3. **Batch Investigation (`3_Batch_Investigation.py`):** Accepts CSV uploads up to 25 MB, runs bulk inference, visualizes class counts and confidence histograms, and exports results as CSV.
4. **Explainable AI (`4_Explainable_AI.py`):** Presents global Random Forest feature importances, permutation importance, and individual prediction explanations.
5. **Model Performance & Dataset Insights (`5_Model_Performance.py`, `6_Dataset_Insights.py`, `7_About_Project.py`):** Displays verified 5-fold CV (`0.9718` Macro-F1) and holdout test metrics (`0.9989` Accuracy), EDA visualizations, and academic scope/limitations.

![Figure 2: End-to-End ML Pipeline Architecture](NEXUS_IDS_SRS_Diagrams/02_ml_pipeline_architecture.png)

### 2.3 User Characteristics
- **Security Analyst (Primary User):** Uses the Streamlit UI to inspect single flows, upload batch CSVs, and review XAI explanations.
- **ML Engineer / Developer:** Runs `src/train.py`, `src/tune.py`, `src/evaluation.py`, and `pytest` to maintain and verify the pipeline.

### 2.4 Constraints and Assumptions
- **Constraints:** Input CSVs are limited to 25 MB in Batch Investigation; predictions are stateless (stored only in `st.session_state`); no database or authentication is implemented.
- **Assumptions:** Input data conforms to the 82-feature RT-IoT2022 schema; Python 3.13+ and dependencies in `requirements.txt` are installed.

---

## 3. System Architecture & Use Cases

### 3.1 Application Architecture
![Figure 3: Streamlit Multi-Page Application Architecture](NEXUS_IDS_SRS_Diagrams/03_streamlit_app_architecture.png)

### 3.2 Use Case Model
![Figure 4: NEXUS IDS Use Case Diagram](NEXUS_IDS_SRS_Diagrams/04_use_case_diagram.png)

### 3.3 Prediction Sequence
![Figure 5: Sequence Diagram — Single/Batch Intrusion Detection](NEXUS_IDS_SRS_Diagrams/05_sequence_diagram_prediction.png)

---

## 4. Specific Requirements

### 4.1 Functional Requirements

| ID | Requirement | Priority | Status |
| :--- | :--- | :--- | :--- |
| **FR-01** | The system shall load `models/model.pkl` and `models/model_metadata.json` on startup and display model readiness on the Overview dashboard. | High | Implemented |
| **FR-02** | The system shall clean raw RT-IoT2022 data by dropping `id` and `bwd_URG_flag_count`, removing 6 conflict groups (128 rows) and 5,080 exact duplicates, yielding 117,909 rows and 82 features. | High | Implemented |
| **FR-03** | The system shall validate all 82 required input features (80 numeric, 2 categorical: `proto`, `service`) via `src/prediction.py:validate_input()`, raising `ValueError` on empty input, missing columns, or non-numeric values. | High | Implemented |
| **FR-04** | The system shall handle missing values (`SimpleImputer`) and unseen categorical values (`OneHotEncoder(handle_unknown='ignore')`) gracefully during inference. | High | Implemented |
| **FR-05** | The system shall provide an 82-feature manual input form (`1_Traffic_Analysis.py`) with median/default reset capability. | Medium | Implemented |
| **FR-06** | The system shall classify single network flow records into one of 12 `Attack_type` classes and display the 12-class probability distribution (`2_Intrusion_Detection.py`). | High | Implemented |
| **FR-07** | The system shall distinguish normal IoT traffic (`MQTT_Publish`, `Thing_Speak`, `Wipro_bulb`) from the 9 attack classes. | High | Implemented |
| **FR-08** | The system shall accept batch CSV uploads (≤ 25 MB) in `3_Batch_Investigation.py`, perform bulk prediction, display class counts and confidence histograms, and allow CSV download. | High | Implemented |
| **FR-09** | The system shall provide global feature importance, permutation importance, and individual prediction explanations in `4_Explainable_AI.py`. | Medium | Implemented |
| **FR-10** | The system shall display verified 5-fold CV (`0.9718` Macro-F1) and holdout test metrics (`0.9989` Accuracy, `0.9834` Macro-F1) in `5_Model_Performance.py`. | Medium | Implemented |
| **FR-11** | The system shall display RT-IoT2022 EDA statistics and figures in `6_Dataset_Insights.py` and academic scope/limitations in `7_About_Project.py`. | Low | Implemented |
| **FR-12** | *Proposed Enhancement:* Integrate live packet capture (e.g., Scapy/PyShark) and SIEM/database alert persistence. | Low | Proposed |

### 4.2 Non-Functional Requirements

| ID | Category | Requirement |
| :--- | :--- | :--- |
| **NFR-01** | **Accuracy** | The Tuned Random Forest model shall achieve ≥ 0.98 Macro-F1 on the 20% stratified holdout test set (verified: `0.9834` Macro-F1, `0.9989` Accuracy). |
| **NFR-02** | **Usability** | The Streamlit UI shall use a consistent Midnight Cyber SOC dark theme (`app/components/theme.py`) with clear KPI cards and analyst warnings. |
| **NFR-03** | **Reliability** | Input validation shall reject malformed or incomplete records with descriptive `ValueError` messages without crashing the application. |
| **NFR-04** | **Maintainability** | Source code shall be modularly separated into `src/` (ML pipeline) and `app/` (UI), with automated `pytest` coverage (`tests/test_pipeline.py`, `tests/test_predictions.py`). |
| **NFR-05** | **Portability** | The system shall run on Python 3.13+ with dependencies defined in `requirements.txt` and support Google Colab execution (`notebooks/NEXUS_IDS_Google_Colab.ipynb`). |

---

## 5. Data Requirements & 82-Feature Schema

The model expects **82 input features** in the exact order defined in `models/model_metadata.json` (80 numeric features, 2 categorical features: `proto`, `service`):

1. `id.orig_p` (numeric) | 2. `id.resp_p` (numeric) | 3. `proto` (categorical) | 4. `service` (categorical) | 5. `flow_duration` (numeric) | 6. `fwd_pkts_tot` (numeric) | 7. `bwd_pkts_tot` (numeric) | 8. `fwd_data_pkts_tot` (numeric) | 9. `bwd_data_pkts_tot` (numeric) | 10. `fwd_pkts_per_sec` (numeric) | 11. `bwd_pkts_per_sec` (numeric) | 12. `flow_pkts_per_sec` (numeric) | 13. `down_up_ratio` (numeric) | 14. `fwd_header_size_tot` (numeric) | 15. `fwd_header_size_min` (numeric) | 16. `fwd_header_size_max` (numeric) | 17. `bwd_header_size_tot` (numeric) | 18. `bwd_header_size_min` (numeric) | 19. `bwd_header_size_max` (numeric) | 20. `flow_FIN_flag_count` (numeric) | 21. `flow_SYN_flag_count` (numeric) | 22. `flow_RST_flag_count` (numeric) | 23. `fwd_PSH_flag_count` (numeric) | 24. `bwd_PSH_flag_count` (numeric) | 25. `flow_ACK_flag_count` (numeric) | 26. `fwd_URG_flag_count` (numeric) | 27. `flow_CWR_flag_count` (numeric) | 28. `flow_ECE_flag_count` (numeric) | 29. `fwd_pkts_payload.min` (numeric) | 30. `fwd_pkts_payload.max` (numeric) | 31. `fwd_pkts_payload.tot` (numeric) | 32. `fwd_pkts_payload.avg` (numeric) | 33. `fwd_pkts_payload.std` (numeric) | 34. `bwd_pkts_payload.min` (numeric) | 35. `bwd_pkts_payload.max` (numeric) | 36. `bwd_pkts_payload.tot` (numeric) | 37. `bwd_pkts_payload.avg` (numeric) | 38. `bwd_pkts_payload.std` (numeric) | 39. `flow_pkts_payload.min` (numeric) | 40. `flow_pkts_payload.max` (numeric) | 41. `flow_pkts_payload.tot` (numeric) | 42. `flow_pkts_payload.avg` (numeric) | 43. `flow_pkts_payload.std` (numeric) | 44. `fwd_iat.min` (numeric) | 45. `fwd_iat.max` (numeric) | 46. `fwd_iat.tot` (numeric) | 47. `fwd_iat.avg` (numeric) | 48. `fwd_iat.std` (numeric) | 49. `bwd_iat.min` (numeric) | 50. `bwd_iat.max` (numeric) | 51. `bwd_iat.tot` (numeric) | 52. `bwd_iat.avg` (numeric) | 53. `bwd_iat.std` (numeric) | 54. `flow_iat.min` (numeric) | 55. `flow_iat.max` (numeric) | 56. `flow_iat.tot` (numeric) | 57. `flow_iat.avg` (numeric) | 58. `flow_iat.std` (numeric) | 59. `payload_bytes_per_second` (numeric) | 60. `fwd_subflow_pkts` (numeric) | 61. `bwd_subflow_pkts` (numeric) | 62. `fwd_subflow_bytes` (numeric) | 63. `bwd_subflow_bytes` (numeric) | 64. `fwd_bulk_bytes` (numeric) | 65. `bwd_bulk_bytes` (numeric) | 66. `fwd_bulk_packets` (numeric) | 67. `bwd_bulk_packets` (numeric) | 68. `fwd_bulk_rate` (numeric) | 69. `bwd_bulk_rate` (numeric) | 70. `active.min` (numeric) | 71. `active.max` (numeric) | 72. `active.tot` (numeric) | 73. `active.avg` (numeric) | 74. `active.std` (numeric) | 75. `idle.min` (numeric) | 76. `idle.max` (numeric) | 77. `idle.tot` (numeric) | 78. `idle.avg` (numeric) | 79. `idle.std` (numeric) | 80. `fwd_init_window_size` (numeric) | 81. `bwd_init_window_size` (numeric) | 82. `fwd_last_window_size` (numeric).

---

## 6. User Interface Mockups

> **Note:** The following figures are **UI Mockups** representing the implemented Streamlit Midnight Cyber SOC interface.

![Mockup 1: Overview Dashboard](NEXUS_IDS_SRS_Screenshots/01_mockup_overview_dashboard.png)

![Mockup 2: Traffic Analysis & Intrusion Detection](NEXUS_IDS_SRS_Screenshots/02_mockup_traffic_analysis_and_detection.png)

![Mockup 3: Batch Investigation & Explainable AI](NEXUS_IDS_SRS_Screenshots/03_mockup_batch_investigation_xai.png)

---

## 7. Verification & Test Evidence

Automated verification was executed via `python -m pytest -v` on the uploaded project:
- **Result:** **8 passed in 13.19s** (0 failed, 0 skipped).
- `tests/test_pipeline.py::test_model_artifacts_exist` — **PASSED**
- `tests/test_pipeline.py::test_reload_pipeline_and_metadata` — **PASSED**
- `tests/test_predictions.py::test_single_and_batch_prediction` — **PASSED**
- `tests/test_predictions.py::test_reordered_and_extra_columns` — **PASSED**
- `tests/test_predictions.py::test_missing_required_column_raises` — **PASSED**
- `tests/test_predictions.py::test_empty_input_raises` — **PASSED**
- `tests/test_predictions.py::test_invalid_numeric_type_raises` — **PASSED**
- `tests/test_predictions.py::test_missing_values_and_unknown_category_handled` — **PASSED**
