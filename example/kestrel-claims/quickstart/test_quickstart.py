"""Fails if the quickstart output drifts from expected_output.txt."""
import subprocess, sys
from pathlib import Path

here = Path(__file__).parent
out = subprocess.run([sys.executable, "run_ground.py"], cwd=here, capture_output=True, text=True, check=True).stdout
assert out == (here / "expected_output.txt").read_text(), out
print("quickstart output matches")
