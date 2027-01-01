# O — Onboard the data (Kestrel Mutual)

> **New here?** Kestrel Mutual is a fictional insurer with a legacy claims database and an AI agent
> that wants to auto-approve claims. Each folder in [`example/kestrel-claims`](../) is one step of the
> [GROUND Ontology Method](../../../GROUND.md), and each runs on its own. To see the whole method in
> five minutes, start with the [quickstart](../quickstart/).
>
> Earlier steps: [G](../1-gather/) found that the legacy status code `A` means *Approved* before July 2019 and
> *Awaiting documents* after it; [R](../2-represent/) built an ontology that records status as periods over time.

![Onboarding flow](onboard-flow.png)

Kestrel's legacy claims, mapped into the ontology from [R](../2-represent/). The result is the
knowledge graph: ontology plus data.

| File | What it is |
|---|---|
| [`legacy_extract.sql`](legacy_extract.sql) | The legacy extract, including one claim with no created date |
| [`profile_extract.py`](profile_extract.py) | Profiling before loading: what the mapping rules will not be able to handle |
| [`mapping-spec.csv`](mapping-spec.csv) | Every mapping rule: source, target, transformation, and who approved it |
| [`kestrel-onboard.ttl`](kestrel-onboard.ttl) | Terms added to the ontology for missing values and data issues (added, not edited) |
| [`onboard.py`](onboard.py) | Builds the knowledge graph; every fact cites the rule that produced it |
| [`cq_suite.py`](cq_suite.py) | The competency questions from G, run against the graph. O is done when they all pass |

```bash
pip install -r requirements.txt
python profile_extract.py
python onboard.py
python cq_suite.py
```

```
PASS  CQ-04    What is the status of C-1001, in business terms?
        -> Awaiting documents
...
PASS  O-check  Which claims have no known status, and why?
        -> C-0301: No information (legacy code 'A')

6 of 6 questions answered as expected.
```

`onboard.py` writes `kestrel-kg.ttl`, the materialised knowledge graph. In production the same
mapping is usually declared in R2RML and run by a virtual graph engine such as Ontop, so the data
stays in the database.
