# NEXUS IDS GitHub and Streamlit Deployment Report

## Current status

The project is pushed to `https://github.com/zahidullah-py/NEXUS-IDS` on `main`. Streamlit Community Cloud created a public deployment at `https://nexus-ids-zahidullah.streamlit.app/` after the user confirmed public visibility. The first deployment failed to load the saved model because Cloud selected scikit-learn 1.10.0 while the model metadata records 1.9.1. The dependency was pinned and the fix was pushed; the dashboard then loaded successfully.

| Item | Status | Evidence / detail |
| --- | --- | --- |
| Git repository initialized | PASS | Local branch is `main`. |
| Initial commit created | PASS | `891c50d` — `Initial NEXUS IDS project`. |
| Latest pushed state | PASS | Branch `main` tracks `origin/main`; the latest report corrections were pushed successfully. |
| Working tree after initial commit | PASS | Clean when checked. |
| `.gitignore` reviewed | PASS | Excludes credentials, environments, caches, logs, and ZIP archives. |
| Model and dataset in initial commit | PASS | `models/model.pkl` and `data/raw/RT_IoT2022_raw.csv` are tracked; both are below GitHub's 100 MB per-file limit. |
| Existing GitHub repository | PARTIAL | Target URL supplied: `https://github.com/zahidullah-py/NEXUS-IDS`; public status is user-reported. Website content could not be loaded for independent inspection. |
| Public push approval | PASS | User explicitly confirmed pushing the model, dataset, and tracked project files to the public repository. |
| Push | PASS | `git push -u origin main` returned `main -> main` and set upstream tracking. Remote website content could not subsequently be fetched due DNS/network failure. |
| Streamlit Community Cloud deployment | PASS | Public app `https://nexus-ids-zahidullah.streamlit.app/`; app uses repository `zahidullah-py/NEXUS-IDS`, branch `main`, file `app/app.py`, Python 3.13. |
| Model loading after dependency fix | PASS | Cloud logs showed `scikit-learn==1.9.1`; Overview loaded dataset metrics and model profile with 82 input features. |
| Local regression tests after dependency fix | PASS | 8 passed in 9.66 seconds. |
| Live page/theme checks | PARTIAL | Overview, Traffic Analysis, Intrusion Detection, Batch Investigation pages loaded; Midnight Cyber and Arctic Professional were observed. Other pages and prediction actions remain pending. |
| Live single prediction | PENDING | No record has yet been submitted through the full 82-field form. |
| Live batch upload/prediction/download | PENDING | The Windows file chooser is open; upload awaits selecting the local 20-row CSV. |
| Live screenshots | PENDING | No screenshots have been saved to the report folder yet. |

## Local commit contents

The initial commit includes the Streamlit application, its seven page modules, components, source code, model, model metadata, requirements, README, tests, and supporting project files. ZIP archives are excluded from Git to avoid committing redundant packages. The original dataset and saved model are included as requested; neither was changed as part of Git setup.

The deployment report and the scikit-learn pin are pushed to `origin/main`. No credentials, access tokens, `.venv`, Python caches, logs, or ZIP archives were staged. After pinning scikit-learn, the local suite completed with 8 passed, 0 failed. Local model loading also succeeded with runtime scikit-learn 1.9.1 and the metadata's 82 input features.

## Deployment issue and fix

The first Cloud runtime used Python 3.13.18 and scikit-learn 1.10.0 because `requirements.txt` allowed any version `>=1.3.0`. Cloud logs showed warnings that the saved estimators were serialized with scikit-learn 1.9.1, followed by `TypeError: __cinit__() takes exactly 4 positional arguments (3 given)` while unpickling `sklearn.tree._tree.Tree`. The runtime was set to Python 3.13, and `requirements.txt` was changed to `scikit-learn==1.9.1` to match `models/model_metadata.json`. The trained model, dataset, and feature schema were not modified. Commit `a135735` pushed the fix; after Cloud rebuilt, the Overview page displayed the metrics and charts without the model load error.

## Files included in the push to the reported public repository

The committed project includes the following especially relevant assets:

- `models/model.pkl` — the trained model, approximately 4.8 MB.
- `models/model_metadata.json` — model and feature metadata.
- `data/raw/RT_IoT2022_raw.csv` — the original dataset, approximately 43.4 MB.
- `app/app.py`, all seven `app/pages/*.py` modules, `app/components/`, `src/`, `requirements.txt`, and `README.md`.
- The remaining supporting project files in the 252-file initial project commit, plus the deployment report in a second local commit.

The model and dataset are now downloadable by anyone who can access the public repository. The user explicitly confirmed the push after reviewing this exposure. The current `.gitignore` excludes credentials, environments, caches, logs, and ZIP archives.

## Visibility and privacy

The supplied GitHub repository is **public**, as reported by the user, and the project was pushed after explicit confirmation. The Streamlit app is also **public**; the user explicitly confirmed deploying at `nexus-ids-zahidullah.streamlit.app`. Visitors can open the app without GitHub access.

The deployment form explicitly described the GitHub deployment route as a public app. No secrets were added to Streamlit settings.

## Exact stopping point and next steps

The live dashboard, Traffic Analysis, Intrusion Detection, and Batch Investigation pages were opened in Chrome. The deployment log was inspected to identify the model loading error and the successful dependency rebuild.

To resume:

1. Finish the batch file selection with `submission/test_data/nexus_ids_batch_test.csv`, then verify the 20 predictions and test the CSV download.
2. Test a real single dataset row in the 82-field form; verify class and probability outputs.
3. Inspect Explainable AI, Model Performance, Dataset Insights, and About Project in the live app.
4. Capture genuine screenshots and update this report with the final results.

## Validation still required

The local Git setup, public push, dependency fix, 8 regression tests, public deployment, and successful Overview render were verified. Traffic Analysis, Intrusion Detection, Batch Investigation, and both theme modes were observed. Remaining live page checks, a real single prediction, batch prediction/download, and screenshots are still pending. No claims are made for those unfinished checks.
