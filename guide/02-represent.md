# R — Represent the meaning

**Purpose:** turn the agreed glossary into an ontology: the kinds of things, how they relate, and what each word means.
**Led by:** ontology engineer. **Signed off by:** domain experts, from diagrams and sentences, never from code.

## Produces

1. **Ontology modules** — classes and properties, each defined in the glossary's words.
2. **Code lists** — statuses, types and reasons as SKOS concepts.
3. **A review diagram** — what a domain expert signs off.
4. **A design decision log** — each modelling choice, the options considered and how they were tested.
5. **A glossary-to-model map** — where every glossary term lives.

## Activities

- **Model from the glossary, not the schema.** Tables are storage decisions; the glossary is meaning. Copying tables brings legacy codes and merged concepts straight into the ontology.
- **Reuse before inventing.** Check existing vocabularies (for example schema.org, gist, or your industry's reference models) before naming a new class.
- **Keep four things apart:**
  - *what something is* (a class: Claim, Policy);
  - *the role it plays* (a member, a provider);
  - *the state it is in* (a status, usually over time);
  - *how it is classified* (a code from a list).
- **Model time where the business asks about time.** If anyone will ask "what was true on date X?", a single current value is not enough.
- **Code lists are SKOS concepts, not classes.**
- **Keep legacy codes out.** Translating `'A'` is a mapping rule for O, not part of the meaning.
- **Test choices against competency questions** before committing, and record the result.
- **Review with domain experts using diagrams and plain sentences** ("A claim passes through status periods; each has a start date and, unless current, an end date").

## Roles

| Role | In R |
|---|---|
| Ontology engineer | Builds the model; runs design tests |
| Domain expert | Reviews the diagram and sentences; signs off |
| Business analyst | Checks every glossary term is covered, and every definition matches |
| Data engineer | Flags where the model and the legacy data will be hard to map |
| Architect | Agrees modules, naming and what is reused |
| Tester | Turns competency questions into query tests for O |

## Where AI helps, where people decide

- AI can propose classes and properties from the glossary, suggest existing vocabularies to reuse, and draft definitions and diagrams.
- People decide every modelling choice that changes what a question returns, and domain experts sign off the meaning.

## Done when

- Every glossary term has a home: class, property, concept, rule, or explicitly out of scope.
- Every competency question can be expressed in ontology terms.
- Every non-obvious choice has a design decision, tested against a question.
- Legacy codes are absent from the ontology.
- A domain expert has signed off the diagram.

Worked example: [`example/kestrel-claims/2-represent`](../example/kestrel-claims/2-represent/).
