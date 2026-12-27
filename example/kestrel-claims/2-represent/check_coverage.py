"""R is done when every glossary term has a home: in the ontology, in a rule,
or explicitly out of scope. This checks that every IRI the mapping names exists."""
import csv
from pathlib import Path

from rdflib import Graph, Namespace, RDF, URIRef

HERE = Path(__file__).parent
KC = Namespace("https://example.org/kestrel#")


def main():
    model = Graph()
    for f in ("kestrel-core.ttl", "kestrel-codes.ttl"):
        model.parse(HERE / f)
    defined = set(model.subjects(RDF.type, None))

    ok = True
    for row in csv.DictReader(open(HERE / "glossary-to-model.csv")):
        target = row["iri_or_note"]
        if target.startswith("kc:"):
            found = URIRef(KC[target[3:]]) in defined
            ok &= found
            mark = "ok     " if found else "MISSING"
        else:
            mark = "noted  "
        print(f"{mark} {row['glossary_term']:20} {row['modelled_as']:32} {target}")
    print("\nEvery glossary term has a home." if ok else "\nSome terms point at nothing.")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
