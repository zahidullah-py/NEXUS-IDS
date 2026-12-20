"""Run inside Colab after installing the verified NEXUS UI patch."""

from pathlib import Path
from datetime import datetime
import hashlib
import os
import shutil
import subprocess
import sys
import zipfile

ROOT = Path("/content/NEXUS_IDS")
assert (ROOT / "app/app.py").is_file(), "NEXUS project not found"
os.chdir(ROOT)
sys.path[:0] = [str(ROOT / "app"), str(ROOT)]
stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
protected = [ROOT / "models/model.pkl", ROOT / "models/model_metadata.json",
             ROOT / "data/raw/RT_IoT2022_raw.csv"]


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


before = {str(p): digest(p) for p in protected}
for p in (ROOT / "app").rglob("*.py"):
    compile(p.read_bytes(), str(p), "exec")
print("Python syntax: PASS")
tests = subprocess.run([sys.executable, "-m", "pytest", "tests", "-q"],
                       cwd=ROOT, text=True, capture_output=True)
print(tests.stdout, tests.stderr)
tests.check_returncode()

from streamlit.testing.v1 import AppTest

app = AppTest.from_file(str(ROOT / "app/app.py"), default_timeout=90).run()
pages = ["1_Traffic_Analysis.py", "2_Intrusion_Detection.py",
         "3_Batch_Investigation.py", "4_Explainable_AI.py",
         "5_Model_Performance.py", "6_Dataset_Insights.py", "7_About_Project.py"]
for theme in ["Midnight Cyber", "Arctic Professional"]:
    if app.selectbox(key="_nexus_theme_picker").value != theme:
        app.selectbox(key="_nexus_theme_picker").select(theme).run()
    assert not app.exception, list(app.exception)
    for page in pages:
        app.switch_page("pages/" + page).run()
        assert not app.exception, (page, list(app.exception))
        assert app.session_state.get("nexus_theme", "Midnight Cyber") == theme
    app.switch_page("app.py").run()
    print("AppTest page rendering:", theme, "PASS")

import pandas as pd
from src.prediction import load_model, predict_records

pipe, meta = load_model(ROOT / "models/model.pkl", ROOT / "models/model_metadata.json")
assert len(meta["input_features"]) == 82
assert len(meta["numeric_features"]) == 80 and len(meta["categorical_features"]) == 2
batch = pd.read_csv(ROOT / "submission/test_data/nexus_ids_batch_test.csv")
pred = predict_records(pipe, batch, meta)
assert len(pred) == 20 and {"predicted_attack_type", "confidence"} <= set(pred.columns)
prob = pipe.predict_proba(batch[meta["input_features"]].iloc[[0]])[0]
assert abs(float(prob.sum()) - 1.0) < 1e-6
assert before == {str(p): digest(p) for p in protected}
print("82-feature schema, single probability sum, batch predictions, protected hashes: PASS")
print("Visual inspection and browser upload/download still require the preview.")

from google.colab import drive
drive.mount("/content/drive")
drive_root = Path("/content/drive/MyDrive")
assert drive_root.is_dir(), "Google Drive is not mounted"
dest = drive_root / "NEXUS_IDS_Premium_Redesign"
if dest.exists():
    dest = drive_root / ("NEXUS_IDS_Premium_Redesign_" + stamp)
assert not dest.exists(), "Destination already exists"
ignore = shutil.ignore_patterns(".venv", ".git", "__pycache__", ".pytest_cache", "*.pyc")
shutil.copytree(ROOT, dest, ignore=ignore)
archive = Path("/content/NEXUS_IDS_Premium_Redesign.zip")
if archive.exists():
    archive = archive.with_name("NEXUS_IDS_Premium_Redesign_" + stamp + ".zip")
assert not archive.exists()
with zipfile.ZipFile(archive, "x", zipfile.ZIP_DEFLATED) as z:
    for p in dest.rglob("*"):
        if p.is_file():
            z.write(p, p.relative_to(dest).as_posix())
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    required = {"app/app.py", "app/components/theme.py", "app/components/charts.py",
                "models/model.pkl", "models/model_metadata.json", "data/raw/RT_IoT2022_raw.csv"}
    required.update("app/pages/" + p for p in pages)
    assert required <= set(z.namelist()), required - set(z.namelist())
drive_archive = drive_root / archive.name
if drive_archive.exists():
    drive_archive = drive_root / ("NEXUS_IDS_Premium_Redesign_" + stamp + ".zip")
assert not drive_archive.exists()
shutil.copy2(archive, drive_archive)
print("Drive project:", dest)
print("Verified ZIP:", archive)
print("Drive ZIP:", drive_archive)
