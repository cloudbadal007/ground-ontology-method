# G — Gather the questions

**Purpose:** agree what must be decided and what must be known, before anything is modelled.
**Led by:** business analyst. **Signed off by:** the business owner of each decision.

## Produces

1. **Decision register** — each decision an agent will make or support: ID, owner, who acts on it, risk if wrong.
2. **Competency questions (CQs)** — the questions the system must answer to make each decision, each with an example answer and the source that proves it.
3. **Business glossary** — one definition and one owner per term, with synonyms and legacy names.
4. **Rule catalogue** — each rule in plain English, citing its policy source, with an owner and the action on breach (block, escalate, log).

## Activities

- Start from decisions, not data. List the decisions first; ask what must be known to make each one.
- Interview the people who own, perform and handle exceptions to each decision. Where they disagree, record every answer.
- For legacy systems, mine the existing system: screens, reports, code tables, release notes, undocumented validations, stored procedures.
- Profile the data to test what people say. Where code tables and people disagree, the data usually decides.
- Give missing values a stated reason from a fixed list (for example, ISO 21090 null flavours: not asked, asked but unknown, not applicable, invalid). A blank must never mean "fine".
- Record open items honestly: a question nobody can answer yet, or a rule with no owner, is a finding.

## Roles

| Role | In G |
|---|---|
| Business owner | Decides meanings and rules when people disagree; signs off |
| Business analyst | Runs interviews, writes the four documents |
| Domain experts | Give answers, examples and exceptions |
| Data engineer | Profiles legacy data to confirm or disprove meanings |
| Tester | Starts collecting example cases for later must-fail tests |
| Ontology engineer | Listens; flags terms that will be hard to model |

## Where AI helps, where people decide

- AI can draft candidate questions, glossary entries and rule candidates from policy documents, and suggest profiling queries.
- People decide what each term means, who owns it, and which rules apply. Every AI draft is confirmed by a named owner.

## Done when

- Every in-scope decision has a named owner.
- Every decision has CQs with example answers and sources.
- Every term in those CQs is defined and owned.
- Every legacy code a CQ depends on has a confirmed meaning, or a recorded reason why not.
- Every rule candidate cites a source and states the action on breach.
- Open items are listed.

Worked example: [`example/kestrel-claims/1-gather`](../example/kestrel-claims/1-gather/), including a
[sequence diagram of the investigation](../docs/images/g-step-a-investigation.svg) into one legacy
status code. Templates: [`templates/`](../templates/).
