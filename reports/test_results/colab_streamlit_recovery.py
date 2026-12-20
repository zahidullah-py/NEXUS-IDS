"""Run this cell in the existing Colab runtime to inspect and preview NEXUS IDS."""
import os
import platform
import shutil
import socket
import subprocess
import sys
import time
import urllib.request
from importlib import metadata
from pathlib import Path

ROOT = Path("/content/NEXUS_IDS")
PORT = 8501
LOG = Path("/content/nexus_ids_recovery.log")
HEALTH = f"http://127.0.0.1:{PORT}/_stcore/health"
DIAGNOSTIC_LOG = Path("/content/nexus_ids_diagnostics.log")

def report(*values):
    """Show diagnostics in Colab and append them to the diagnostic log."""
    message = " ".join(str(value) for value in values)
    print(message, flush=True)
    with DIAGNOSTIC_LOG.open("a", encoding="utf-8") as log:
        log.write(message + "\n")

report("Diagnostic log", DIAGNOSTIC_LOG)

report("Working directory", os.getcwd())
report("Python", platform.python_version())
for package in ("streamlit", "scikit-learn", "pandas", "numpy", "joblib", "plotly"):
    try:
        report(package, metadata.version(package))
    except metadata.PackageNotFoundError:
        report(package, "MISSING")
report("Disk free GB", round(shutil.disk_usage("/content").free / 1024**3, 2))
memory_info = Path("/proc/meminfo")
if memory_info.is_file():
    for line in memory_info.read_text().splitlines():
        if line.startswith("MemAvailable:"):
            report("Host memory estimate", line)
for relative in (
    "app/app.py", "app/pages", "app/components", ".streamlit/config.toml",
    "data/raw/RT_IoT2022_raw.csv", "models/model.pkl",
    "models/model_metadata.json", "requirements.txt", "README.md",
    "src", "tests", "submission/test_data/nexus_ids_batch_test.csv",
):
    report(relative, (ROOT / relative).exists())
report("Page files", sorted(p.name for p in (ROOT / "app/pages").glob("*.py")))
for previous_log in (Path("/content/nexus_streamlit.log"), Path("/content/nexus_ids_streamlit.log")):
    if previous_log.is_file():
        report(previous_log, previous_log.read_text(errors="replace")[-3000:])

if not (ROOT / "app/app.py").is_file():
    raise FileNotFoundError(ROOT / "app/app.py")

def healthy():
    try:
        with urllib.request.urlopen(HEALTH, timeout=3) as response:
            return response.status == 200 and response.read().strip() == b"ok"
    except OSError:
        return False

def project_streamlit_pids():
    matches = []
    for proc in Path("/proc").iterdir():
        if not proc.name.isdigit():
            continue
        try:
            args = (proc / "cmdline").read_bytes().decode(errors="replace").split("\0")
            cwd = (proc / "cwd").resolve(strict=True)
            app_arg = any(
                arg == str(ROOT / "app/app.py") or
                (arg == "app/app.py" and cwd == ROOT)
                for arg in args
            )
            if "run" in args and any("streamlit" in arg for arg in args) and app_arg:
                matches.append(int(proc.name))
        except (OSError, RuntimeError):
            continue
    return matches

with socket.socket() as sock:
    occupied = sock.connect_ex(("127.0.0.1", PORT)) == 0
matches = project_streamlit_pids()
report("Port occupied", occupied, "matching project processes", matches)
if occupied:
    try:
        import psutil
        listeners = {
            connection.pid for connection in psutil.net_connections(kind="inet")
            if connection.status == psutil.CONN_LISTEN
            and connection.laddr.port == PORT and connection.pid is not None
        }
    except (ImportError, OSError, PermissionError) as exc:
        raise RuntimeError("Cannot verify the port owner. Inspect the existing process before continuing.") from exc
    if not set(matches).intersection(listeners) or not healthy():
        raise RuntimeError("Port 8501 is occupied, but the NEXUS server could not be verified. Inspect the existing process before stopping it.")
    report("Reusing the verified NEXUS Streamlit server.")
else:
    if matches:
        raise RuntimeError("A NEXUS Streamlit process exists but port 8501 is not ready. Inspect its log before launching another.")
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT / "app") + os.pathsep + env.get("PYTHONPATH", "")
    with LOG.open("ab") as log:
        process = subprocess.Popen(
            [sys.executable, "-m", "streamlit", "run", str(ROOT / "app/app.py"),
             "--server.address", "0.0.0.0", "--server.port", str(PORT),
             "--server.headless", "true"],
            cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT,
            start_new_session=True,
        )
    for _ in range(40):
        if process.poll() is not None or healthy():
            break
        time.sleep(1)
    report("Process exit code", process.poll(), "health", healthy())
    if not healthy():
        if LOG.exists():
            report(LOG.read_text(errors="replace")[-5000:])
        raise RuntimeError("Streamlit did not become healthy. See the log above.")

report("Streamlit HTTP health check passed on port 8501.")
from google.colab import output
from IPython.display import HTML, display
from html import escape

url = output.eval_js("google.colab.kernel.proxyPort(8501)")
report("Authenticated preview URL", url)
display(HTML(f'<a href="{escape(url, quote=True)}" target="_blank" rel="noopener">Open authenticated NEXUS IDS preview</a>'))
output.serve_kernel_port_as_iframe(PORT, height=800)
