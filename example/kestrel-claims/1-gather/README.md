# G — Gather the questions (Kestrel Mutual)

> **New here?** Kestrel Mutual is a fictional insurer with a legacy claims database and an AI agent
> that wants to auto-approve claims. Each folder in [`example/kestrel-claims`](../) is one step of the
> [GROUND Ontology Method](../../../GROUND.md), and each runs on its own. To see the whole method in
> five minutes, start with the [quickstart](../quickstart/).

The four documents a business analyst produces before anyone opens an ontology editor,
filled in for one decision: **D-01, can this claim be auto-approved?**

![A sequence diagram: the business analyst asks three people what status code A means and gets three different answers, then queries the legacy system's code tables and profiles the claims data, ending with the owner's resolution that A means Approved before the 2019 upgrade, Awaiting documents after it, and Appealed only in the complaints system.](../../../docs/images/g-step-a-investigation.svg)

That diagram is the detective work behind `profile_status.py` below: three
people give three answers for the same code, the code tables explain one of
the disagreements, and the data — split at the system's 2019 upgrade — settles
the rest.

| File | What it is |
|---|---|
| [`decision-register.csv`](decision-register.csv) | The decisions in scope, who owns them, and what goes wrong if they are wrong |
| [`competency-questions.md`](competency-questions.md) | What the system must answer before acting, with example answers and sources |
| [`business-glossary.csv`](business-glossary.csv) | One definition and one owner per term, with the legacy names it maps from |
| [`rule-catalogue.csv`](rule-catalogue.csv) | Every rule in plain English, its policy source, owner, and what happens on breach |

The investigation into the legacy status code `'A'`:

```bash
python profile_status.py
```

```
What the code tables say 'A' means:
  STS_CD: Approved
  CMPL_STS_CD: Appealed

What the data says, split at the 2019-07-01 upgrade:
  Created before upgrade: 5 claims with 'A', 5 paid, 0 with documents outstanding
  Created after  upgrade: 6 claims with 'A', 0 paid, 6 with documents outstanding
...
```

No dependencies beyond Python's standard library. Blank versions of all four documents
are in [`/templates`](../../../templates/).
