"""O is done when every competency question returns its expected answer on real data.

Each question from G (competency-questions.md), run against the onboarded knowledge graph.
Exits with code 1 if any answer differs from what the business expects.
"""
import sys
from pathlib import Path

from rdflib import Graph

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from onboard import load_legacy, onboard  # noqa: E402

PREFIXES = """
PREFIX kc:   <https://example.org/kestrel#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
PREFIX xsd:  <http://www.w3.org/2001/XMLSchema#>
"""

CURRENT_STATUS = """
SELECT ?answer WHERE {{
    ?claim kc:hasStatusPeriod ?p .
    ?p kc:status ?s . ?s skos:prefLabel ?answer .
    FILTER NOT EXISTS {{ ?p kc:until ?end }}
    FILTER (STRENDS(STR(?claim), "/{claim}"))
}}"""

QUESTIONS = [
    ("CQ-04", "What is the status of C-1001, in business terms?",
     CURRENT_STATUS.format(claim="C-1001"), ["Awaiting documents"]),
    ("CQ-04", "What is the status of C-0104, in business terms?",
     CURRENT_STATUS.format(claim="C-0104"), ["Approved"]),
    ("CQ-05", "Which required documents are outstanding for C-1002?", """
SELECT ?answer WHERE {
    ?claim kc:requires ?d . ?d kc:received false ; rdfs:label ?answer .
    FILTER (STRENDS(STR(?claim), "/C-1002"))
}""", ["Specialist report"]),
    ("R-test", "Which claims were awaiting documents on 30 June 2024?", """
SELECT ?answer WHERE {
    ?claim kc:hasStatusPeriod ?p .
    ?p kc:status kc:AwaitingDocuments ; kc:from ?start .
    OPTIONAL { ?p kc:until ?end }
    FILTER (?start <= "2024-06-30"^^xsd:date && (!BOUND(?end) || ?end > "2024-06-30"^^xsd:date))
    BIND (STRAFTER(STR(?claim), "/claim/") AS ?answer)
}""", ["C-0201", "C-0202", "C-0203"]),
    ("O-check", "Which claims have no known status, and why?", """
SELECT ?answer WHERE {
    ?claim kc:hasMissingValue ?m .
    ?m kc:forProperty kc:hasStatusPeriod ; kc:statedReason ?r ; kc:legacyValue ?legacy .
    ?r skos:prefLabel ?reason .
    BIND (CONCAT(STRAFTER(STR(?claim), "/claim/"), ": ", ?reason, " (legacy code '", ?legacy, "')") AS ?answer)
}""", ["C-0301: No information (legacy code 'A')"]),
    ("O-check", "Which claims carry a data issue for the owner to resolve?", """
SELECT ?answer WHERE {
    ?claim kc:hasDataIssue ?i . ?i kc:legacyValue ?legacy .
    BIND (CONCAT(STRAFTER(STR(?claim), "/claim/"), ": paid, but legacy status '", ?legacy, "'") AS ?answer)
}""", ["C-0204: paid, but legacy status 'P'"]),
]


def main():
    kg = onboard(load_legacy())
    for f in ("../2-represent/kestrel-codes.ttl",):
        kg.parse(HERE / f)
    failures = 0
    for cq_id, question, query, expected in QUESTIONS:
        got = sorted(str(r.answer) for r in kg.query(PREFIXES + query))
        ok = got == sorted(expected)
        failures += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {cq_id:8} {question}")
        print(f"        -> {', '.join(got) or 'nothing'}")
        if not ok:
            print(f"        expected: {', '.join(expected)}")
    print(f"\n{len(QUESTIONS) - failures} of {len(QUESTIONS)} questions answered as expected.")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
