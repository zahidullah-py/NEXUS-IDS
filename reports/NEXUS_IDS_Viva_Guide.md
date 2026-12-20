# NEXUS IDS — Academic Viva Preparation Guide (40+ Questions)

## A. Project Fundamentals
1. **What is NEXUS IDS?** An explainable ML-based Network Intrusion Detection prototype for IoT traffic built on RT-IoT2022.
2. **What problem does it solve?** It classifies network flow records into normal IoT activity or 9 cyberattack categories to assist security analysts.
3. **Why did you choose this project?** IoT networks are growing rapidly and face automated attacks; ML helps detect patterns beyond static signatures.
4. **What is an Intrusion Detection System (IDS)?** A system that monitors/analyzes traffic to detect suspicious or malicious activity.
5. **What is the difference between IDS and IPS?** IDS *detects and alerts*; IPS (Intrusion Prevention System) *actively blocks* traffic. NEXUS IDS is a decision-support IDS prototype, not an IPS.

## B. Dataset (RT-IoT2022)
6. **What is RT-IoT2022?** A real-time IoT network traffic dataset from the UCI ML Repository containing 123,117 flow records and 85 columns.
7. **Why was this dataset selected?** It meets all university requirements (>1,000 rows, >8 features, tabular CSV, multiclass) and represents realistic IoT attacks.
8. **What is the target column?** `Attack_type` (12 classes: 3 normal IoT device classes, 9 attack classes).
9. **What is a feature?** An input column describing a network flow (e.g., `flow_duration`, `proto`, `id.resp_p`).
10. **What is a label?** The ground-truth class in `Attack_type`.
11. **What is class imbalance?** When one class dominates (`DOS_SYN_Hping` = 76.89%) while others are rare (`NMAP_FIN_SCAN` = 0.02%).
12. **Why was `id` excluded?** `id` was numbered `0 .. count-1` inside each class, which would leak the target label.
13. **How were duplicates handled?** We excluded 6 conflicting-label groups (128 rows) and removed 5,080 exact duplicates, leaving 117,909 clean rows.

## C. Machine Learning
14. **What is supervised learning?** Training a model on labeled input-output pairs (`X`, `y`).
15. **What is multiclass classification?** Predicting one class out of more than two possible classes (12 classes here).
16. **What is a Decision Tree?** A model that splits data using if-else rules on feature thresholds.
17. **What is Random Forest?** An ensemble of many Decision Trees trained on bootstrap samples and random feature subsets, voting together.
18. **What is Extra Trees?** Similar to Random Forest, but chooses split thresholds randomly instead of searching for the best threshold.
19. **What is `DummyClassifier`?** A simple baseline that predicts the most frequent class; used to prove our ML models actually learn.
20. **What is a training set?** The 80% split (`94,327` rows) used to fit preprocessing and train models.
21. **What is a test set?** The untouched 20% split (`23,582` rows) used once for final evaluation.
22. **What is cross-validation?** Splitting training data into `k` folds to evaluate generalization without touching the test set.
23. **What is `StratifiedKFold`?** Cross-validation that preserves class proportions in every fold—critical for rare classes.
24. **What is `RandomizedSearchCV`?** Randomly sampling hyperparameter combinations and evaluating them with CV.
25. **What is hyperparameter tuning?** Finding the best model settings (e.g., `n_estimators=300`, `max_features=0.3`) before training.
26. **What is data leakage?** When test-set or target information accidentally leaks into training (e.g., fitting a scaler on the full dataset).
27. **What is overfitting?** When a model memorizes training data (100% train score) but performs poorly on unseen data.

## D. Evaluation
28. **What is accuracy?** Total correct predictions divided by total predictions (`0.9989` on test).
29. **What is precision?** Of all records predicted as class C, how many actually belong to class C.
30. **What is recall?** Of all actual records of class C, how many the model correctly found.
31. **What is F1-score?** The harmonic mean of precision and recall.
32. **What is Macro-F1?** The unweighted average of F1 across all 12 classes—treats rare classes equally (`0.9834` on test).
33. **What is Weighted-F1?** F1 averaged by class support (`0.9989` on test).
34. **Why can accuracy be misleading?** `DummyClassifier` gets 76.41% accuracy by guessing `DOS_SYN_Hping` every time, but gets `0.0722` Macro-F1.
35. **What is a confusion matrix?** A table comparing true labels vs. predicted labels for every class.

## E. Preprocessing & Explainability
36. **What is a `Pipeline`?** A scikit-learn object chaining preprocessing and the classifier so transformations are applied consistently.
37. **What is `ColumnTransformer`?** Applies different preprocessing to numeric columns (imputation + `StandardScaler`) and categorical columns (`OneHotEncoder`).
38. **What is imputation?** Filling missing values (median for numeric, most-frequent for categorical).
39. **What is `StandardScaler`?** Standardizes numeric features to zero mean and unit variance.
40. **What is `OneHotEncoder`?** Converts categories (`proto`, `service`) into binary indicator columns.
41. **What is feature importance?** Measures how much each feature contributes to tree splits (Gini importance) or Macro-F1 (permutation importance).
42. **Why does feature importance not prove causation?** It shows statistical association used by the model, not cause-and-effect.

## F. Application & Practical Questions
43. **Why use Streamlit?** It lets us build an interactive, multi-page Python web dashboard rapidly.
44. **What is Joblib?** A library for saving/loading large NumPy-backed scikit-learn pipelines (`models/model.pkl`, 4.57 MB).
45. **Why save the complete pipeline?** So raw 82-feature inputs are automatically imputed, scaled, and encoded identically to training.
46. **How does the app validate CSV input?** `validate_input()` in `src/prediction.py` checks for empty files, missing required columns, and non-numeric values.
47. **Does the app perform live packet monitoring?** No, it analyzes historical RT-IoT2022 records and user-uploaded CSVs.
