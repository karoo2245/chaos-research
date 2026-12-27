"""Re-run all numerical experiments with a noninteractive plot backend."""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPTS = [
    "chaos.py", "bifurcation.py", "pendulum.py", "energy.py",
    "experiment.py", "lyapunov.py", "prediction.py", "three_body.py",
    "gravity_chaos.py", "convergence.py", "ensemble.py", "parameter_sweep.py",
]
for script in SCRIPTS:
    print(f"\n=== {script} ===", flush=True)
    subprocess.run([sys.executable, script], cwd=ROOT, check=True,
                   env={**os.environ, "MPLBACKEND": "Agg"})
print("\nAll 12 experiments completed.", flush=True)
