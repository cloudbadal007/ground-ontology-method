"""O starts with profiling: look for what the mapping rules will not be able to handle,
before anything is loaded."""
import sqlite3
from pathlib import Path

HERE = Path(__file__).parent

CHECKS = [
    ("Claims with no created date",
     "SELECT CLM_NO, CLM_STS_CD FROM CLM WHERE CRT_DT IS NULL"),
    ("Paid claims whose status is not 'A'",
     "SELECT c.CLM_NO, c.CLM_STS_CD FROM CLM c JOIN PAY p ON p.CLM_NO = c.CLM_NO WHERE c.CLM_STS_CD <> 'A'"),
    ("Status codes not in the code table",
     "SELECT CLM_NO, CLM_STS_CD FROM CLM WHERE CLM_STS_CD NOT IN (SELECT STS_CD FROM STS_CD)"),
]


def main():
    db = sqlite3.connect(":memory:")
    db.executescript((HERE / "legacy_extract.sql").read_text())
    (total,) = db.execute("SELECT COUNT(*) FROM CLM").fetchone()
    print(f"Profiling {total} legacy claims before onboarding:\n")
    for title, sql in CHECKS:
        rows = db.execute(sql).fetchall()
        found = ", ".join(f"{n} (status '{s}')" for n, s in rows) or "none"
        print(f"  {title}: {found}")


if __name__ == "__main__":
    main()
