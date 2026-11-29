# Kestrel Mutual quickstart

A five-minute, runnable tour of the GROUND Ontology Method on one decision:
**can this claim be auto-approved, or must a person look at it?**

Kestrel Mutual is a fictional insurer. Everything here — the schema, the
claims, the policy numbers — is invented for this example.

## Files, mapped to GROUND steps

| File | GROUND step | What it is |
|---|---|---|
| [`legacy.sql`](legacy.sql) | — | The legacy claims database this example starts from. Column names are kept as cryptic as the real thing usually is. |
| [`ontology.ttl`](ontology.ttl) | **R** — Represent the meaning | The ontology: `Member`, `Policy`, `Claim`, and the properties that relate them, each with a business definition. |
| [`run_ground.py`](run_ground.py) | **O** — Onboard the data, **D** — Defend the action | Maps the legacy rows into the ontology's terms (`to_graph`), answers a competency question, and checks each claim before acting (`check_before_act`). |
| [`shapes.ttl`](shapes.ttl) | **U** — Uphold the rules | Two of Kestrel's rules as SHACL shapes, each with a message a person can read and a severity (block vs. escalate). |
| [`test_quickstart.py`](test_quickstart.py) | **N** — Negative tests | Fails if the script's output drifts from `expected_output.txt` — the same check CI runs on every push. |
| [`expected_output.txt`](expected_output.txt) | — | The output `test_quickstart.py` checks against. |

G (Gather the questions) isn't a file here — it's the two rules described in
the comments of `shapes.ttl`, each citing a (fictional) policy source, and
the competency question hard-coded as `CQ1` in `run_ground.py`. In a real
project it would be a decision register and rule catalogue written before
any of these files existed. See the companion article — [ADD MEDIUM ARTICLE
LINK] — for the full step-by-step reference, including what `G` and `Evolve`
look like in practice.

## Run it

```powershell
pip install -r requirements.txt
python run_ground.py
```

You should see three claims decided:

```
C-1001: ALLOW
C-1002: ESCALATE - The amount is above the auto-approve limit of 1,000.
C-1003: BLOCK - The policy was not in force on the service date.
```

Then run the check that CI runs:

```powershell
python test_quickstart.py
```

## Things to try

- **Change the limit.** Open `shapes.ttl`, change `sh:maxInclusive 1000` to
  a different number, and re-run `run_ground.py`. Watch `C-1002`'s decision
  change. The rule lives in one file you can read and review — not inside
  the agent.
- **Look at what's *not* mapped.** `legacy.sql` has a `CLM_STS_CD` column
  that `to_graph()` in `run_ground.py` deliberately never touches. Every
  claim in the sample data carries the same code (`A`), and three different
  people at a real Kestrel Mutual would tell you three different things it
  means. That's the point: no mapping, rule, or agent should touch a column
  until its meaning is settled and agreed — see Chapter 8 of [Part 1 of the
  article series](../../../README.md#the-article-series).
- **Break a rule on purpose.** Edit a date in `legacy.sql` so a claim's
  service date falls outside its policy's coverage window, and confirm
  `run_ground.py` now blocks it. That's the kind of case `test_quickstart.py`
  and a real negative-test suite (step N) are built to protect.

## Rules version

Each run prints a short hash (`rules_version`) computed from `shapes.ttl`.
It changes whenever a shape changes, and every entry in `decision_log.jsonl`
is tagged with it — so a decision can always be traced back to the exact
rules that produced it.
