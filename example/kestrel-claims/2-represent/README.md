# R — Represent the meaning (Kestrel Mutual)

The ontology built from the glossary agreed in [G](../1-gather/), not from the legacy tables.

![Kestrel claims ontology](kestrel-model.png)

| File | What it is |
|---|---|
| [`kestrel-core.ttl`](kestrel-core.ttl) | Classes and properties, each defined in glossary words |
| [`kestrel-codes.ttl`](kestrel-codes.ttl) | Code lists as SKOS: claim statuses and stated reasons |
| [`design-decisions.md`](design-decisions.md) | Why each modelling choice was made |
| [`glossary-to-model.csv`](glossary-to-model.csv) | Where every glossary term lives: class, property, concept, rule, or out of scope |
| [`compare_designs.py`](compare_designs.py) | Three ways to model status, tested against one business question |
| [`check_coverage.py`](check_coverage.py) | Checks every glossary term has a home in the model |

```bash
pip install -r requirements.txt
python compare_designs.py
```

```
Question: which claims were awaiting documents on 2026-06-30?
Correct answer: C-2101, C-2102

Option A  status as a class   -> C-2102           WRONG
Option B  status as a value   -> C-2102           WRONG
Option C  status as a period  -> C-2101, C-2102   correct
```
