# Design decisions — Kestrel Mutual claims ontology

Each decision records the options considered and why one was chosen,
so the next person doesn't reopen it without new information.

## DD-01: Claim status is a state over time, not a class or a single value

- **Question it must answer:** "Which claims were awaiting documents on 30 June?" (and every audit question like it).
- **Options:**
  - A. Status as a class (`AwaitingDocumentsClaim`): the claim *is* its status.
  - B. Status as one property value (`status = AwaitingDocuments`): the claim *has* one status.
  - C. Status as dated periods (`StatusPeriod` with `from` / `until`): the claim *passes through* statuses.
- **Tested:** `compare_designs.py`. A and B both answer with today's status, and miss C-2101, which was awaiting documents on 30 June and approved on 5 July.
- **Decision:** C. The current status is simply the period with no `until`.
- **Owner:** Head of Claims Operations (meaning), ontology engineer (model).

## DD-02: Code lists are SKOS concepts, not classes

- Statuses and stated reasons are values that are listed, labelled and defined, not kinds of thing. SKOS gives each a label, a definition and a scheme, and lets the list grow without changing the class structure.

## DD-03: Legacy codes stay out of the ontology

- `'A'` is a legacy code whose meaning depends on the created date. Translating it is a mapping rule in O (Onboard the data), not part of what a claim *means*. The ontology holds the agreed business terms only.

## DD-04: Service date and created date are separate properties

- The glossary defines them as different terms. Several rules depend on the service date; the legacy `'A'` translation depends on the created date. Merging them would break both.

## DD-05: "Appealed" is out of scope for D-01

- It belongs to the complaints system and to a different decision. It is listed in `glossary-to-model.csv` as out of scope, not silently dropped.
