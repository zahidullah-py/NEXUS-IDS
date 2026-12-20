# NEXUS IDS Execution and Test Report

## Scope inspected

Active workspace: `F:\Desktop Earlier 4th Semester\4th Semester Subject\Artificial Intelligence\Ai project`.

Inspected the project README, requirements, Python source modules, Streamlit page modules, existing and Colab notebooks, model metadata, prediction/preprocessing pipeline, test modules, and dataset/setup reports. The workspace has an existing `.venv` and is not a Git checkout (`git status` reported that the directory is not a repository).

## Dataset and model verification

- Dataset: RT-IoT2022; target column: `Attack_type`.
- Metadata describes 123,117 original records and 84 input fields before the target.
- Excluded fields: `id` and constant `bwd_URG_flag_count`.
- Saved model metadata and `pipe.feature_names_in_` agree on the same 82 feature names in the same order. The metadata identifies 80 numeric and two categorical fields.
- Loaded `models/model.pkl` and metadata without retraining or writing to either artifact.
- Predicted five real dataset rows. Returned probabilities summed to 1.0 for all five rows.
- Existing test suite includes valid prediction, batch behavior, reordered and extra columns, missing and empty inputs, invalid numeric values, imputation, and unseen categorical values.

## Environment

- Windows Python: 3.13.5.
- Existing project virtual environment: `.venv` (Python 3.13.5); reused, not recreated.
- Installed dependencies were available for pandas, NumPy, scikit-learn, Matplotlib, Seaborn, Plotly, Joblib, Streamlit, and Pytest.
- Requirements were not changed.

## Checks performed

- `python -m pytest tests/ -v`: **8 passed** in 20.53 seconds.
- Python AST syntax parsing: **18** Python files under `src/` and `app/` parsed successfully.
- Notebook JSON and code-cell syntax parsing: **21 cells**; code cells parsed successfully after removing the Colab `%pip` magic.
- Model schema order/count: **82 features**, exact agreement between model and metadata.
- Real-row single/batch prediction and probability sum checks: passed (5 rows).
- Streamlit started successfully with `python -m streamlit run app\app.py --server.headless true`; local URL: `http://localhost:8501`.

## Google Colab

The checked-in Colab notebook currently points to `/content/drive/MyDrive/NEXUS_IDS/data/RT_IoT2022_raw.csv` and uses `drive.mount('/content/drive')`. In the user's live Colab session, Drive credential propagation failed. The CSV was uploaded to Colab session storage, and the live Colab data cell was edited to read `/content/RT_IoT2022_raw.csv`; that attempt then found `pd` undefined because the import cell had not run. Run all cells from the top in that live notebook. Session-storage uploads are temporary and must be uploaded again after a runtime reset.

The Drive route remains documented in `reports/GOOGLE_COLAB_SETUP_GUIDE.md`. No Drive credentials were collected or stored.

## Streamlit connection diagnosis and visual QA status (2026-12-17)

### Environment checks

- `.venv` exists; `.venv\Scripts\python.exe -m streamlit --version` reports Streamlit **1.68.0**.
- `.venv\Scripts\python.exe -m pip check`: **No broken requirements found**.
- Entry point `app\app.py` and `.streamlit\config.toml` were inspected. The entry point sets a wide page and applies the existing Midnight Cyber theme; the theme config uses a dark base and the project's dark palette. No app, model path, dataset path, or theme configuration defect was verified.
- Streamlit refused port 8501 with `Port 8501 is not available`. `Get-NetTCPConnection`/`netstat` produced no useful owning-process details in this managed session, and `Get-CimInstance Win32_Process` was denied access, so the process occupying/reserving that port could not be identified. No unrelated process was stopped.
- Streamlit started on `127.0.0.1:8503` and printed its URL. However, PowerShell `Invoke-WebRequest http://127.0.0.1:8503 -UseBasicParsing` timed out, and Chrome displayed `ERR_CONNECTION_TIMED_OUT` at that same address. Chrome had also timed out at `localhost:8501`. The Streamlit process was stopped after these checks.
- These results point to a local listener/network reachability boundary in the managed Codex session rather than an application startup exception: Streamlit emitted its startup banner, but neither the shell HTTP client nor the attached Windows Chrome session could reach it. Windows Firewall rules and system proxy configuration could not be conclusively inspected here; no firewall/security setting was weakened.

### Browser and interaction checks

