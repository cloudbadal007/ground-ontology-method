"""R - Represent the meaning: three ways to model "Awaiting documents",
tested against one ordinary business question:

    "Which claims were awaiting documents on 30 June 2026?"

The same three claim histories are loaded into each design.
"""
from rdflib import Graph, Literal, Namespace, RDF, XSD

KC = Namespace("https://example.org/kestrel#")
ID = Namespace("https://example.org/kestrel/id/")

# What actually happened to three claims (fictional).
HISTORY = {
    "C-2101": [("AwaitingDocuments", "2026-06-10", "2026-07-05"),
               ("Approved",          "2026-07-05", None)],
    "C-2102": [("AwaitingDocuments", "2026-06-20", None)],
    "C-2103": [("Pending",           "2026-06-01", "2026-06-15"),
               ("Approved",          "2026-06-15", None)],
}
ON = "2026-06-30"


def current(periods):
    return next(status for status, _start, end in periods if end is None)


# Option A: status as a class. The claim *is an* AwaitingDocumentsClaim.
def design_a():
    g = Graph()
    for claim, periods in HISTORY.items():
        g.add((ID[claim], RDF.type, KC[current(periods) + "Claim"]))
    return g, """
        PREFIX kc: <https://example.org/kestrel#>
        SELECT ?claim WHERE { ?claim a kc:AwaitingDocumentsClaim }"""


# Option B: status as a property value. The claim *has* status AwaitingDocuments.
def design_b():
    g = Graph()
    for claim, periods in HISTORY.items():
        g.add((ID[claim], RDF.type, KC.Claim))
        g.add((ID[claim], KC.status, KC[current(periods)]))
    return g, """
        PREFIX kc: <https://example.org/kestrel#>
        SELECT ?claim WHERE { ?claim kc:status kc:AwaitingDocuments }"""


# Option C: status as a state over time. The claim *passes through* status periods.
def design_c():
    g = Graph()
    for claim, periods in HISTORY.items():
        g.add((ID[claim], RDF.type, KC.Claim))
        for n, (status, start, end) in enumerate(periods, 1):
            p = ID[f"{claim}-status-{n}"]
            g.add((ID[claim], KC.hasStatusPeriod, p))
            g.add((p, RDF.type, KC.StatusPeriod))
            g.add((p, KC.status, KC[status]))
            g.add((p, KC["from"], Literal(start, datatype=XSD.date)))
            if end:
                g.add((p, KC.until, Literal(end, datatype=XSD.date)))
    return g, f"""
        PREFIX kc:  <https://example.org/kestrel#>
        PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
        SELECT ?claim WHERE {{
            ?claim kc:hasStatusPeriod ?p .
            ?p kc:status kc:AwaitingDocuments ; kc:from ?start .
            OPTIONAL {{ ?p kc:until ?end }}
            FILTER (?start <= "{ON}"^^xsd:date && (!BOUND(?end) || ?end > "{ON}"^^xsd:date))
        }}"""


def main():
    truth = sorted(c for c, periods in HISTORY.items()
                   if any(s == "AwaitingDocuments" and a <= ON and (e is None or e > ON)
                          for s, a, e in periods))
    print(f"Question: which claims were awaiting documents on {ON}?")
    print(f"Correct answer: {', '.join(truth)}\n")
    for name, build in [("A  status as a class   ", design_a),
                        ("B  status as a value   ", design_b),
                        ("C  status as a period  ", design_c)]:
        g, query = build()
        got = sorted(str(r.claim).split("/")[-1] for r in g.query(query))
        verdict = "correct" if got == truth else "WRONG"
        print(f"Option {name}-> {', '.join(got) or 'none':16} {verdict}")


if __name__ == "__main__":
    main()
