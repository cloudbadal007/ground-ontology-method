# The GROUND Ontology Method

**An open method for building enterprise ontologies end to end: from a
business question to an AI agent that checks its facts before it acts.**

Version 0.2 · Licensed under [CC BY 4.0](LICENSE-DOCS.md) · Author: Pankaj Kumar

This file is the method itself — the spec you follow, cite, and adapt. It is
not the story of how it came to be; that's the [Medium article series](README.md#the-article-series).
If you only read one page before starting a GROUND project, read this one.

## Contents

- [Why it exists](#why-it-exists)
- [The six steps](#the-six-steps)
- [The shared core](#the-shared-core)
- [Evolve](#evolve)
- [Two entry paths](#two-entry-paths)
- [Roles](#roles)
- [Principles](#principles)
- [Anti-patterns](#anti-patterns)
- [When not to use it](#when-not-to-use-it)
- [Fitting into delivery](#fitting-into-delivery)
- [How GROUND relates to existing ontology methods](#how-ground-relates-to-existing-ontology-methods)
- [The worked example](#the-worked-example)
- [Repository layout](#repository-layout)
- [Citing GROUND](#citing-ground)
- [Changelog](#changelog)

## Why it exists

Established ontology engineering methods — [Ontology Development
101](https://protege.stanford.edu/publications/ontology_development/ontology101-noy-mcguinness.html),
METHONTOLOGY, the NeOn Methodology, eXtreme Design, [SAMOD](https://essepuntato.it/samod/),
and LOT (Linked Open Terms) — explain how to build a good ontology. They end
when the ontology is published.

Enterprise teams need to go further: connect the ontology to the systems
they already run, turn policy into rules, test those rules, and make AI
agents use them before acting. GROUND covers that whole path, and names who
does what at each step.

> Existing methods end when the ontology is published. GROUND ends when the
> agent acts.

GROUND reuses established ideas — competency questions, design patterns,
[R2RML](https://www.w3.org/TR/r2rml/), [SHACL](https://www.w3.org/TR/shacl/),
test-first delivery — and puts them in one sequence a delivery team can
staff, estimate, and run.

## The six steps

Run all six for **one business decision at a time**, then repeat for the
next decision.

| Step | Purpose | Produces | Led by | Done when |
|---|---|---|---|---|
| **G** — Gather the questions | Agree what must be decided and known | Decision register, competency questions (CQs), business glossary, rule candidates with policy sources | Business analyst | Every in-scope decision has CQs with example answers; every term is defined and owned; every rule cites a source |
| **R** — Represent the meaning | Model the agreed terms on top of the shared core | Ontology modules extending the core, review diagram, design decision log | Ontology engineer | Every CQ can be expressed in ontology terms; every new class or property connects to the core; the domain expert has signed off |
| **O** — Onboard the data | Connect existing data to the model | Mapping spec, load or virtual mapping, CQ query suite | Data engineer | Every CQ query returns its expected answer on real data |
| **U** — Uphold the rules | Make the rules checkable | Rule catalogue, SHACL shapes with business-language messages | Ontology engineer, with the BA writing messages | Every rule candidate is implemented, deferred or rejected, with the reason recorded |
| **N** — Negative tests | Prove the rules catch what they should, and that changes break nothing | Must-fail and must-pass cases, CQ regression suite, traceability matrix, CI, rules version | Tester | CI is green; every rule has at least one must-fail case; every earlier CQ still returns its expected answer |
| **D** — Defend the action | Check before the agent acts | Pre-action check (allow / escalate / block), decision log, escalation routes, monitoring | Developer, with the architect | No in-scope action can run without a logged check |

Each step has a minimal, runnable illustration in
[`example/kestrel-claims/quickstart`](example/kestrel-claims/quickstart) —
see [its README](example/kestrel-claims/quickstart/README.md) for which file
is which step. In production, O is usually declared with R2RML or a tool
like Ontop rather than hand-written code, and G produces documents (a
decision register, a rule catalogue), not code at all.

## The shared core

GROUND grows one decision at a time, but every slice builds on **one shared
enterprise core**: a small, slow-changing set of concepts every slice reuses
(for example party, agreement, event, document, status, money, place). Reuse
an existing upper or enterprise ontology such as
[gist](https://www.semanticarts.com/gist/) where it fits, rather than
inventing one.

- **Questions scope the slice, not the model.** Competency questions decide
  what a slice needs. They never justify a separate model.
- **Every new class or property connects to the core,** as a subclass, a
  subproperty, or a relationship to a core concept. A class that connects to
  nothing is an island.
- **The core has its own owner and a slower change cadence** than the
  slices built on it.
- **Make it a test:** CI fails if a slice adds a class or property that does
  not connect to the core.

## Evolve

When a policy or the business changes, start again at **G**. Update the rule
candidate, then the model, shapes, tests, and version — in that order.

- **Add, don't edit.** Prefer adding classes, properties and concepts over
  changing existing ones. Deprecate (for example with `owl:deprecated`)
  before deleting, and never reuse a retired name for a new meaning.
- **Every earlier question is a contract.** The CQ query suite from O runs
  as a regression suite: a change that makes an earlier question return a
  different answer cannot be released unless the business owner has agreed
  the new answer.
- **Version everything.** The ontology and the shapes carry version numbers,
  and every decision the agent logs records the versions that made it.
- **Name a steward** for each module, and for the core.

**The knowledge graph** is what you have after R and O: ontology plus data.
U, N, and D keep it trustworthy enough to act on.

## Two entry paths

- **From scratch.** Questions come from the people who own the decision;
  rules come from current policy documents.
- **From a legacy system.** Questions and rules are also mined from what the
  system already does: screens, reports, code tables, undocumented
  validations, and stored procedures. O maps existing tables instead of
  designing new storage. **Don't copy the schema into the ontology table by
  table** — that's the most common and most expensive mistake on this path.

In both paths, **top-down and bottom-up work together.** Candidate models
drafted automatically, or by AI, from existing schemas and data are a
legitimate input to R and give breadth quickly. Competency questions give
focus. Named owners approve every meaning: data can show how a code is used,
but it cannot decide what the code means.

## Roles

| Role | Main responsibility |
|---|---|
| Business owner | Accountable for each decision and its rules |
| Domain expert | Reviews meaning (G, R, U) in plain language, never in code |
| Business analyst | Runs G; writes rule messages in U |
| Ontology engineer | Builds the model (R) and shapes (U) |
| Data engineer | Owns mappings and data quality (O) |
| Tester | Owns must-fail and must-pass tests and traceability (N) |
| Developer | Integrates the pre-action check and decision log (D) |
| Solution architect | Decides where each rule is enforced, materialized vs. virtual data, latency budgets |
| Data steward | Owns modules over time (Evolve) |

Only the **ontology engineer** is a specialist role — everyone else applies
work they already know (user stories, migrations, boundary-value testing,
service contracts) to meaning instead of to a database schema. Keep the rule
author and the tester separate: the person who writes a rule should not be
the only one who decides it's been proven.

## Principles

1. **Decisions first.** Model only what an in-scope decision needs.
2. **Meaning is owned.** Every term and rule has a named owner and a source.
3. **One slice at a time, on one shared core.** The ontology grows with
   each decision, and every slice extends the same core. Questions scope
   the slice, not the model.
4. **Rules are code.** Shapes are versioned, reviewed, and tested like any
   other code.
5. **Test what must fail.** A rule without a failing test is not proven.
6. **Check before acting, log every check.** Each decision records the
   rules version that made it.
7. **Enforce each rule in the cheapest layer.** Write it once, then check it
   at ingest, in the stream, or before the action — whichever is cheapest
   and still correct.
8. **AI drafts, people decide.** AI can draft questions, models, mappings,
   and shapes. Owners decide meaning, and tests prove the result.
9. **Record events, derive states.** For anything that changes over time,
   record what happened and when, and derive the current state from that
   history. Never overwrite a fact someone may later ask about. Where it
   matters, keep both when something was true and when it was recorded.
10. **Add, don't edit.** Change the model by adding and deprecating, and
    prove every change against the earlier questions before release.

## Anti-patterns

- **Islands.** Each project builds its own ontology from its own questions,
  with nothing shared. Fix: the shared core, and a CI check for
  unconnected classes.
- **Schema copying.** Tables become classes and legacy codes become values,
  so old ambiguities gain the authority of "the ontology says so". Fix:
  model from the glossary; translate legacy codes in O.
- **Overwritten state.** A status stored as one current value cannot answer
  "what was true on that date?". Fix: record events or dated periods.
- **Editing in place.** Renaming or redefining existing terms silently
  changes the answers to earlier questions. Fix: add, deprecate, and run the
  CQ regression suite.
- **Ownerless meaning.** Terms or rules without a named owner. Fix: no term
  or rule enters the model without one.

## When not to use it

- Your agent calls a handful of tools governed only by role and amount
  limits — a policy engine such as [Cedar](https://www.cedarpolicy.com/) or
  [OPA](https://www.openpolicyagent.org/) is enough.
- No automated decision depends on the data.
- Nobody owns the decision. Resolve ownership first; G will surface the gap
  if you try to skip this.

## Fitting into delivery

- **Backlog item:** one decision.
- **Definition of ready:** G complete for that decision — its questions have
  example answers and its rules cite a source.
- **Inside the sprint:** model, map, rules, and tests for that slice.
- **Definition of done:** CQ queries pass against real data, every rule has
  a must-fail test, CI is green, and the agent calls the check with logging
  on.
- **Waterfall programs:** G and R map to requirements and design sign-off; N
  maps to test exit criteria.

GROUND looks sequential within one decision, and it is. Across a project it
is not — the ontology grows slice by slice, which is the main reason
enterprise ontology programs stall when they try to design it all up front.

## How GROUND relates to existing ontology methods

GROUND is not a replacement for established ontology engineering methods —
it picks up where they leave off and carries the result through data
integration, rule enforcement, testing, and agent governance.

| Method | Focus | Where GROUND differs |
|---|---|---|
| [Ontology Development 101](https://protege.stanford.edu/publications/ontology_development/ontology101-noy-mcguinness.html) | Classic step-by-step guide to building an ontology | GROUND treats this as step R, one of six, and connects it to live data and rule enforcement |
| METHONTOLOGY / NeOn | Lifecycle and reuse of existing ontologies | GROUND makes legacy-system conversion the main enterprise path and carries it through to rule enforcement and agent checks |
| eXtreme Design / [SAMOD](https://essepuntato.it/samod/) | Agile, test-driven ontology design | GROUND extends testing (step N) to the SHACL rule layer, not just the schema |
| LOT (Linked Open Terms) | Requirements through publication and maintenance | GROUND's Evolve loop plays a similar role, extended to include agent-facing enforcement |

See [OntoCommons' review of ontology engineering methodologies](https://zenodo.org/records/10890090)
for a broader survey of this landscape, including NeOn and LOT.

## The worked example

Every step above is demonstrated end to end with a worked example:
**Kestrel Mutual**, a fictional insurer with a legacy claims database,
deciding whether a claim can be auto-approved. It lives in
[`example/kestrel-claims/`](example/kestrel-claims/) and its quickstart runs
in under a minute — see the [repository README](README.md#quickstart) for
the exact commands.

## Repository layout

This repository separates the story from the spec from the detail:

- **[README.md](README.md)** — the landing page: what GROUND is, the
  quickstart, and links to the articles.
- **GROUND.md** (this file) — the method on one page.
- **[`guide/`](guide/)** — one detailed chapter per step, added as each
  article in the series is published.
- **[`templates/`](templates/)** — reusable artifacts (a competency
  question template, a rule catalogue, a decision register) teams can copy
  into their own projects, added alongside the guide chapters that need
  them.

## Citing GROUND

> Kumar, P. (2026). *The GROUND Ontology Method*.
> https://github.com/cloudbadal007/ground-ontology-method

A machine-readable citation is also available via [CITATION.cff](CITATION.cff).
Use, adapt, and teach the method under [CC BY 4.0](LICENSE-DOCS.md), with
credit.

## Changelog

- **0.2** — Added the shared core and "questions scope the slice, not the
  model"; principles 9 (record events, derive states) and 10 (add, don't
  edit); the CQ regression suite in N and Evolve; top-down and bottom-up as
  joint inputs to R; an anti-patterns section. Prompted by practitioner
  feedback on the risk of disconnected, application-specific models.
- **0.1** — First published version.
