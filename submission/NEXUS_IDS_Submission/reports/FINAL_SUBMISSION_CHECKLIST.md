# NEXUS IDS — Final Submission Checklist

- [x] UCI/Kaggle dataset with at least 1,000 rows (`RT-IoT2022`, 123,117 raw / 117,909 cleaned)
- [x] At least 8 input features (82 input features after cleaning)
- [x] CSV loaded into DataFrame `df` (`notebooks/NEXUS_IDS_Complete_Analysis.ipynb`)
- [x] EDA and at least 3 labeled plots (`reports/figures/01..07`)
- [x] Three EDA observations (`reports/eda_report.md`)
- [x] Missing values, duplicates and data types analyzed (`reports/dataset_verification.md`)
- [x] Cleaning and outlier/leakage analysis documented (`reports/data_cleaning_report.md`)
- [x] X/y separation (`src/preprocessing.py`)
- [x] 80/20 stratified split with `random_state=42` (`src/preprocessing.py`)
- [x] `ColumnTransformer` preprocessing (`src/preprocessing.py`)
- [x] No preprocessing leakage (`verify_no_leakage` = True)
- [x] `DummyClassifier` baseline (`src/train.py`)
- [x] At least 3 real ML models (Decision Tree, Random Forest, Extra Trees)
- [x] Five-fold cross-validation (`StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`)
- [x] Hyperparameter tuning with >= 2 parameters and >= 3 values each (`RandomizedSearchCV` in `src/tune.py`)
- [x] Accuracy, precision, recall and F1 metrics (`reports/hyperparameter_tuning_report.md`)
- [x] Classification report & Confusion matrix (`15_final_classification_report.png`, `16_final_confusion_matrix.png`)
- [x] Overfitting analysis (`reports/final_model_evaluation_report.md`)
- [x] Top 10 feature importance (`17_top10_feature_importance.png`, `18_permutation_importance.png`)
- [x] Complete pipeline saved with Joblib (`models/model.pkl`, 4.57 MB)
- [x] Reload and prediction test (`pytest -v`: 8/8 passed)
- [x] Streamlit application (`app/app.py` + 7 pages)
- [x] Input validation & prediction probabilities (`src/prediction.py`)
- [ ] Public Deployment URL (Pending — local Streamlit tested; manual Streamlit Community Cloud instructions provided)
- [x] 200–250 word project summary (`submission/NEXUS_IDS_Submission/PROJECT_SUMMARY.md`)
- [x] ZIP submission package (`submission/NEXUS_IDS_Submission.zip`)


## Final UI and delivery evidence (2026-12-18)

- [x] Chrome single-record UI prediction completed from a genuine RT-IoT2022 row; `MQTT_Publish`, 100.00% confidence, probability sum 1.0
- [x] Batch CSV uploaded through Streamlit and 20 records processed
- [x] Prediction CSV downloaded, reopened, and validated (20 rows; prediction, confidence, and traffic-category columns)
- [x] Ten genuine Chrome screenshots saved in `reports/screenshots/` (eight pages plus two workflows)
- [ ] Full hosted Google Colab execution (not tested to completion; CSV must be uploaded again after runtime restart)
- [ ] Public Deployment URL (Pending)
