# IoMT-o: an ontology for the Internet of Medical Things

IoMT-o models connected medical devices, their sensors, the services they can run, and the
diseases these services help to monitor. It reuses SOSA/SSN, W3C ORG and the Human Disease
Ontology (DO), and adds four SWRL rules (S1-S4) that infer which devices are used for, or
recommended for, a disease.

## Identifiers

- Ontology IRI: `https://w3id.org/iomt-o`
- Namespace of the terms: `https://w3id.org/iomt-o/` (e.g. `https://w3id.org/iomt-o/Connected-Medical-Device`)
- DO module: `https://w3id.org/iomt-o/do-module`
- `w3id/iomt-o/` contains the files submitted to the w3id.org registry.

## The two OWL files

| File | Imports | Use it for |
|---|---|---|
| `IoMT-o.owl` | SOSA, SSN, ORG and `DO-module.owl` (a small hand-made DO module). **Not** the full DO. | Reasoning, SPARQL queries and DL queries. **All tests reported in the paper were run on this version.** |
| `IoMT-o_full_imports.owl` | SOSA, SSN, ORG and the **complete** Disease Ontology (`doid.owl`). | Checking the integration with the full DO and measuring the metrics of the whole imports closure. |

Both files contain the same IoMT-o classes, properties, SWRL rules S1-S4 and test dataset
(asserted facts only).

> **Warning.** The complete DO has about 20,000 classes. With `IoMT-o_full_imports.owl`,
> loading is slow and **Pellet may hang or take very long** (HermiT is also slow).
> Use `IoMT-o.owl` for reasoning. If you only want the metrics, open the full file and
> **do not start a reasoner** (the *Ontology metrics* panel does not need one).

## Other files

| File | Description |
|---|---|
| `DO-module.owl` | Hand-made module of DO: the four diseases of the dataset and their direct parents, with the official DOID IRIs. The full DO can replace it without changing anything else. |
| `catalog-v001.xml` | Lets Protege find `DO-module.owl` when it is in the same folder as `IoMT-o.owl`. |
| `rules/*.ru` | Rules S1-S4 as SPARQL 1.1 updates, for RDF stores that do not run SWRL. S2 checks that the device hosting the sensor and the service use the same protocol. |
| `queries/*.rq` | The competency questions Q1-Q7 and two control queries (C1, C2). |
| `run_validation.py` | Applies the rules, runs all queries and compares them with the expected answers (`results.md`). |

## Quick start (no Protege needed)

    pip install rdflib
    python run_validation.py      # expected last line: ALL PASS

## Using the ontology in Protege

1. Put `IoMT-o.owl`, `DO-module.owl` and `catalog-v001.xml` in the same folder and open `IoMT-o.owl`.
2. Start a reasoner (Pellet or HermiT) and wait until it finishes.
3. Only then run SPARQL queries (Snap SPARQL Query tab) or DL queries.
   **Without a running reasoner the inferred assertions are not visible**: queries on
   `implements`, `used_for`, `applicableFor` and `recommendedFor` return nothing.
4. If the SWRLTab "Run Drools" engine fails, use a reasoner instead.

## Modelling notes

- Diseases are individuals of `Disease`; their IRIs are the DOID IRIs, so each is also a class
  in DO (punning, allowed in OWL 2 DL).
- `Qos` and the protocol attributes are plain strings in this version.
- The test dataset (24 individuals) checks the rules; it is not a benchmark. It contains two
  negative cases: a WiFi device that must not receive Bluetooth services, and a stationary
  device that must not be recommended.

## Citation and license

Boudebza, S. and Merzougui, G., IoMT-o (v1.0.0), Zenodo, https://doi.org/10.5281/zenodo.23748641
License: to be completed by the authors (for example CC BY 4.0).
