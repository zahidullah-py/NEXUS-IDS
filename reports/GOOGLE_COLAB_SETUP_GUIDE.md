# NEXUS IDS — Google Colab Setup Guide

## Package contents

`submission/NEXUS_IDS_Colab_Ready.zip` is a full, separate Colab-ready copy of the project under a single `NEXUS_IDS/` directory. It includes the existing Streamlit app and seven page modules, components and Midnight Cyber theme, source modules, saved model and metadata, original RT-IoT2022 CSV, reports/figures used by the app, notebooks, requirements, tests, and batch test CSV. It excludes `.venv`, caches, and old ZIP files. The Windows project, saved model, and raw dataset are unchanged.

`notebooks/NEXUS_IDS_Google_Colab.ipynb` is the 28-section Colab walkthrough. It extracts and verifies the actual project archive; installs its requirements; loads the CSV into `df`; applies the existing 82-feature cleaning policy; compares baseline and tree models; performs cross-validation and a bounded RandomizedSearchCV experiment; trains the project-configured Random Forest in memory; evaluates the untouched test split; verifies probabilities; runs tests; saves a separate Colab analysis model; and attempts Colab's authenticated Streamlit preview. Its saved `models/model.pkl` is never overwritten.

## Step-by-step: run in Google Colab

1. Open Colab and sign in to the Google account you want to use.
2. Open the local notebook `notebooks/NEXUS_IDS_Google_Colab.ipynb` with **File → Upload notebook** (or use the upload dialog on Colab's notebook home page).
3. If Colab is still showing an older notebook tab, upload and open this updated notebook file; do not continue running the old copy.
4. In the notebook, click the **folder** icon on the left to open **Files**. Click **Upload to session storage** and select `submission/NEXUS_IDS_Colab_Ready.zip` from the project folder. Wait until `NEXUS_IDS_Colab_Ready.zip` appears in the file list and the upload indicator disappears.
5. Choose **Runtime → Run all**. Run cells from top to bottom; do not start at the dataset cell. The notebook installs dependencies before importing them, extracts the archive to `/content/NEXUS_IDS/`, and checks the project files.
6. Confirm the dataset cell prints `/content/NEXUS_IDS/data/raw/RT_IoT2022_raw.csv`, shape `(123117, 85)`, and that the target `Attack_type` is present. The final schema check should report 82 features: 80 numeric and categorical `proto` and `service`.
7. Wait for comparison, five-fold CV, randomized search, final model evaluation, test suite, and Streamlit preview cells to finish. These training and test cells can take several minutes. Only report metrics that appear in the actual outputs.
8. If the authenticated app preview appears, test all eight pages and the prediction flows in that preview. The notebook does not create a public tunnel. If Colab cannot display its authenticated preview, the notebook reports that limitation; the server-start message by itself does not prove the browser UI is reachable.

The archive is already uploaded to the current Colab runtime as `/content/NEXUS_IDS_Colab_Ready.zip`. It does not need to be uploaded again unless the runtime is reset or the file is missing. Colab `/content` files are temporary and are removed when the runtime is reset/disconnected.

## Google Drive persistence

The notebook can optionally read the exact Drive location `My Drive/NEXUS_IDS/data/RT_IoT2022_raw.csv` if the archive/session copies are unavailable. In the current Colab session, Drive credential propagation previously failed. Do not repeatedly retry that failed mount. If Drive mounting cannot complete through the normal Colab authorization dialog, continue with the already-uploaded ZIP/session copy; it is temporary and is not a persistent Drive backup.

If you later choose to keep a persistent copy in Drive, first complete Drive authorization in Colab yourself and verify the destination folder and existing files. The setup should compare before copying and must not replace existing Drive files silently.

## Application preview and privacy

When the application cell executes, it starts the existing entry point `app/app.py` on port 8501 and tries Colab's built-in authenticated `serve_kernel_port_as_iframe` preview. The notebook does not invoke ngrok, Cloudflare Tunnel, LocalTunnel, or public deployment. If the preview helper is unavailable, test the Streamlit app locally in Windows instead; do not treat a running process as proof the UI displayed.

From PowerShell in the project folder, the local app can be started with:

```powershell
.venv\Scripts\Activate.ps1
python -m streamlit run app\app.py
```

Then open `http://localhost:8501` on the same computer.

## Compatibility and preservation

The notebook uses the archive's actual `requirements.txt`; it does not pin or silently downgrade scikit-learn. It reports the installed and recorded model versions and validates the saved model metadata against the exact ordered 82-feature schema. If model deserialization fails due to an incompatible library version, stop and use a compatible environment; do not retrain to replace `models/model.pkl`.

The notebook's fitted experimental analysis pipeline is saved under a separate filename, `models/colab_analysis_run.joblib`, inside the temporary Colab project copy. It does not overwrite the original saved model. The source CSV is read only and the cleaning policy operates on an in-memory copy.

NEXUS IDS analyzes historical RT-IoT2022 network-flow records. It is an ML-based decision-support prototype; it does not provide live packet capture, real-time monitoring, or automatic attack blocking.

## Verification status

Local package and archive checks were performed previously, and the existing local regression suite passed 8 tests. The approved ZIP upload is visibly present in the current Colab Files panel. The expanded 43-cell notebook source has valid JSON and all Python code cells passed syntax parsing. The updated notebook still needs to be opened and run in the hosted Colab runtime before its new training, tests, and app preview can be marked complete.
