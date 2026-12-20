# NEXUS IDS Colab Run and Verification Report

## Project and files

Workspace: `F:\Desktop Earlier 4th Semester\4th Semester Subject\Artificial Intelligence\Ai project`.

The expected project files are present: `submission/NEXUS_IDS_Colab_Ready.zip`, `notebooks/NEXUS_IDS_Google_Colab.ipynb`, `app/app.py`, `models/model.pkl`, `models/model_metadata.json`, and `requirements.txt`. The submission ZIP contains 69 entries and passed ZIP integrity validation. The notebook contains 54 cells, including 23 code cells.

## Local verification

- Regression tests: **8 passed**, 0 failed, in 12.26 seconds using the requested pytest import mode.
- Notebook JSON: valid. All 23 code cells passed Python syntax parsing after excluding Colab shell and magic lines.
- The project model, metadata, dataset, and application were not modified in this verification.
- Project documentation records the model metadata schema as 82 ordered inputs, comprising 80 numeric and two categorical features (`proto` and `service`). This turn did not connect to a hosted runtime to re-check that schema live.

## Hosted Colab and browser status

Colab browser control was unavailable to this session. Chrome showed a disconnected runtime, then a session limit, and the user opened a copy of the notebook. As a result, this run did not extract the project ZIP, install dependencies, run all notebook cells, start Streamlit in Colab, or verify a fresh hosted prediction. No hosted execution success is claimed.

Earlier in the active project work, the authenticated Colab preview was opened and all eight application routes were visited in both Midnight Cyber and Arctic Professional themes. The batch test CSV was uploaded through the browser and the app displayed 20 processed records, 14 predicted attack, 6 predicted normal, and 84.43% average confidence. A single real sample was entered, but the UI form was not completed or submitted in that session. CSV download was triggered, but the downloaded file was not verified in that browser session.

The preview inspection found and corrected responsive KPI wrapping and the class-distribution chart count handling. It also identified low contrast for alert banners, form section headers, and inline code in the light theme, then added styling for those controls. After these last theme changes, the server was restarted, but the preview had not yet been re-opened and visually checked in both themes. These changes exist in the live Colab runtime only and have not been copied into the local project source. The original model and dataset remained intact.

## Screenshots and backup

No screenshots were saved to `reports/test_results/colab_final_screenshots/` in this run. Genuine browser screenshots were viewed during the earlier session but not captured as files in that location.

A 169-file local project archive was created at `reports/test_results/NEXUS_IDS_Premium_Redesign.zip`. ZIP integrity passed, all required project members were present, size was 74,270,927 bytes, and SHA-256 was `89e590a321a5db3edcce3f724f84671217794a4c6cbb8b00d7d0c0121be5cbda`. This archive was uploaded to the signed-in Google Drive root, and Drive showed the upload as complete. It is a local workspace archive, not a downloaded copy of the Colab runtime.

## Remaining work

1. Reconnect to Colab after resolving the session limit. Temporary `/content` files may have been cleared when the previous runtime disconnected.
2. Run the notebook from the first cell in the copied notebook and confirm the dataset upload/path when prompted.
3. Reopen the authenticated Streamlit preview after the runtime starts and check both themes after the final contrast adjustments.
4. Submit a valid row through all 82 fields, inspect class probabilities, and verify the batch CSV download by reopening it.
5. Capture the requested genuine screenshots in `reports/test_results/colab_final_screenshots/`.

No public tunnel or public deployment URL was created.

## Latest launch attempt — 2026-12-19

- **PASS — Existing Chrome tab selected:** Switched from the Claude tab to the existing `NEXUS_IDS_Google_Colab.ipynb` tab without closing Claude. Colab had previously shown a connected Python 3 runtime and the uploaded `NEXUS_IDS_Colab_Ready.zip` in session storage.
- **BLOCKED — Colab page control:** After selecting the Colab tab, the available Windows desktop bridge could no longer capture its accessibility state or screenshot (`could not capture accessibility state for browser window 196940`). The local browser connector also reported that browser access is unavailable. Consequently, I could not run the extraction or launch cells, inspect `/content/NEXUS_IDS`, check port 8501, or read a live preview URL.
- **NOT PERFORMED — Hosted Streamlit and UI tests:** No new server was started and no preview was opened during this attempt. All eight page/theme checks and prediction/download tests remain unverified for this runtime. No new screenshots were captured. No public tunnel was created.

### Manual action needed to resume

The Colab tab is selected in Chrome. In the existing notebook, run the archive extraction cell if `/content/NEXUS_IDS/app/app.py` is not present. Then use a code cell to check port 8501 and the app/model files. If the port is free, launch Streamlit from `/content/NEXUS_IDS` using the notebook's existing authenticated preview mechanism. If the desktop bridge becomes available for Colab, this run can continue without closing the Claude tab.
