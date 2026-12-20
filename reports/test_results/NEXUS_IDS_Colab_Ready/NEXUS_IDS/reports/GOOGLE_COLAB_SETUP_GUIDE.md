# NEXUS IDS — Google Colab Setup Guide

## What is included

`submission/NEXUS_IDS_Colab_Ready.zip` is a separate, complete Colab-ready project package. It preserves the `NEXUS_IDS/` folder layout and includes the Streamlit app and its seven page modules, project source, original saved Random Forest pipeline and metadata, Midnight Cyber Streamlit config, requirements, notebooks, original RT-IoT2022 CSV, reports/figures used by the UI, tests, and batch test CSV. It excludes `.venv`, caches, and previous ZIP archives. The original Windows project, model, and raw dataset are not changed by preparing this package.

The notebook `notebooks/NEXUS_IDS_Google_Colab.ipynb` is an analysis walkthrough. It extracts and verifies the full archive, installs requirements, checks Python/scikit-learn and loads the saved model, then loads the included dataset into `df`, explores and cleans data, verifies the 82-feature schema, and trains an in-memory analysis pipeline using the project's method. It does not save over `models/model.pkl`.

## Upload and run the notebook

1. Download/copy `submission/NEXUS_IDS_Colab_Ready.zip` from the project folder to your computer if needed.
2. Open `notebooks/NEXUS_IDS_Google_Colab.ipynb` in Colab.
3. In Colab, click the **folder icon** at the left, then **Upload to session storage**, and select `NEXUS_IDS_Colab_Ready.zip`. The notebook looks in `/content` and `/` for that exact archive name.
4. Choose **Runtime → Run all**. The notebook extracts the archive to `/content/NEXUS_IDS/`, checks the required app, source, saved model, metadata, config, requirements, and CSV files, and installs dependencies from the included `requirements.txt`.
5. Check the runtime output. It prints Python and scikit-learn versions, warns if scikit-learn differs from the recorded model version, attempts to load the actual saved pipeline, validates metadata against the 82-feature order, and reads `data/raw/RT_IoT2022_raw.csv` into `df`.
6. Session storage and extracted files are temporary. After a Colab runtime reset, upload the archive again and run all cells from the top.

The dataset loader also supports the exact CSV locations `/content/NEXUS_IDS/data/raw/RT_IoT2022_raw.csv`, `/content/RT_IoT2022_raw.csv`, `/RT_IoT2022_raw.csv`, and `My Drive/NEXUS_IDS/data/RT_IoT2022_raw.csv`. It checks these locations explicitly and never selects an unrelated CSV. Drive is mounted only if the exact Drive copy is the only remaining option.

## Start the application inside Colab

After project extraction and dependency installation, start a Colab cell with:

```python
%cd /content/NEXUS_IDS
!streamlit run app/app.py --server.address 0.0.0.0 --server.port 8501 --server.headless true > /content/nexus_streamlit.log 2>&1 &
```

Confirm startup with:

```python
!cat /content/nexus_streamlit.log
```

Colab does not directly make a runtime's port available in a normal Chrome tab. A tunnel (for example, Cloudflare Tunnel) is needed for a browser URL. A quick tunnel is public and unauthenticated: anyone who obtains its temporary URL may access the Streamlit UI while the Colab runtime and tunnel remain active. Do not expose private data or credentials through the app. No tunnel has been started and no public URL has been generated in this setup preparation.

For local Windows use, from PowerShell in the project folder:

```powershell
.venv\Scripts\Activate.ps1
python -m streamlit run app\app.py
```

Open `http://localhost:8501` on the same computer.

## Compatibility and project scope

The requirements file is used as the dependency source. The setup cell reports the actual Python and scikit-learn versions and attempts to load the saved model; it does not silently pin or downgrade packages. If deserialization reports an incompatibility, stop and use an environment matching the recorded scikit-learn version rather than retraining or overwriting the saved model.

NEXUS IDS analyzes historical traffic records and provides ML-based intrusion-detection decision support. It does not provide live packet capture, continuous real-time monitoring, or automatic blocking.

## Testing status

Local package contents and archive integrity are validated; the existing regression suite passed 8 tests (one pytest cache permission warning). Hosted Colab installation, complete notebook execution, Streamlit startup in Colab, public tunnel, browser UI pages, predictions, and screenshots remain **NOT TESTED** until performed in the hosted runtime. The package and notebook do not imply that those steps passed.
