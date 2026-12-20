# NEXUS IDS — Final Model Evaluation & Explainable AI Report (Phase 8)

**Selected Model:** Tuned Random Forest Classifier (`n_estimators=300`, `max_depth=None`, `min_samples_split=2`, `min_samples_leaf=1`, `max_features=0.3`, `class_weight="balanced_subsample"`, `random_state=42`)  
**Module:** `src/explainability.py`  
**Figures:** `15_final_classification_report.png`, `16_final_confusion_matrix.png`, `17_top10_feature_importance.png`, `18_permutation_importance.png`

---

## 1. Final Evaluation Summary
- **5-Fold CV Macro-F1 (Training):** `0.9718`
- **Training Macro-F1:** `1.0000`
- **Untouched 20% Test Set (`n = 23,582`):**
  - **Accuracy:** `0.9989`
  - **Macro Precision:** `0.9984`
  - **Macro Recall:** `0.9707`
  - **Macro-F1:** **`0.9834`**
  - **Weighted-F1:** `0.9989`

## 2. Overfitting & Generalization
- Training Macro-F1 is `1.0000` because unpruned trees (`max_depth=None`, `min_samples_leaf=1`) fit every training sample.
- Test Macro-F1 (`0.9834`) and CV Macro-F1 (`0.9718`) confirm strong generalization.
- **Limitation:** `NMAP_FIN_SCAN` (6 test samples, recall `0.8333`) and `Metasploit_Brute_Force_SSH` (7 test samples, recall `0.8571`) have very small sample counts, so a single misclassified flow shifts recall by ~14–17%.

## 3. Explainable AI (XAI) Findings
### Top 10 Global Random Forest Features (Gini Importance)
1. `service_mqtt` (0.0675)
2. `id.resp_p` (0.0653)
3. `fwd_URG_flag_count` (0.0614)
4. `fwd_last_window_size` (0.0565)
5. `flow_iat.min` (0.0557)
6. `fwd_header_size_min` (0.0440)
7. `bwd_pkts_per_sec` (0.0417)
8. `service_http` (0.0346)
9. `flow_FIN_flag_count` (0.0292)
10. `service_ssh` (0.0269)

### Top 10 Permutation Importance Features (Test Subsample `n = 5,000`, Macro-F1)
1. `service` (0.1969 ± 0.0049)
2. `fwd_URG_flag_count` (0.1448 ± 0.0026)
3. `flow_iat.min` (0.0596 ± 0.0047)
4. `id.orig_p` (0.0170 ± 0.0026)
5. `fwd_last_window_size` (0.0055)

## 4. Security Interpretation & Limitations
- **Why these features matter:** Application service (`service_mqtt`, `service_http`, `service_ssh`), destination port (`id.resp_p`), TCP flags (`fwd_URG_flag_count`, `flow_FIN_flag_count`), window sizes (`fwd_last_window_size`), and inter-arrival times (`flow_iat.min`) directly distinguish normal IoT telemetry from port scans (NMAP), brute-force SSH, and SYN/DDoS floods.
- **Decision-Support Limitation:** Feature importance shows statistical correlation used by the model, **not** causal proof. Predictions must be treated as analyst decision-support alerts, not confirmed security incidents.
