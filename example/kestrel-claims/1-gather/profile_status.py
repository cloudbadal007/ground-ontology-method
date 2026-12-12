"""G - Gather the questions: profile what CLM_STS_CD = 'A' really means.

Interviews gave three answers. The code tables gave two. This script asks the data.
"""
import sqlite3
from pathlib import Path

HERE = Path(__file__).parent
UPGRADE = "2019-07-01"   # date of the claims system upgrade (from the release notes)


def main():
    db = sqlite3.connect(":memory:")
    db.executescript((HERE / "legacy_extract.sql").read_text())

    print("What the code tables say 'A' means:")
    for table in ("STS_CD", "CMPL_STS_CD"):
        (desc,) = db.execute(f"SELECT STS_DESC FROM {table} WHERE STS_CD = 'A'").fetchone()
        print(f"  {table}: {desc}")

    print(f"\nWhat the data says, split at the {UPGRADE} upgrade:")
    rows = db.execute(
        """
        SELECT CASE WHEN c.CRT_DT < ? THEN 'before' ELSE 'after ' END AS era,
               COUNT(*)                                                    AS claims,
               SUM(EXISTS (SELECT 1 FROM PAY p WHERE p.CLM_NO = c.CLM_NO)) AS paid,
               SUM(EXISTS (SELECT 1 FROM DOC d WHERE d.CLM_NO = c.CLM_NO
                                                AND d.RCVD_FL = 'N'))      AS docs_outstanding
        FROM CLM c
        WHERE c.CLM_STS_CD = 'A'
        GROUP BY era
        ORDER BY era DESC
        """,
        (UPGRADE,),
    ).fetchall()
    for era, claims, paid, outstanding in rows:
        print(f"  Created {era} upgrade: {claims} claims with 'A', "
              f"{paid} paid, {outstanding} with documents outstanding")

    print("\nClaims from the quickstart:")
    for clm_no, crt, outstanding in db.execute(
        """
        SELECT c.CLM_NO, c.CRT_DT,
               (SELECT GROUP_CONCAT(d.DOC_TYPE, ', ') FROM DOC d
                 WHERE d.CLM_NO = c.CLM_NO AND d.RCVD_FL = 'N')
        FROM CLM c WHERE c.CLM_NO IN ('C-1001', 'C-1002', 'C-1003') ORDER BY c.CLM_NO
        """
    ):
        print(f"  {clm_no} (created {crt}): status 'A', outstanding: {outstanding or 'none'}")


if __name__ == "__main__":
    main()
