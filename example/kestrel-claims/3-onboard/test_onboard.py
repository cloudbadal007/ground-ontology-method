"""Fails if any O example drifts from its expected output, or a competency question fails."""
import subprocess
import sys
from pathlib import Path

here = Path(__file__).parent
for script, expected in [("profile_extract.py", "expected_profile.txt"),
                         ("onboard.py", "expected_onboard.txt"),
                         ("cq_suite.py", "expected_cq.txt")]:
    out = subprocess.run([sys.executable, script], cwd=here,
                         capture_output=True, text=True, check=True).stdout
    assert out == (here / expected).read_text(), f"{script}:\n{out}"
(here / "kestrel-kg.ttl").unlink(missing_ok=True)
print("onboard outputs match")
