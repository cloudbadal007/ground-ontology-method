# The GROUND Ontology Method

[![CI](https://github.com/cloudbadal007/ground-ontology-method/actions/workflows/ci.yml/badge.svg)](https://github.com/cloudbadal007/ground-ontology-method/actions/workflows/ci.yml)
[![Code license: MIT](https://img.shields.io/badge/code%20license-MIT-blue.svg)](LICENSE)
[![Guide license: CC BY 4.0](https://img.shields.io/badge/guide%20license-CC%20BY%204.0-lightgrey.svg)](LICENSE-DOCS.md)

**GROUND** is a six-step method for building an enterprise ontology end to
end — from the first business question to an AI agent that checks its facts
before it acts. It is built for teams who already have a legacy database, a
business analyst, a tester, and a developer wiring up AI agents, and who
need a clear answer to "who does what?" at every step.

Most ontology engineering methods stop once the ontology is published.
**GROUND ends when the agent acts.**

![The GROUND Ontology Method: two entry paths lead into G; the six steps G, R, O, U, N, D run in order; R and O together form the knowledge graph; D produces an Allow, Escalate, or Block decision; Evolve carries a policy change back through G, R, O, U and N before it reaches D again.](docs/images/ground-method-flow.svg)

| Step | What it does |
|---|---|
| **G** — Gather the questions | what must the agent know, and who decided the rule? |
| **R** — Represent the meaning | the ontology: classes, relationships, definitions |
| **O** — Onboard the data | map legacy tables into the ontology's terms |
| **U** — Uphold the rules | business rules as machine-checkable SHACL shapes |
| **N** — Negative tests | prove every rule catches the bad data it was written for |
| **D** — Defend the action | check the facts before the agent acts; log the decision |

**Evolve:** when a policy changes, it goes back to **G** and flows through every step in order.

The full reference for the method — what each step produces, who owns it,
the principles behind it, and when to use (or skip) GROUND entirely — is in
**[GROUND.md](GROUND.md)**. The story behind it, with the worked example
walked through step by step, is in the companion article: **"How to Build
an Enterprise Ontology End to End: Introducing the GROUND Ontology
Method"** — [read it on Medium](https://medium.com/@cloudpankaj/how-to-build-an-enterprise-ontology-end-to-end-introducing-the-ground-ontology-method-5e3b6bbff805?sk=c6cc4cbe685ee0fa24400149adf370e4) · [watch the video](https://youtu.be/s4q91RZLHBw). This README gets you running the
worked example in under a minute.

## Quickstart

The example is **Kestrel Mutual**, a fictional insurer with a legacy claims
database, deciding whether three pending claims can be auto-approved.

```bash
git clone https://github.com/cloudbadal007/ground-ontology-method.git
cd ground-ontology-method/example/kestrel-claims/quickstart
pip install -r requirements.txt
python run_ground.py
```

Expected output:

```
Knowledge graph: 22 facts from the legacy tables

Competency question: which claim sits under which policy, for which member?
  C-1001 -> P-77 -> M01
  C-1002 -> P-77 -> M01
  C-1003 -> P-78 -> M02

Check before the agent acts:
  C-1001: ALLOW
  C-1002: ESCALATE - The amount is above the auto-approve limit of 1,000.
  C-1003: BLOCK - The policy was not in force on the service date.

Rules version: 47584321d701
Decision log written to decision_log.jsonl
```

Now open [`shapes.ttl`](example/kestrel-claims/quickstart/shapes.ttl), change
the auto-approve limit from `1000` to something else, and run it again —
watch `C-1002`'s decision change. That's the whole point of the method: the
rule lives in one reviewable file, not inside the agent.

This exact run is checked on every push by
[`test_quickstart.py`](example/kestrel-claims/quickstart/test_quickstart.py)
and CI — see the badge above.

## G — gather the questions

Before any of that code existed, someone had to find out what the legacy
claims table's status code actually meant. [`example/kestrel-claims/1-gather`](example/kestrel-claims/1-gather/)
has the four documents a business analyst produces before anyone opens an
ontology editor — decision register, competency questions, business
glossary, rule catalogue — filled in for Kestrel, plus the investigation
that resolved one ambiguous legacy code:

```bash
cd example/kestrel-claims/1-gather
python profile_status.py
```

![A sequence diagram: the business analyst asks three people what status code A means and gets three different answers, then queries the legacy system's code tables and profiles the claims data, ending with the owner's resolution that A means Approved before the 2019 upgrade, Awaiting documents after it, and Appealed only in the complaints system.](docs/images/g-step-a-investigation.svg)

This is checked on every push by
[`test_profile.py`](example/kestrel-claims/1-gather/test_profile.py) and CI.
Blank versions of all four documents are in [`templates/`](templates/).

## Repository structure

```
README.md                        this file — the landing page
GROUND.md                        the method on one page — the spec
LICENSE                          MIT, covers all code
LICENSE-DOCS.md                  CC BY 4.0, covers the method and written guide
guide/                           one detailed chapter per step (added with each article)
  01-gather.md                  G — what it produces, who owns it, done-when
  02-represent.md               R — modelling from the glossary, design tests, done-when
  03-onboard.md                 O — mapping legacy data, missing values, the CQ suite, done-when
templates/                       reusable artifacts — decision register, rule catalogue, etc.
docs/
  images/
    ground-method-flow.svg       the flow diagram at the top of this README
    g-step-a-investigation.svg   sequence diagram: resolving one legacy status code
example/
  kestrel-claims/
    1-gather/                   G — the four documents, filled in for Kestrel
      decision-register.csv
      competency-questions.md
      business-glossary.csv
      rule-catalogue.csv
      legacy_extract.sql        a wider legacy extract, used to profile status code 'A'
      profile_status.py         the investigation into what 'A' really means
      test_profile.py           N — fails if the profiling output drifts from expected
      expected_output.txt       the output test_profile.py checks against
    2-represent/                R — the ontology, built from the glossary, not the schema
      kestrel-core.ttl          classes and properties, defined in glossary words
      kestrel-codes.ttl         code lists as SKOS: claim statuses and stated reasons
      design-decisions.md       why each modelling choice was made
      glossary-to-model.csv     where every glossary term lives in the model
      compare_designs.py        three ways to model status, tested against one question
      check_coverage.py         checks every glossary term has a home
      test_represent.py         N — fails if either output drifts from expected
      kestrel-model.png         the model diagram
    3-onboard/                  O — legacy data mapped into the ontology: the knowledge graph
      legacy_extract.sql        the legacy extract, including a claim with no created date
      profile_extract.py        profiling before loading
      mapping-spec.csv          every mapping rule, with its approver
      kestrel-onboard.ttl       terms added for missing values and data issues
      onboard.py                builds the knowledge graph; every fact cites its rule
      cq_suite.py               the competency questions, run against the graph
      test_onboard.py           N — fails if any output drifts or a question fails
      onboard-flow.png          the onboarding flow diagram
      onboard-flow.svg          the same diagram as an editable SVG
    quickstart/
      legacy.sql                 the legacy database the method starts from
      ontology.ttl               R — the ontology (OWL/RDFS)
      shapes.ttl                 U — the business rules as SHACL shapes
      run_ground.py              O + D — maps the data and checks each claim
      test_quickstart.py         N — fails if the output drifts from expected
      expected_output.txt        the output test_quickstart.py checks against
.github/
  workflows/ci.yml               runs the quickstart, gather, represent and onboard examples, and their tests, on every push/PR
```

## The six steps, briefly

| Step | Produces | Owner |
|---|---|---|
| **G** — Gather the questions | Decision register, competency questions, glossary, rule catalogue | Business analyst |
| **R** — Represent the meaning | The ontology | Ontology engineer + domain expert review |
| **O** — Onboard the data | Mapping spec, populated knowledge graph | Data engineer |
| **U** — Uphold the rules | SHACL shapes with human-readable messages | Ontology engineer |
| **N** — Negative tests | A must-fail test suite, run in CI | Tester |
| **D** — Defend the action | Allow / escalate / block, logged with the rules version | Developer |

GROUND needs exactly one specialist role — the ontology engineer. Everyone
else applies work they already know (user stories, migrations, boundary
testing, service contracts) to meaning instead of to a database schema. Full
detail, definitions of done, the two entry paths (from scratch, or from a
legacy system), and the eight principles behind the method are in
**[GROUND.md](GROUND.md)**.

## The article series

This repository is the companion code for a 12-part series on Medium. Each
title below links out once that part is published.

1. [The GROUND Ontology Method end to end](https://medium.com/@cloudpankaj/how-to-build-an-enterprise-ontology-end-to-end-introducing-the-ground-ontology-method-5e3b6bbff805?sk=c6cc4cbe685ee0fa24400149adf370e4) · [video](https://youtu.be/s4q91RZLHBw)
2. [G — Gather the questions](https://medium.com/@cloudpankaj/where-every-ontology-project-really-starts-the-questions-not-the-classes-ef838ae2eb13?sk=fa8475f10a6614fff6cdc92aa66afeb9) (chapter: [guide/01-gather.md](guide/01-gather.md), example: [1-gather](example/kestrel-claims/1-gather/))
3. [R — Represent the meaning](https://medium.com/@cloudpankaj/design-your-ontology-from-the-business-glossary-not-the-database-schema-889a6e81d8c7?sk=ecfdfd86f04af2d5a1ce374741d73d14) · [video](https://youtu.be/Tgn7LXLvW9k) (chapter: [guide/02-represent.md](guide/02-represent.md), example: [2-represent](example/kestrel-claims/2-represent/))
4. [O — Turning a legacy database into a knowledge graph](https://medium.com/@cloudpankaj/legacy-database-to-knowledge-graph-what-to-do-when-the-honest-answer-is-we-dont-know-c491d6c8d979?sk=65fd627652e45d27c368f18418c39452) (chapter: [guide/03-onboard.md](guide/03-onboard.md), example: [3-onboard](example/kestrel-claims/3-onboard/))
5. U — Writing business rules your AI agent can't skip
6. N — How to test an ontology and its rules
7. D — Connecting your AI agent to the knowledge graph
8. GROUND at scale — handling millions of events without slowing the agent
9. Evolve — when the rules change
10. Roles and RACI for enterprise ontology teams
11. Converting a legacy system into an ontology
12. The mistakes that sink enterprise ontology projects

Related reading:

- [Building Your First Ontology: A Hands-On Tutorial](https://medium.com/@cloudpankaj/building-your-first-ontology-a-hands-on-tutorial-2cdd08bc2e02?sk=746bb9bf94aa66b5947afed2878ef17b) — where this series started
- [Ontology, Knowledge Graph or Semantic Layer? None of Them Stops Your AI Agent Acting on Bad Data](https://medium.com/@cloudpankaj/ontology-knowledge-graph-or-semantic-layer-none-of-them-stops-your-ai-agent-acting-on-bad-data-3a437c15fa64)
- [Building Your First SHACL Shape for AI Agents: A Hands-On Tutorial](https://medium.com/@cloudpankaj/building-your-first-shacl-shape-for-ai-agents-a-hands-on-tutorial-bd7eac112746)
- [Treat Your SHACL Shapes Like Code: Tests That Must Always Fail](https://medium.com/@cloudpankaj/treat-your-shacl-shapes-like-code-tests-that-must-always-fail-1d38963c4e02)
- [The Enterprise AI Ontology Roadmap](https://medium.com/@cloudpankaj/the-enterprise-ai-ontology-roadmap-30-articles-4-learning-tracks-and-where-to-start-22efc17bb026)

## Built with

[RDFLib](https://github.com/RDFLib/rdflib) for RDF/OWL graphs, and
[pySHACL](https://github.com/RDFLib/pySHACL) to validate the SHACL shapes
that encode the business rules.

## Contributing

Issues and pull requests are welcome — corrections to the method, a bug in
the quickstart, a new worked example, or a template from your own project.
See [CONTRIBUTING.md](CONTRIBUTING.md). This project follows a
[Code of Conduct](CODE_OF_CONDUCT.md).

## Citing this work

If you use GROUND in a paper, course, or internal playbook, see
[CITATION.cff](CITATION.cff) for a ready-to-use citation.

## License

- **Method and written guide** ([GROUND.md](GROUND.md), this README, and
  anything in `guide/` or `templates/`): [CC BY 4.0](LICENSE-DOCS.md) — use
  it, adapt it, teach it, with credit.
- **Code** (everything under `example/`, plus CI configuration):
  [MIT](LICENSE).
- **The Medium article series** is not covered by either license above and
  carries its own copyright.

## Author

**Pankaj Kumar** — GitHub: [@cloudbadal007](https://github.com/cloudbadal007)
· Substack: [badalaiworld.substack.com](https://badalaiworld.substack.com)
· X: [@CloudyPankaj](https://x.com/CloudyPankaj) · YouTube:
[@thecivicstack](https://youtube.com/@thecivicstack) · LinkedIn:
[pankaj-kumar-551b52a](https://www.linkedin.com/in/pankaj-kumar-551b52a/)
