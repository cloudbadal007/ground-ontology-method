"""Fails if either R example drifts from its expected output."""
import subprocess
import sys
from pathlib import Path

here = Path(__file__).parent
for script, expected in [("compare_designs.py", "expected_compare.txt"),
                         ("check_coverage.py", "expected_coverage.txt")]:
    out = subprocess.run([sys.executable, script], cwd=here,
                         capture_output=True, text=True, check=True).stdout
    assert out == (here / expected).read_text(), f"{script}:\n{out}"
print("represent outputs match")
