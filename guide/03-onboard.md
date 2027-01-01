# O — Onboard the data

**Purpose:** connect existing data to the ontology, so the competency questions from G can be answered from real data.
**Led by:** data engineer. **Signed off by:** the business owner, for every rule that interprets meaning.

![Onboarding flow](../example/kestrel-claims/3-onboard/onboard-flow.png)

## Produces

1. **A profiling report** — what the data contains that the rules will not handle.
2. **A mapping spec** — every rule from source to target: transformation, handling of missing or ambiguous values, and who approved it.
3. **The knowledge graph** — materialised (loaded into a graph store) or virtual (mapped over the live database).
4. **A competency question suite** — every question from G as a query with its expected answer. It becomes the regression suite for every later change.

## Activities

- **Profile before mapping.** Look for empty fields, contradictions (paid but not approved), and codes missing from code tables. Every finding becomes a mapping rule or a referral to an owner.
- **Use stable business keys for identifiers.** One legacy row, one identifier, built from the key the business already uses.
- **Translate legacy codes with explicit, owner-approved rules.** A code whose meaning depends on context (a date, a system) gets a rule that says so.
- **Never guess.** When the data cannot say something, record a missing value with a stated reason (for example from the ISO 21090 / HL7 null flavours) and keep the legacy value as evidence.
- **Don't fix contradictions silently.** Record them as data issues and refer them to the owner.
- **Rebuild only the history the evidence supports.** Legacy systems that overwrote status cannot give back history they never kept. Reconstruct what the evidence supports, mark what it doesn't, and record events from go-live onwards.
- **Record provenance.** Every fact cites the mapping rule that produced it.
- **Add to the ontology, don't edit it.** Terms needed for onboarding (missing values, data issues) are added alongside the model.
- **Choose materialised or virtual deliberately.** Copying into a graph store is simple and fast to query; mapping over the live database (R2RML, Ontop) avoids copies and synchronisation.

## Roles

| Role | In O |
|---|---|
| Data engineer | Profiles, writes the mapping spec and the load or virtual mapping |
| Business owner | Approves every rule that interprets meaning; resolves data issues |
| Business analyst | Turns competency questions into expected answers |
| Ontology engineer | Adds terms needed for onboarding, without editing the core |
| Tester | Owns the competency question suite as a regression suite |
| Architect | Decides materialised or virtual, and refresh frequency |

## Where AI helps, where people decide

- AI can draft mapping rules from schemas and samples, suggest profiling checks, and generate R2RML from a mapping spec.
- People approve every rule that interprets meaning, decide what happens to ambiguous values, and resolve data issues.

## Done when

- Every competency question returns its expected answer on real data.
- Every mapping rule is in the spec, with an approver for every interpretation.
- Every value the data cannot supply is recorded as missing, with a stated reason.
- Every contradiction found in profiling is either mapped by a rule or referred to an owner.

Worked example: [`example/kestrel-claims/3-onboard`](../example/kestrel-claims/3-onboard/). Template: [`templates/mapping-spec.csv`](../templates/mapping-spec.csv).
