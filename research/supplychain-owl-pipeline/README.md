# SupplyChain OWL + SHACL + SPARQL Pipeline

This copy preserves the supplied ontology, SHACL rules, stored instance data, and Python processing logic. The ontology is named `SupplyChain.owl` and remains in **RDF/XML syntax**, as required by RDFLib `format="xml"`.

## Files
- `SupplyChain.owl` — schema and OWL axioms, exact content copied from original `SupplyChain.rdf`.
- `supplychain_data.ttl` — persistent asserted instance triples, initially copied from original.
- `supplychain_basic.shacl` — existing SHACL checks, unchanged.
- `supplychain.sparql` — default query/update to execute, unchanged.
- `supplychain_pipeline.py` — existing runner with default ontology filename switched to `SupplyChain.owl`.
- `queries/` — safe examples of read, valid insert, missing code and duplicate code.

## Install and run
From inside this folder:

```bash
python -m pip install rdflib pyshacl owlrl filelock
python supplychain_pipeline.py
```

To run a specific experiment **without modifying** `supplychain.sparql`:

```bash
python supplychain_pipeline.py --sparql queries/01_read_products.sparql
python supplychain_pipeline.py --sparql queries/03_invalid_insert.sparql
python supplychain_pipeline.py --sparql queries/04_duplicate_code.sparql
python supplychain_pipeline.py --sparql queries/02_valid_insert.sparql
```

Do the invalid insert experiments before the valid insert; `02_valid_insert.sparql` modifies `supplychain_data.ttl` if accepted. Back up your TTL file before testing writes.

## What the runner does

1. Parse **all ontology triples** from `SupplyChain.owl` and **all saved instance triples** from `supplychain_data.ttl` (if state file exists).
2. Parse `supplychain_basic.shacl` and validate the combined graph. SHACL has access to all loaded triples, but checks its targeted nodes and declared constraints. If invalid, **stop**; it does not repair data.
3. For SELECT/ASK/CONSTRUCT/DESCRIBE, apply OWL RL inference **in-memory** to the validated graph and run the query; inferred triples are not saved.
4. For INSERT/DELETE, apply the update to a **temporary graph**, verify ontology triples weren't deleted, rerun SHACL, and only if valid save updated asserted instance data to `supplychain_data.ttl`.

**Important:** A pass means SHACL constraints passed, not that the graph is factually correct or fully OWL 2 DL consistent. `owlrl` is not HermiT.

## Saved-data corruption test
Copy `supplychain_data.ttl` to `corrupted_data.ttl`, remove `sc:productCode "BIKE-001"` from the bicycle (ensure Turtle syntax remains valid), then run:

```bash
python supplychain_pipeline.py --state corrupted_data.ttl --sparql queries/01_read_products.sparql
```

This should fail the *initial* SHACL audit if the product-code requirement is active. Your original TTL is untouched.

## Reference docs
- https://www.w3.org/TR/shacl/
- https://www.w3.org/TR/owl2-overview/
- https://rdflib.readthedocs.io/
- https://github.com/RDFLib/pySHACL
