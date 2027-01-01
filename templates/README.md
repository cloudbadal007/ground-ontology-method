# Templates

Blank versions of the documents each GROUND step produces. Copy them into your project.

## G — Gather the questions

| Template | Purpose |
|---|---|
| [`decision-register.csv`](decision-register.csv) | Decisions in scope, owners and risk |
| [`competency-questions.md`](competency-questions.md) | Questions the system must answer, with example answers and sources |
| [`business-glossary.csv`](business-glossary.csv) | One definition, one owner, legacy names per term |
| [`rule-catalogue.csv`](rule-catalogue.csv) | Rules in plain English, with source, owner and action on breach |

A filled-in example for every template is in [`example/kestrel-claims/1-gather`](../example/kestrel-claims/1-gather/).

### G is done when

- [ ] Every in-scope decision has a named owner.
- [ ] Every decision has competency questions, each with an example answer and a source.
- [ ] Every term used in those questions is in the glossary, with one definition and one owner.
- [ ] Every legacy code a question depends on has a confirmed meaning, or a recorded reason why not.
- [ ] Every rule candidate cites a policy source and says what happens on breach.
- [ ] Open items (missing data, missing owners) are listed, not hidden.

## R — Represent the meaning

| Template | Purpose |
|---|---|
| [`design-decision.md`](design-decision.md) | One modelling choice, the options considered and how it was tested |
| [`glossary-to-model.csv`](glossary-to-model.csv) | Where each glossary term lives: class, property, concept, rule, or out of scope |

A filled-in example is in [`example/kestrel-claims/2-represent`](../example/kestrel-claims/2-represent/).

## O — Onboard the data

| Template | Purpose |
|---|---|
| [`mapping-spec.csv`](mapping-spec.csv) | Every mapping rule: source, target, transformation and approver |

A filled-in example is in [`example/kestrel-claims/3-onboard`](../example/kestrel-claims/3-onboard/).

More templates are added with each later step.
