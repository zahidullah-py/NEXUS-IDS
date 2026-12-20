# NEXUS IDS — System Architecture

## 1. High-Level Data & ML Pipeline
```mermaid
flowchart LR
    A["Raw RT-IoT2022 CSV (123,117 x 85)"] --> B["Data Cleaning (Drop id, constant, conflicts, dups)"]
    B --> C["Cleaned Data (117,909 x 82)"]
    C --> D["Stratified 80/20 Split (random_state=42)"]
    D --> E["X_train (94,327) -> ColumnTransformer + Tuned RF"]
    D --> F["X_test (23,582) -> Final Evaluation"]
    E --> G["models/model.pkl (4.57 MB) + model_metadata.json"]
```

## 2. Streamlit Application & Inference Flow
```mermaid
flowchart TD
    U["Security Analyst / User"] --> UI["Streamlit UI (app/app.py)"]
    UI --> P1["1_Traffic_Analysis (82-Feature Form)"]
    UI --> P3["3_Batch_Investigation (CSV Upload <= 25 MB)"]
    P1 --> V["src/prediction.py: validate_input()"]
    P3 --> V
    V --> M["models/model.pkl (Pipeline.predict & predict_proba)"]
    M --> P2["2_Intrusion_Detection (Class + 12-Class Probs)"]
    M --> P3A["Phase 11 Analytics + Downloadable CSV"]
    M --> P4["4_Explainable_AI (Global + Individual)"]
```