Since Chrome could not load the app, none of the eight pages (Overview Dashboard, Traffic Analysis, Intrusion Detection, Batch Investigation, Explainable AI, Model Performance, Dataset Insights, About Project) rendered for inspection. Sidebar navigation, colors/readability, charts, tables, metrics, confusion matrix, feature importance, single prediction, batch upload, and download remain **unverified**. No screenshots were captured; `reports/screenshots/` was not populated. No UI changes were made without evidence.

### Startup and connectivity results

- `python -m streamlit run app\app.py --server.address 127.0.0.1 --server.port 8501`: could not start because port 8501 was unavailable.
- `python -m streamlit run app\app.py --server.address 127.0.0.1 --server.port 8503`: startup banner printed with URL `http://127.0.0.1:8503`; PowerShell HTTP and Chrome access both timed out, so this is **not a verified working URL**.
- The server cannot be left running usefully from this Codex session because its listener is unreachable from the attached Chrome and PowerShell clients. Run the following single line in PowerShell on the Windows laptop, from any directory, and keep that PowerShell window open:

```powershell
Set-Location -LiteralPath 'F:\Desktop Earlier 4th Semester\4th Semester Subject\Artificial Intelligence\Ai project'; .\.venv\Scripts\python.exe -m streamlit run app\app.py --server.address 127.0.0.1 --server.port 8501
```

Then open `http://127.0.0.1:8501` in Chrome on that same laptop. If the local terminal reports the port is unavailable, use the port number printed by Streamlit after selecting an available port.

## Final regression checks

- `python -m pytest --import-mode=importlib -q tests`: **8 passed** in 6.87 seconds.
- Python AST syntax parsing: **18** files under `src/` and `app/` parsed successfully.
- A broad default `pytest -q` run had earlier stopped during collection because the root and packaged submission tests share module names; the explicit workspace test command above is the passing regression run.

## Preservation

No project files were deleted. The local `models/model.pkl` and raw dataset were not modified. The saved model was not retrained or replaced. No application source changes were made during these checks.

## Run commands

From PowerShell in the project folder:

```powershell
.venv\Scripts\Activate.ps1
python -m streamlit run app\app.py
```

Open `http://localhost:8501` in a browser.

For Colab, open `notebooks/NEXUS_IDS_Google_Colab.ipynb`, upload the dataset to the documented Drive location or to session storage, then run cells from the top. If using session storage, the path must be `/content/RT_IoT2022_raw.csv`.

## Remaining items

- Visually inspect all Streamlit pages and test their interactive widgets in a browser.
- In Colab, rerun imports before data loading and execute the complete analysis; this report does not claim a full hosted runtime execution.

## Live browser visual QA — 2026-12-17

The user-started Streamlit server was reached in the attached Windows Chrome at `http://127.0.0.1:8501`. I navigated the eight Streamlit routes in the actual browser and confirmed page content through the live accessibility tree and rendered screens. This live review supersedes the earlier managed-session timeout noted above.

- **Overview:** rendered with Midnight Cyber dark palette, model status, 12 classes, 82 input features, KPI cards, and overview chart. Sidebar expansion/navigation worked. On the maximized desktop window the layout was readable; the narrower initial window wrapped KPI labels.
- **Traffic Analysis:** rendered the single-record form and its five feature groups (5 + 26 + 18 + 8 + 25 = 82 controls). The numeric widgets rendered without a duplicate-key exception. I did not submit an 82-field single record in the live browser.
- **Intrusion Detection:** rendered the expected empty state (“No prediction has been run yet”). This page was not rechecked after submitting a single-record prediction.
- **Batch Investigation:** uploaded the project test CSV `submission/test_data/nexus_ids_batch_test.csv` (20 rows, 10.2 KB). The UI displayed 20 analyzed, 14 predicted attack, 6 predicted normal, average confidence 84.43%, class distribution and confidence charts, and a filterable results table. The first displayed prediction row was `MQTT_Publish` at confidence 1.0. CSV download opened the Windows Save As dialog with the expected `nexus_ids_batch_predictions.csv` filename; I cancelled the dialog, so a saved download file was not verified.
- **Explainable AI:** top-10 global and permutation importance charts rendered. Individual explanation showed its expected empty prompt because no single-record prediction was run.
- **Model Performance:** accuracy 0.9989, macro precision 0.9984, macro recall 0.9707, test macro-F1 0.9834, and 5-fold CV macro-F1 0.9718 were visible. The per-class report and confusion matrix rendered. Rare-class sample-count caveat was visible.
- **Dataset Insights:** raw/cleaned row counts (123,117 / 117,909), 82 input features, zero missing values, cleaning note, class imbalance note, target distribution chart, and protocol-share chart rendered.
- **About Project:** methodology, stack, academic purpose, UCI source, and defensive-use scope rendered.

