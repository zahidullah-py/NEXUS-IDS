# NEXUS IDS — Google Colab Setup Guide

## What this notebook does

`notebooks/NEXUS_IDS_Google_Colab.ipynb` provides a Colab-ready walkthrough of the project’s RT-IoT2022 workflow: exploratory analysis, cleaning, stratified splitting, preprocessing, Random Forest training, held-out evaluation, feature importance, and sample prediction checks. It loads the CSV into a DataFrame named `df`.

The raw CSV has 84 columns excluding `Attack_type`; NEXUS IDS excludes `id` and the constant `bwd_URG_flag_count`, leaving 82 input features (80 numeric and two categorical: `proto`, `service`). The target is `Attack_type`. The notebook uses the selected Random Forest settings recorded in the project metadata. Its evaluation figures are computed when you run it; they may vary with package versions and are not asserted as fixed results.

The notebook only reads the Drive dataset and trains in memory. It does not write to the project’s `models/model.pkl`, change the raw dataset, or modify the Streamlit app.

## Prepare Google Drive

1. In Google Drive, create `My Drive/NEXUS_IDS/data/`.
2. Place the original RT-IoT2022 CSV there with this exact name:
   `RT_IoT2022_raw.csv`
3. Keep the CSV header row intact. Do not rename or remove columns.

Expected Colab path: `/content/drive/MyDrive/NEXUS_IDS/data/RT_IoT2022_raw.csv`.

## Open and run

1. Upload `notebooks/NEXUS_IDS_Google_Colab.ipynb` to Colab, or open it from a Drive copy.
2. Select **Runtime → Run all**. On first run, approve Drive access when prompted.
3. Run the dependency cell first if not running all; then run the data cell. It tries to mount Drive and reads the configured Drive CSV. If Drive authorization fails or the CSV is absent, Colab opens its own file-upload control; select the original file named `RT_IoT2022_raw.csv`. Confirm that the printed `df` shape and preview look right.
4. Continue through the cells in order. The full Random Forest fit can take several minutes and needs substantial memory; a Colab CPU runtime is sufficient, though GPU acceleration is not used by this scikit-learn model.
5. Review the cleaning audit, split dimensions, measured test metrics, plots, and prediction verification table.

If you use Drive, check the exact folder and filename. The upload control is an alternative when Drive access fails. Session uploads are temporary: if the runtime disconnects or restarts, upload the CSV again and run all cells from the beginning. The notebook does not alter the source CSV.

## Method and dependencies

For current pandas compatibility, categorical columns are selected using `object` and `category` dtypes; pandas' `str` dtype selector is intentionally not used.

The workflow follows `src/preprocessing.py` and `src/prediction.py`: stratified 80/20 split (`random_state=42`); median imputation and standard scaling for numeric inputs; most-frequent imputation and one-hot encoding for categorical inputs, with unknown categories ignored; and a 300-tree Random Forest using `max_features=0.3`, `class_weight='balanced_subsample'`, and seed 42. Preprocessing is fitted as part of the pipeline on training records only.

Colab installs the notebook’s required packages in its first cell: pandas, NumPy, scikit-learn, Matplotlib, Seaborn, and joblib. The Colab notebook does not need Streamlit or the UCI download package because data is read from Drive.

## Project files and preservation

The notebook is separate from the existing `NEXUS_IDS_Complete_Analysis.ipynb`. It does not modify that notebook, saved model, source dataset, or application. Its model variable is available only during the active Colab runtime. If you need to export a separate experimental model, add a deliberately named output path in a new cell; do not use the project’s `models/model.pkl` path.
