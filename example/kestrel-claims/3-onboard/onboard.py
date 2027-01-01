"""O - Onboard the data: map Kestrel Mutual's legacy claims into the ontology.

Every fact written into the knowledge graph cites the mapping rule (mapping-spec.csv)
that produced it. Where the legacy data cannot say something, the graph records a
missing value with a stated reason instead of guessing.
"""
import sqlite3
from pathlib import Path

from rdflib import BNode, Graph, Literal, Namespace, RDF, RDFS, URIRef, XSD

HERE = Path(__file__).parent
KC = Namespace("https://example.org/kestrel#")
ID = Namespace("https://example.org/kestrel/id/")
UPGRADE = "2019-07-01"


def load_legacy():
    db = sqlite3.connect(":memory:")
    db.executescript((HERE / "legacy_extract.sql").read_text())
    return db


def missing(g, subject, prop, reason, rule, legacy=None):
    m = BNode()
    g.add((subject, KC.hasMissingValue, m))
    g.add((m, RDF.type, KC.MissingValue))
    g.add((m, KC.forProperty, prop))
    g.add((m, KC.statedReason, reason))
    g.add((m, KC.mappingRule, Literal(rule)))
    if legacy is not None:
        g.add((m, KC.legacyValue, Literal(legacy)))


def status_period(g, claim, n, status, start, rule):
    p = URIRef(f"{claim}/status/{n}")
    g.add((claim, KC.hasStatusPeriod, p))
    g.add((p, RDF.type, KC.StatusPeriod))
    g.add((p, KC.status, status))
    g.add((p, KC.mappingRule, Literal(rule)))
    if start:
        g.add((p, KC["from"], Literal(start, datatype=XSD.date)))
    return p


def onboard(db):
    g = Graph()
    g.bind("kc", KC)
    first_payment = dict(db.execute("SELECT CLM_NO, MIN(PAY_DT) FROM PAY GROUP BY CLM_NO"))

    for clm_no, svc, crt, amt, code in db.execute(
            "SELECT CLM_NO, SVC_DT, CRT_DT, CLM_AMT, CLM_STS_CD FROM CLM ORDER BY CLM_NO"):
        c = ID[f"claim/{clm_no}"]                                       # M-01
        g.add((c, RDF.type, KC.Claim))
        g.add((c, KC.serviceDate, Literal(svc, datatype=XSD.date)))     # M-02
        g.add((c, KC.amount, Literal(f"{amt:.2f}", datatype=XSD.decimal)))  # M-04
        if crt:                                                          # M-03
            g.add((c, KC.createdDate, Literal(crt, datatype=XSD.date)))
        else:
            missing(g, c, KC.createdDate, KC.NoInformation, "M-03")

        if code == "A" and crt and crt < UPGRADE:                        # M-05
            status_period(g, c, 1, KC.Approved, first_payment.get(clm_no), "M-05")
        elif code == "A" and crt:                                        # M-06
            status_period(g, c, 1, KC.AwaitingDocuments, crt, "M-06")
        elif code == "A":                                                # M-07
            missing(g, c, KC.hasStatusPeriod, KC.NoInformation, "M-07", legacy="A")
        elif code == "P":                                                # M-08
            status_period(g, c, 1, KC.Pending, crt, "M-08")
        elif code == "R":                                                # M-09
            p = status_period(g, c, 1, KC.Rejected, None, "M-09")
            missing(g, p, KC["from"], KC.NoInformation, "M-09")

        approved = code == "A" and crt and crt < UPGRADE
        if clm_no in first_payment and not approved:                     # M-11
            issue = BNode()
            g.add((c, KC.hasDataIssue, issue))
            g.add((issue, RDF.type, KC.DataIssue))
            g.add((issue, KC.mappingRule, Literal("M-11")))
            g.add((issue, KC.legacyValue, Literal(code)))

    for n, (clm_no, doc_type, rcvd) in enumerate(
            db.execute("SELECT CLM_NO, DOC_TYPE, RCVD_FL FROM DOC ORDER BY CLM_NO, DOC_TYPE"), 1):
        d = ID[f"claim/{clm_no}/document/{n}"]                           # M-10
        g.add((ID[f"claim/{clm_no}"], KC.requires, d))
        g.add((d, RDF.type, KC.RequiredDocument))
        g.add((d, RDFS.label, Literal(doc_type)))
        g.add((d, KC.received, Literal(rcvd == "Y")))
    return g


def main():
    kg = onboard(load_legacy())
    kg.serialize(HERE / "kestrel-kg.ttl", format="turtle")
    count = lambda t: len(set(kg.subjects(RDF.type, t)))
    print(f"Claims onboarded:       {count(KC.Claim)}")
    print(f"Status periods built:   {count(KC.StatusPeriod)}")
    print(f"Missing values stated:  {count(KC.MissingValue)}")
    print(f"Data issues referred:   {count(KC.DataIssue)}")
    print(f"Facts in the graph:     {len(kg)}")
    print("Written to kestrel-kg.ttl")


if __name__ == "__main__":
    main()
