"""A five-minute tour of the GROUND Ontology Method on one decision:
can this Kestrel Mutual claim be auto-approved?

O - load legacy rows into the ontology's terms (the knowledge graph)
    and answer a competency question
U - the rules live in shapes.ttl
D - check every claim before the agent acts, and log the decision
"""
import hashlib
import json
import sqlite3
from pathlib import Path

from pyshacl import validate
from rdflib import Graph, Literal, Namespace, RDF, XSD
from rdflib.compare import to_canonical_graph
from rdflib.namespace import SH

HERE = Path(__file__).parent
KC = Namespace("https://example.org/kestrel#")
ID = Namespace("https://example.org/kestrel/id/")


# ---------- O: Onboard the data ----------
def load_legacy():
    db = sqlite3.connect(":memory:")
    db.executescript((HERE / "legacy.sql").read_text())
    return db


def to_graph(db):
    """Mapping spec, written as code. In production this is usually R2RML/Ontop."""
    g = Graph()
    g.bind("kc", KC)
    for mbr_id, _name in db.execute("SELECT MBR_ID, MBR_NM FROM MBR"):
        g.add((ID[mbr_id], RDF.type, KC.Member))
    for pol_no, mbr_id, eff, end in db.execute("SELECT POL_NO, MBR_ID, EFF_DT, END_DT FROM POL"):
        p = ID[pol_no]
        g.add((p, RDF.type, KC.Policy))
        g.add((p, KC.holder, ID[mbr_id]))
        g.add((p, KC.startDate, Literal(eff, datatype=XSD.date)))
        g.add((p, KC.endDate, Literal(end, datatype=XSD.date)))
    for clm_no, pol_no, svc, amt in db.execute("SELECT CLM_NO, POL_NO, SVC_DT, CLM_AMT FROM CLM"):
        c = ID[clm_no]
        g.add((c, RDF.type, KC.Claim))
        g.add((c, KC.underPolicy, ID[pol_no]))
        g.add((c, KC.serviceDate, Literal(svc, datatype=XSD.date)))
        g.add((c, KC.amount, Literal(f"{amt:.2f}", datatype=XSD.decimal)))
        # CLM_STS_CD is not mapped. Nobody has agreed what its values mean yet.
    return g


CQ1 = """
PREFIX kc: <https://example.org/kestrel#>
SELECT ?claim ?policy ?member WHERE {
    ?claim a kc:Claim ; kc:underPolicy ?policy .
    ?policy kc:holder ?member .
} ORDER BY ?claim
"""


# ---------- D: Defend the action ----------
def rules_version(shapes):
    lines = sorted(to_canonical_graph(shapes).serialize(format="nt").splitlines())
    return hashlib.sha256("\n".join(lines).encode()).hexdigest()[:12]


def check_before_act(claim_id, kg, shapes, ontology):
    """Allow, escalate or block one claim, with the reasons and the rules version."""
    _, report, _ = validate(kg, shacl_graph=shapes, ont_graph=ontology)
    focus = ID[claim_id]
    reasons = {"block": [], "escalate": []}
    for result in report.subjects(SH.focusNode, focus):
        severity = report.value(result, SH.resultSeverity)
        message = str(report.value(result, SH.resultMessage))
        reasons["block" if severity == SH.Violation else "escalate"].append(message)
    decision = "BLOCK" if reasons["block"] else "ESCALATE" if reasons["escalate"] else "ALLOW"
    return {
        "claim": claim_id,
        "decision": decision,
        "reasons": reasons["block"] + reasons["escalate"],
        "rules_version": rules_version(shapes),
    }


def main():
    ontology = Graph().parse(HERE / "ontology.ttl")
    shapes = Graph().parse(HERE / "shapes.ttl")
    kg = to_graph(load_legacy())

    print(f"Knowledge graph: {len(kg)} facts from the legacy tables\n")

    print("Competency question: which claim sits under which policy, for which member?")
    for row in kg.query(CQ1):
        print("  " + " -> ".join(str(v).split("/")[-1] for v in row))

    print("\nCheck before the agent acts:")
    log = []
    for claim_id in ["C-1001", "C-1002", "C-1003"]:
        entry = check_before_act(claim_id, kg, shapes, ontology)
        log.append(entry)
        line = f"  {claim_id}: {entry['decision']}"
        if entry["reasons"]:
            line += " - " + "; ".join(entry["reasons"])
        print(line)

    print(f"\nRules version: {log[0]['rules_version']}")
    (HERE / "decision_log.jsonl").write_text("\n".join(json.dumps(e) for e in log) + "\n")
    print("Decision log written to decision_log.jsonl")


if __name__ == "__main__":
    main()
