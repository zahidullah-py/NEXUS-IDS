# NEXUS IDS — Batch Test CSV Report

**Output File:** `submission/test_data/nexus_ids_batch_test.csv`  
**Source Dataset:** `data/raw/RT_IoT2022_raw.csv` (unmodified)  
**Shape:** `20 rows × 82 input columns` (`id`, `bwd_URG_flag_count`, and `Attack_type` excluded)

---

## Validation Results
- **Schema Match:** Exact match with `models/model_metadata.json["input_features"]` (82 unique columns, 0 duplicates).
- **Batch Prediction (`predict_records`):** Passed cleanly on all 20 rows.
- **Predicted Class Distribution:** `ARP_poisioning` (4), `MQTT_Publish` (2), `Thing_Speak` (2), `Wipro_bulb` (2), `DOS_SYN_Hping` (2), `NMAP_OS_DETECTION` (2), `NMAP_TCP_scan` (2), `NMAP_UDP_SCAN` (1), `DDOS_Slowloris` (1), `Metasploit_Brute_Force_SSH` (1), `NMAP_FIN_SCAN` (1).
- **Average Confidence:** `0.8443`
