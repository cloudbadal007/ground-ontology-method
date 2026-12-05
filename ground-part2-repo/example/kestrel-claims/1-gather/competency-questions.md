# Competency questions — D-01: Can this claim be auto-approved?

Each question is something the system must be able to answer before the agent acts.
Each has an example answer from real (here: fictional) data and the source that proves it.

| ID | Question | Example answer | Source | Rule |
|---|---|---|---|---|
| CQ-01 | Which policy is this claim under, and who holds it? | C-1001 → P-77 → member M01 | CLM.POL_NO, POL.MBR_ID | — |
| CQ-02 | Was that policy in force on the service date? | C-1003: no. Policy ended 2025-12-31; service on 2026-09-20 | POL.EFF_DT, POL.END_DT, CLM.SVC_DT | RULE-01 |
| CQ-03 | Is the claim amount within the auto-approve limit? | C-1002: no. 4200 is above 1000 | CLM.CLM_AMT; Claims Policy 7.1 | RULE-03 |
| CQ-04 | What is the claim's status, in agreed business terms? | C-1001: Awaiting documents (legacy 'A', created after the 2019 upgrade) | CLM.CLM_STS_CD, CLM.CRT_DT; glossary | RULE-05 |
| CQ-05 | Which required documents are still outstanding? | C-1002: Specialist report | DOC.RCVD_FL | RULE-05 |
| CQ-06 | Has a claim for the same policy, service date and amount already been paid? | C-1001: no | CLM, PAY | RULE-06 |
| CQ-07 | Is the procedure covered by the plan version in effect on the service date? | Not answerable yet: plan versions are not in the extract | — (open) | RULE-02 |
| CQ-08 | Was the provider suspended on the service date? | Not answerable yet: no owner for provider data | — (open) | RULE-04 |

An honest "not answerable yet" is a result. It tells the team what data and which owner
are missing before anyone builds a model that assumes them.