Midnight Cyber styling was consistent across pages reviewed. No broken navigation, route errors, or chart/table rendering failures were observed. Manual single-record prediction, saving a downloaded CSV, and persistent screenshot artifacts remain unverified. No screenshots were saved to `reports/screenshots/`; the visible browser review is not represented as saved screenshot evidence.

### Verified UI correction

The batch page stated a 25 MB upload limit while Streamlit's uploader visibly advertised 200 MB. The uploader now enforces 25 MB using Streamlit's supported `max_upload_size=25` setting; this aligns the live control with the existing page text and validation logic. Model, source data, model schema, and prediction pipeline were untouched.

## Post-review regression

- `.venv\\Scripts\\python.exe -m pytest --import-mode=importlib -q tests`: **8 passed** in 6.67 seconds after the upload limit correction.


## Final testing and submission status — 2026-12-17

This update records the final completion attempt and supersedes earlier pending statements only where new evidence exists. The earlier live Chrome review above confirmed all eight routes rendered and sidebar navigation worked; its observations are retained as a prior live review, not as new screenshot evidence.

### Current live interaction outcomes

- **Eight pages and Midnight Cyber theme — PASS (previous live browser review):** all eight routes rendered; the dark theme, dashboard metrics, Traffic Analysis controls, empty intrusion state, batch charts/table, global and permutation feature-importance charts, performance metrics/confusion matrix, dataset plots, and About content were observed. No route crash or visible exception was reported. The review was on 2026-12-17.
- **Single-record prediction in UI — NOT TESTED:** no 82-field record was submitted through the Traffic Analysis page. Backend prediction checks on five real rows remain separate evidence and do not satisfy this UI interaction.
- **Batch CSV UI — PASS (previous live browser review):** the 20-record project sample loaded and the UI showed 20 analyzed, 14 attack, 6 normal, 84.43% mean confidence, plots, and a result table. **Saved download — NOT TESTED:** the Save As dialog was canceled during the previous review. In the current completion attempt, the local app was visible in Chrome at `http://localhost:8503/Batch_Investigation`, but Windows' file picker could not be controlled to select the test CSV; no fresh upload or saved download was claimed. No verified output CSV exists in `reports/test_results/`.
- **Screenshots — NOT TESTED (0/10):** no genuine screenshot files were saved in `reports/screenshots/`. The visible page review is not being presented as screenshot evidence.
- **Google Colab execution — NOT TESTED:** only static notebook checks were made; the complete notebook was not run in a hosted Colab runtime.

### Final regression and artifact checks

- `.venv\\Scripts\\python.exe -m pytest --import-mode=importlib -q tests`: **PASS, 8 passed**.
- `.venv\\Scripts\\python.exe -m pip check`: **PASS, no broken requirements found**.
- `.venv\\Scripts\\python.exe -m py_compile app\\app.py src\\prediction.py`: **PASS**.
- Colab notebook JSON and Python code-cell syntax: **PASS, 21 cells parsed** (Colab `%pip` magic excluded from ordinary Python parsing). The notebook imports precede data loading, the target is `Attack_type`, and the documented Drive file is `/content/drive/MyDrive/NEXUS_IDS/data/RT_IoT2022_raw.csv`.
- Saved pipeline and metadata: **PASS, exact 82-feature count and feature order match**. The model, original raw dataset, and schema were not modified.
- Final ZIP: see package validation below; the pre-existing ZIP was retained as `reports/backups/NEXUS_IDS_Submission_before_final_completion.zip` before replacing it.

### Remaining limitations

No new screenshots, interactive single-record prediction, or saved/downloaded batch prediction file were produced in this completion attempt. Public deployment remains **PENDING**. Colab must be run manually in a hosted runtime to verify full execution. The prior visual review is evidence of page rendering, not proof of those remaining interactions.

### Submission ZIP validation detail

