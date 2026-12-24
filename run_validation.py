#!/usr/bin/env python3
"""Reproduces the IoMT-o evaluation without Protege.
Loads IoMT-o.owl (asserted facts only), applies the rules S1-S4 as SPARQL
updates (rules/*.ru), then runs the competency questions Q1-Q7 (queries/*.rq)
and compares the answers with the expected ones.
Usage: pip install rdflib ; python run_validation.py"""
import glob, os, rdflib
here = os.path.dirname(os.path.abspath(__file__))
g = rdflib.Graph(); g.parse(os.path.join(here, "IoMT-o.owl"), format="xml")
print("Asserted triples:", len(g))
def run_rules():
    for name in ["S2_implements", "S3_applicableFor", "S1_used_for", "S4_recommendedFor"]:
        before = len(g)
        g.update(open(os.path.join(here, "rules", name + ".ru")).read())
        print(f"  rule {name}: +{len(g)-before} triples")
run_rules()
def short(x): return str(x).split("#")[-1].split("/")[-1]
EXPECTED = {
 "Q1": {("WearableBracelet",)},
 "Q2": {("GeneralHospital", "DiabetesMonitoringService", "GlucoseMonitor")},
 "Q3": {("FallDetectionService",), ("MovementClassificationService",), ("OxygenMonitoringService",)},
 "Q4": {("DOID_535",), ("DOID_1826",), ("DOID_3083",)},
 "Q5": {("ThreeAxisAccelerometer", "3"), ("BedAccelerometer", "3")},
 "Q6_1": {("BodyMovement",)},
 "Q6_2": {("ThreeAxisAccelerometer",), ("BedAccelerometer",), ("PatchAccelerometer",)},
 "Q6_3": {("WearableBracelet", "arm")},
 "C1": {("WearableBracelet",), ("BedsideMonitor",)},
 "C2": set(),
 "Q7": {("WearableBracelet", "DOID_535"), ("WearableBracelet", "DOID_1826"), ("WearableBracelet", "DOID_3083"), ("GlucoseMonitor", "DOID_9351")},
}
ok = True
rows = []
for name in sorted(EXPECTED):
    q = open(os.path.join(here, "queries", name + ".rq")).read()
    got = {tuple(short(x) for x in row) for row in g.query(q)}
    status = "PASS" if got == EXPECTED[name] else "FAIL"
    ok &= status == "PASS"
    print(f"{name:5s} {status}  {sorted(got)}")
    rows.append((name, status, "; ".join(" -> ".join(r) for r in sorted(got))))
print("ALL PASS" if ok else "SOME FAILED")
with open(os.path.join(here, "results.md"), "w", encoding="utf-8") as fh:
    fh.write("| CQ | Status | Result |\n|---|---|---|\n")
    for r in rows: fh.write(f"| {r[0]} | {r[1]} | {r[2]} |\n")
print("Results written to results.md")
