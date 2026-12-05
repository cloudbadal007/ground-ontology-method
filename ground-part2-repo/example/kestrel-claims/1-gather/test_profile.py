"""Fails if the profiling output drifts from expected_output.txt."""
import subprocess
import sys
from pathlib import Path

here = Path(__file__).parent
out = subprocess.run([sys.executable, "profile_status.py"], cwd=here,
                     capture_output=True, text=True, check=True).stdout
assert out == (here / "expected_output.txt").read_text(), out
print("profile output matches")