- **PASS:** `submission/NEXUS_IDS_Submission.zip` was rebuilt from the validated candidate after retaining the previous ZIP backup.
- ZIP integrity check (`ZipFile.testzip()`): **PASS**.
- Archive contains **54 files** (6,776,616 bytes) at validation, including the Google Colab notebook, final PDF report, model and metadata, Streamlit app/pages, source, requirements, README, test CSV, and supporting report figures. `.venv`, `__pycache__`, and `.pytest_cache` were excluded.
- The output CSV and screenshots were absent at packaging time; the archive does not imply those UI checks passed.


## Final outstanding tasks update — 2026-12-18

This section records the later completed browser work and supersedes the earlier “Final testing and submission status” statements where they said the screenshots, UI prediction, or saved batch CSV were absent. Those statements describe the earlier stopping point.

### Actual Chrome UI workflows

- **Single-record prediction — PASS.** In Chrome at `http://localhost:8503/Traffic_Analysis`, a genuine dataset sample was entered through the 82-feature form and submitted. The app returned `MQTT_Publish` with 100.00% confidence. The Intrusion Detection page showed the same class and a probability distribution with the selected class at 1.0 and other classes at 0; the probabilities sum to 1.0. Explainable AI was then checked for the submitted record. Screenshot: `reports/screenshots/09_single_prediction.png`.
- **Batch CSV upload — PASS.** The actual browser accepted `submission/test_data/nexus_ids_batch_test.csv` and processed 20 records. The UI showed 20 analyzed, 14 predicted attack, 6 predicted normal, and 84.43% average confidence. Charts, class filter, and filtered result table rendered.
- **Batch CSV download and inspection — PASS.** The browser Download Predictions CSV action was used and the file was saved to `reports/test_results/nexus_ids_batch_predictions.csv`. The CSV was reopened and checked: 20 data records, 82 input feature columns plus `predicted_attack_type`, `confidence`, and `traffic_category`; original input headers are retained.
- **Eight-page visual QA — PASS.** Genuine Chrome screenshots for Overview Dashboard, Traffic Analysis, Intrusion Detection, Batch Investigation, Explainable AI, Model Performance, Dataset Insights, and About Project are in `reports/screenshots/01_...png` through `08_...png`. The two workflow screenshots are `09_single_prediction.png` and `10_batch_predictions.png`. All ten PNGs were checked as readable image files (1920×1080). The Midnight Cyber palette was consistent; sidebar routes worked; charts, metrics, tables, confusion matrix, and feature importance rendered. No broken interaction or verified display defect was observed during this pass.

### Hosted Colab

- **Full hosted execution — NOT TESTED.** A live Colab run reached the data-loading cell, but restarting the runtime had cleared the temporary CSV upload, causing `FileNotFoundError` for `/content/RT_IoT2022_raw.csv`. The Windows Open dialog then remained outside the Chrome window control surface, so the file could not be selected and the run could not be completed. No evaluation result is claimed. The notebook was updated to try the requested Drive path first and fall back to Colab’s `files.upload()` widget; session uploads need to be repeated after runtime restart. Static JSON/Python checks are recorded below.

### Verification and package

- The 82-feature schema, saved model, and raw CSV remain unchanged. The checked notebook code retains the established schema and project preprocessing/hyperparameters.
- Regression suite: **8 passed** (the existing passing run after the verified app correction; no application code changed during this final evidence update).
- Batch result CSV: 20 records and expected prediction columns verified.
- Screenshot inventory: 10 of 10 files present and readable.
- ZIP integrity and inclusion are reported after packaging below.
- Public deployment: **PENDING**; no public service was deployed.


### Final status matrix — 2026-12-18

| Item | Status | Evidence / note |
|---|---|---|
| Single-record UI prediction | PASS | Real dataset sample; `MQTT_Publish`, 100.00%; class probability sum 1.0. |
| Batch CSV upload | PASS | Actual browser upload; 20 records processed. |
| Batch CSV download and inspection | PASS | Saved and reopened CSV; 20 records with expected prediction fields. |
| Eight-page screenshots | PASS | Eight genuine page captures; all ten screenshot artifacts are readable PNGs. |
| Single-prediction screenshot | PASS | `09_single_prediction.png`. |
| Batch-prediction screenshot | PASS | `10_batch_predictions.png`. |
| Colab full execution | NOT TESTED | Runtime reset removed uploaded CSV; Windows file picker could not be controlled. |
| Regression tests | PASS | 8 passed with `LOKY_MAX_CPU_COUNT=1`; unrestricted run hit Windows pipe permission errors. |
| Final ZIP integrity | PASS | See package validation below. |
| Public deployment | PENDING | No public deployment was performed. |

