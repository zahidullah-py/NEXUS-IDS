# NEXUS IDS Colab Streamlit inspection

## Findings

The supplied archive passed ZIP integrity validation. Its 69 entries sit under
`NEXUS_IDS/` and include the entry point, seven page files, components, theme
configuration, source, tests, requirements, README, dataset, saved model,
metadata, reports and batch CSV. SHA-256 checks confirmed the archived model,
metadata and raw CSV match the workspace originals.

The connected Colab notebook showed `/content/NEXUS_IDS` and
`app/app.py` present. Its earlier launch output reported HTTP 200 and a ready
server on port 8501. A later launch returned False. The corresponding
`/content/nexus_streamlit.log` said **Port 8501 is not available**. The
second process could not bind the occupied port. The existing server's current
owner and health were not independently verified during this inspection.

Colab displayed Python 3.13.18 and scikit-learn 1.6.1. The saved metadata
records scikit-learn 1.9.1. The notebook output showed the model loaded and
its 82 ordered features matched metadata. Cross-version loading remains a
compatibility risk. The Colab runtime displayed approximately 2.4 GB of 12.67 GB
RAM in use. Its dataset cell reported 123117 rows, 85 columns, and Attack_type.
The notebook showed 8 pytest tests passed in 1.54 seconds.

## Preview and browser

The Colab preview output supplied this session-specific authenticated address:
[Open Colab preview](https://8501-m-s-usw1c2-1yxks33u7ufhd-c.us-west1.prod.r.colab.dev/).
It may expire when the runtime disconnects. Chrome opened it but displayed a
loading skeleton. The browser control connection subsequently returned
`could not capture accessibility state for browser window 526082`, including
after a window refresh. The dashboard and all eight pages remain **NOT TESTED
in Chrome**. No public tunnel was created.

## Local verification

The existing pytest suite passed **8 tests** in 18 seconds with
`LOKY_MAX_CPU_COUNT=1`. Streamlit AppTest rendered each of the eight pages
without an exception. A simulated Traffic Analysis form submission using the
first real dataset row predicted `MQTT_Publish` with probability sum 1.0.
AppTest uploaded the supplied batch CSV and showed 20 records, 14 predicted
attacks, 6 predicted normal records and 84.43% average confidence. A download
button was present. These checks used Streamlit's test harness. Browser
navigation, visual appearance, and an actual downloaded CSV remain unverified.

## Changes and recovery

The local notebook launch cell now checks the port owner and HTTP health before
reusing an existing project server. It launches only when the port is free and
requests the authenticated Colab preview. The helper is
`reports/test_results/colab_streamlit_recovery.py`. The original local notebook
was backed up to
`notebooks/NEXUS_IDS_Google_Colab_before_streamlit_recovery.ipynb`. Notebook
JSON and Python syntax passed validation. The saved model, raw dataset and app
source were left unchanged.

The live notebook's last diagnostic cell was edited during troubleshooting and
showed indentation errors. The correction in the local notebook has not been
verified in the hosted notebook. To resume, open the helper file in the local
project, copy its entire contents, select the last diagnostic code cell in
Colab, replace its contents, and run it with Shift+Enter. The helper checks for
an existing server and displays the authenticated preview. Open the link it
prints if the iframe stays on the loading screen. If the page still does not
render, record the displayed error and test the Windows app at
`http://localhost:8501` after starting it locally. Do not use a public tunnel.