The unrestricted test retry initially produced 3 environment-level `PermissionError: [WinError 5] Access is denied` failures while joblib created multiprocessing pipes (5 tests passed). Limiting joblib to one worker allowed the existing suite to complete: **8 passed in 2.65 seconds**. No application, model, or feature-schema code changed during this final evidence packaging.

### Final submission package validation

- Candidate directory verified before archive creation: **72 files** (generated Python cache files excluded).
- Required content includes the Colab notebook and setup guide, final execution report, 10 screenshots, and validated batch prediction CSV.
- The existing ZIP was copied to `submission/NEXUS_IDS_Submission_before_visual_qa.zip` before replacement; earlier backup `submission/NEXUS_IDS_Submission_before_final_completion.zip` remains intact.
- ZIP integrity (`ZipFile.testzip()`): **PASS**.
- Final archive entry count: **72**.

Screenshot inventory: `01_overview_dashboard.png, 02_traffic_analysis.png, 03_intrusion_detection.png, 04_batch_investigation.png, 05_explainable_ai.png, 06_model_performance.png, 07_dataset_insights.png, 08_about_project.png, 09_single_prediction.png, 10_batch_predictions.png`.


## Google Colab full-project preparation — 2026-12-18

- **PASS — Local archive prepared:** `submission/NEXUS_IDS_Colab_Ready.zip` is a separate package with the app and seven pages, source modules, existing model and metadata, Streamlit theme configuration, requirements, notebooks, original dataset, reports/figures referenced by the app, tests, and batch test data. Virtual environments, caches, and previous ZIP archives are excluded. ZIP integrity and required members are validated at packaging.
- **PASS — Notebook setup source updated:** the notebook now starts with archive upload/extraction, then dependency installation and runtime/model checks, before loading the dataset and running EDA/cleaning/preprocessing/analysis. It verifies the saved model and 82 ordered features without overwriting the model.
- **PASS — Dataset path source updated:** loader prioritizes `/content/NEXUS_IDS/data/raw/RT_IoT2022_raw.csv`, then the exact session-upload and documented Drive paths. It still reads the original RT-IoT2022 file into `df` and checks the expected 123,117 × 85 shape and target.
- **NOT TESTED — Hosted transfer and runtime:** this local preparation did not upload the archive to Google Colab/Drive or execute the revised full notebook. The previous live run verified `/RT_IoT2022_raw.csv`, cleaning, and the corrected 80/2 feature split, but did not verify model fitting/evaluation after the dtype correction.
- **PENDING — Colab Streamlit URL and UI checks:** no public tunnel was created. A quick tunnel is unauthenticated and publishes the UI to anyone holding its temporary URL; it requires explicit approval before exposing the full project app. Colab UI pages, prediction workflows, and screenshots are NOT TESTED.

### Local package and regression verification — 2026-12-18

- **PASS — Notebook source:** JSON valid; 25 cells and 12 Python code cells parsed. Cell sequence is archive setup, dependency installation, imports, model/environment verification, dataset load, EDA, cleaning, preprocessing, training, evaluation, feature importance, and prediction verification.
- **PASS — Local schema and archive preservation:** model metadata defines 82 ordered features (80 numeric; categorical `proto` and `service`). SHA-256 checks confirm the archived `models/model.pkl` and raw CSV exactly match the workspace originals. The ZIP contains the Streamlit entry point and all seven numbered pages, config, dependencies, source, dataset, metadata, notebooks, reports/figures, tests, and batch test CSV.
- **PASS — Regression tests:** `.venv\Scripts\python.exe -m pytest --import-mode=importlib -q tests` with `LOKY_MAX_CPU_COUNT=1`: 8 passed in 2.10 seconds. Pytest emitted one cache-write permission warning; no test failed.
- **NOT TESTED — hosted transfer/execution and Streamlit UI:** no project archive was uploaded to Colab in this preparation, no hosted full notebook execution was confirmed, and no Colab Streamlit server or tunnel was started. Accordingly no public URL, hosted UI review, Colab screenshots, or hosted prediction results are claimed.
- **PENDING — public URL:** the proposed quick tunnel is unauthenticated and would expose the NEXUS IDS interface to anyone with its URL for as long as the runtime/tunnel remains active. Obtain explicit approval before creating it.
