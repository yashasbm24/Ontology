# Supply-Chain Knowledge Graph: Research README & Experiment Archive

**Researcher:** Yashas Belimogga Manjunath  
**Research supervisor:** Dean Gurdip Singh, George Mason University  
**Documentation snapshot:** December 14, 2026  
**Historical report:** December 10, 2026

## Purpose and scope

This is the consolidated technical record of the ontology research: what was learned, what was built, what was attempted repeatedly, what went wrong, what was debugged, what was observed, and what remains incomplete. It covers the early OWL examples, employee and course SHACL experiments, the supply-chain ontology, file-backed Python runner, GraphDB database, validation and multi-hop queries, proposed cloud and virtual knowledge graph research. This is a knowledge representation and data-quality prototype, not a trained ML model; accuracy, precision, recall and F1 are not reported because no labeled benchmark or prediction task was recorded.

The eight source files were reopened directly. The December 10 research report was recovered from the Library and used for the historical experiments, original screenshot sequence and earlier files that are no longer attached. The text in sections 1–18 is adapted from that report; the December 14 source inspection, run instructions, fresh RDFLib checks and limitations are separately labeled. There is no invented Git history or fabricated historical run. **In the ZIP bundle, every relative link works after extraction.** The standalone README contains all textual documentation but its relative source/image links require the bundle.

### How to navigate

- [Quick results and metrics](#quick-results-and-metrics)
- [Source files and repository provenance](#source-files-and-repository-provenance)
- [Current architecture and reproducibility](#current-architecture-and-reproducibility)
- [December 14 direct source inspection and fresh checks](#december-14-direct-source-inspection-and-fresh-checks)
- [Development and experiment history](#development-and-experiment-history) (sections 1–18, original Dec 10 report)
- [Supplementary debugging and replay guide](#supplementary-debugging-and-replay-guide)
- [Exact retained code, data and notebook output](#exact-retained-code-data-and-notebook-output)
- [Complete screenshot record](#complete-screenshot-record) (S01–S60)

## Quick results and metrics

| Metric | Result | Evidence and meaning |
|---|---|---|
| University ontology | 3 classes, 3 object properties, 11 sample entities; 38 RDF triples | Fresh parse of `University_Multihop.owl`; historical generator success retained |
| Employee graph | 3 employees, 3 reported constraint violations affecting 2 people | Original notebook output: Alice 1, Charlie 2; Bob not flagged |
| Employee audit | `Conforms: False` | Original retained output; all 3 employees still printed afterward (failed gate) |
| Core supply-chain ontology | 114 asserted triples; 11 classes, 15 object properties, 8 datatype properties | Fresh parse; GraphDB import historically added 114 statements |
| Basic SHACL schema v1.2 | 250 RDF triples, 12 named node shapes | Fresh parse, not 250 independent rules |
| Demo seed | 22 instance triples, 6 distinct demo subjects; 136 combined asserted triples | Original demo log: `Conforms: True`; count independently recomputed |
| Saved data | 25 instance triples, 7 demo subjects; 139 combined asserted triples | Fresh parse of saved Turtle; 2 products |
| Test snapshot | 28 instance triples, 8 demo subjects; 142 combined asserted triples | Fresh parse; gloves adds 3 triples; 3 products |
| GraphDB separate import | 114 schema statements, 25 instance statements | Original import screenshots; not an inferred repository total |
| GraphDB traceability | 1 row in Workbench, 1 row via Python | factory → warehouse → bicycle → frame, same result independently accessed |
| Workbench valid insert | 3 added statements | `validBicycle`, code `BIKE-VALID-001`, name `Test Bicycle` |
| Valid product read-back | 5 rows | 3 asserted plus displayed owl:Thing and self sameAs |
| Workbench invalid insert | HTTP 500, repeated capture HTTP 500 | Missing productCode; subsequent ASK NO in both captures |
| Python valid/invalid updates | HTTP 204 / HTTP 500 | `pythonInvalidBike` report contains `MinCountConstraintComponent`, path `productCode`, `sh:conforms false` |
| City Bicycle attempt | HTTP 500; later isolated visualization | No successful corrected insertion or complete links captured |
| Screenshot evidence | 60 appendix records (2 exact duplicate pairs documented in historical report) | All 60 embedded report images recovered; they are not 60 independent executions |
| Timing / scale / cost / ML metrics | Not measured | No benchmark data, commercial dataset, latency, throughput, memory or accuracy results recovered |

### Timeline anchors

Early foundational examples precede the November 12 research proposal. November 24 screenshots document the Protégé, format, and environment experiments. December 1 screenshots document GraphDB import, negative/positive transactions, Python integration, and graph visualization. December 10 report consolidates the evidence. December 14 is the documentation and fresh RDFLib inspection date, not a new historical experiment date. The exact dates of every intermediate code edit were not recoverable.

## Source files and repository provenance

The source filenames and bytes below are preserved unmodified. No source file has been changed to make the README easier to run.

| File | Bytes | Purpose | SHA-256 |
| --- | --- | --- | --- |
| [tech_py.ipynb](tech_py.ipynb) | 7747 | Employee graph construction, SHACL audit and retained output | `ab14959cf0f6b36c6433356d8de1ac0617e7699f1d0383c39ddc19fc586197c1` |
| [University_Multihop.owl](University_Multihop.owl) | 4761 | Generated student/course/professor OWL graph | `a435d9139e20bed842239088cf7015964db30f5857673704a640dbbe01fd3a2d` |
| [SupplyChain.rdf](SupplyChain.rdf) | 13196 | Core supply-chain OWL schema in RDF/XML | `2a53948b2bf299df56c11c2be4e3363b0ffa275dfda0f04267ffa0328065040a` |
| [supplychain.sparql](supplychain.sparql) | 3270 | Current active query and commented experiment variants | `f5bd0e839a1251a92a252e2a6b4a4739ab43cda70566d1fe250ee4faf6d62077` |
| [supplychain_basic.shacl](supplychain_basic.shacl) | 13027 | SHACL Turtle rules, version 1.2 | `b8783d384966f6f0f149306ab56b581b82a9040d038575bc05270a961219b461` |
| [supplychain_data.ttl](supplychain_data.ttl) | 1066 | Saved data (includes helmet) | `15a173ccb865bedbe6f562408a0781e073d4072cd9911294302910cf4e3fa73c` |
| [supplychain_pipeline.py](supplychain_pipeline.py) | 8557 | Local CLI loader, validator, query/update and persistence | `cf58f284c732b7873007ad78a90ea1b81b7fe2818f22c9c5c008c4da7014df29` |
| [supplychain_test.ttl](supplychain_test.ttl) | 1157 | Separate snapshot (includes gloves) | `19776983b2172eb94ef3e18da2260a1c2afd274bbc8c03e5ad88d3b7bdcb3b52` |

### GitHub repository / external code used

**Original project repository URL, branch, commit SHA and GitHub file paths: not recovered.** The connected GitHub account was checked on December 14. Its only returned accessible repository was `Rijtim1/ai-project`; its README describes a different LLM drift-detection project, so it is not cited as the ontology research repository. The December 10 report and current files do not provide a verified project Git remote. Historical local filenames and archives are retained in sections 17–18, including `graphdb_client.py` and `graphdb_update_test.py` as observed in screenshots. Their exact source is not available in the current eight-file snapshot. Do not substitute a reconstructed client for the original or claim a GitHub commit that is not documented.

If the original repository becomes available, obtain `git remote -v`, `git branch --show-current`, `git rev-parse HEAD`, `git log --oneline --all`, and `git ls-files` from that project directory and add the exact remote, branch and commit. These commands are proposed provenance recovery, not historical commands known to have been run. The following upstream GitHub repositories are technical references for dependencies, **not** evidence of cloning or using a particular commit:

- RDFLib: https://github.com/RDFLib/rdflib
- pySHACL: https://github.com/RDFLib/pySHACL
- OWL RL: https://github.com/RDFLib/OWL-RL
- Protégé: https://github.com/protegeproject/protege
- Ontop (proposed future VKG): https://github.com/ontop/ontop

### Evidence availability

The recovered [December 10 report](evidence/SupplyChain_Progress_Update_2026-12-10.docx) is included in the ZIP, with all 60 screenshot captures embedded in the report and extracted as separate images. These are report-embedded copies, not independently recovered raw screenshot originals; their original filenames and historical duplicate observations are preserved. The old course scripts, original graphdb client files, previous ZIP packages, corrupted dataset, AWS proposal and early ontology files are described from that recovered report, not bundled as newly fabricated replacements. Original raw terminal history is not fully available. The `tech_py.ipynb` output is directly retained. No exact production-sized dataset, training data, Git log or complete GraphDB export was recovered.

## Current architecture and reproducibility

### Technologies and roles

| Technology | Role in this project |
|---|---|
| RDF | Graph representation: subject, predicate, object triples |
| OWL | Vocabulary, class hierarchy, disjointness, inverse relationships, logical property chains |
| Protégé | Ontology modeling and reasoner inspection; exports schema and possibly individuals, not a database server |
| RDFLib | Python RDF parsing, in-memory graph, SPARQL processing, Turtle serialization |
| pySHACL | Validates asserted graph and candidate updates against explicit data constraints |
| OWL RL (`owlrl`) | Forward-chaining rule expansion for reads in the local runner |
| SPARQL | SELECT/ASK/CONSTRUCT/DESCRIBE and INSERT/DELETE operations |
| filelock | Coordinates local state-file access among cooperating runner processes |
| GraphDB | Actual persistent RDF database with Workbench, inference and validation demonstrations |
| Jupyter | Earlier employee example and generation notebooks |
| Virtual knowledge graph / Ontop | Proposed mapping of external relational sources; not the RDFLib file runner and not deployed |

### Dataflow

```text
SupplyChain.rdf (RDF/XML vocabulary) ──┐
Existing state OR data OR demo ─────────┴──> RDFLib asserted graph
                                                │
supplychain_basic.shacl (Turtle) ────────────────> validate, inference=none
                                                │
                                     nonconforming? stop (exit 1)
                                                │
supplychain.sparql -> parse and restrict scope ──┬─ read: OWL RL in memory -> query -> output
                                                └─ update: copy graph -> update -> protect schema
                                                           -> SHACL audit -> reject or save
                                                           -> atomic replace of instance TTL
```

In the actual source, SPARQL parsing happens before acquiring the lock or loading the graph; the diagram emphasizes the data stages. Read operations do not save a state file. A successful update saves asserted instance data only, and an isomorphic no-change update skips saving. GraphDB is a separate experimental path using imports and server-side SPARQL/SHACL; the local script is not a GraphDB client.

### Installation (recommended reproduction procedure, not a retained historical setup transcript)

Use a clean Python environment. The employee notebook records Python 3.14.7 metadata; the historical local runner environment version was not conclusively recovered. The modern syntax requires Python 3.10 or later. Exact historical versions of dependencies were not pinned. Check package support for your Python interpreter.

```powershell
cd <path-to-extracted-bundle>
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install rdflib pyshacl owlrl filelock pyparsing
python -m pip freeze
python supplychain_pipeline.py --help
```

For macOS/Linux use `source .venv/bin/activate`. If PowerShell activation is blocked, call ` .\.venv\Scripts\python.exe ` directly instead of changing global execution policy. Use the interpreter that installed the packages. `pyshacl`, `owlrl` and `filelock` must be available in that same interpreter. The source uses standard-library `argparse`, `os`, `sys`, `tempfile`, `pathlib`, and XML error handling as well.

### Safe use and state selection

```powershell
# Read the included saved graph (default paths, no new state writes)
python supplychain_pipeline.py

# Use a new, non-existing state path to read built-in demo instead of saved data
python supplychain_pipeline.py --state demo_replay.ttl --demo

# Read the separate test snapshot without changing either provided TTL
python supplychain_pipeline.py --state test_replay.ttl --data supplychain_test.ttl
```

Choose unused state filenames for independent experiments. An existing `--state` takes precedence over `--data` or `--demo`, even when explicitly provided. `--data` and `--demo` cannot be combined. Use `--sparql <file>` to select separate queries instead of overwriting historical commented examples. The default `supplychain.sparql` currently runs the final product list. To persist a seed, execute a valid state-changing update; a read-only query will not save it. State cannot be the same file as an input ontology, shapes, query, or data file. The state parent directory must exist.

| Argument | Default / purpose |
|---|---|
| `--ontology` | `SupplyChain.rdf`; parsed as RDF/XML explicitly |
| `--shapes` | `supplychain_basic.shacl`; parsed as Turtle explicitly |
| `--sparql` | `supplychain.sparql`; one read query or semicolon-separated update operations |
| `--state` | `supplychain_data.ttl`; instance-state persistence destination |
| `--data` | optional initial Turtle instance file, if no state exists |
| `--demo` | optional built-in demo records, if no state exists |

### Function-by-function runner walkthrough

| Function | Responsibility and failure path |
|---|---|
| `build_graph` | Parses RDF/XML and optional Turtle seed; rejects simultaneous data and demo. CLI `run` loads ontology separately to remember schema triples. |
| `validate_graph` | Parses Turtle shapes and calls `validate(..., inference="none")`; returns Boolean and text. |
| `check_graph_scope` | Recursively inspects SPARQL algebra and rejects GRAPH, SERVICE, FROM, USING, WITH/named quads to preserve one local default graph. |
| `read_sparql` | Reads UTF-8 with optional BOM; tries `prepareQuery`, otherwise `prepareUpdate`; accepts `InsertData`, `DeleteData`, `DeleteWhere`, `Modify`; rejects unsupported operations. |
| `save_data` | Filters schema triples out, preserves namespace bindings, serializes to a temp file in destination parent and atomically replaces state; cleans up temp. |
| `run` | Obtains 10-second `FileLock`; loads state/seed; checks before execution; validates a preview after updates; prevents deletion of original ontology triples; compares graphs with `isomorphic`; saves only changed valid data. For reads, expands OWL RL and serializes ASK Boolean, SELECT CSV or graph Turtle. |
| `main` | Parses CLI, resolves state path, prevents input/state aliasing, catches expected parser, file, lock, and SHACL failures. |

Exit `0` is normal success/no-change, `1` is SHACL nonconformance, `2` is caught execution/configuration/parser error (including argument parser errors). Import failures occurring before `main` are not caught by this handler. This describes implemented behavior, not a claim that every branch was tested historically.

## December 14 direct source inspection and fresh checks

These measurements were made while preparing this README. They are not retroactive experiment results. The current container has Python 3.13.5, RDFLib 7.5.0, filelock 3.29.0 and pyparsing 3.3.2. `pyshacl` and `owlrl` were missing; an installation attempt returned `No matching distribution found for pyshacl`. Therefore the complete local runner and SHACL tests could not be freshly executed here. No live GraphDB server was contacted. The following **asserted graph** RDFLib parses and queries did run successfully.

| Graph | Triples | Distinct subjects | Instance product count |
| --- | --- | --- | --- |
| University_Multihop.owl | 38 | 20 | 0 |
| SupplyChain.rdf | 114 | 39 | 0 |
| supplychain_basic.shacl | 250 | 53 | 0 |
| DEMO_DATA | 22 | 6 | 1 |
| supplychain_data.ttl | 25 | 7 | 2 |
| supplychain_test.ttl | 28 | 8 | 3 |
| schema + seed | 136 | 45 | 1 |
| schema + saved | 139 | 46 | 2 |
| schema + test | 142 | 47 | 3 |

### Fresh product-list query on each data snapshot

**Built-in seed: 1 row(s)**

```csv
code,name
BIKE-001,Bicycle
```

**Saved state: 2 row(s)**

```csv
code,name
BIKE-001,Bicycle
HELMET-001,Helmet
```

**Test snapshot: 3 row(s)**

```csv
code,name
BIKE-001,Bicycle
GLOVE-001,Gloves
HELMET-001,Helmet
```

### Fresh traceability query on saved state

```sparql
PREFIX sc: <http://example.com/supplychain#>
SELECT ?factory ?warehouse ?product ?component WHERE {
  ?factory sc:operatesLocation ?warehouse .
  ?warehouse sc:stocksProduct ?product .
  ?product sc:requiresComponent ?component .
}
```

| factory | warehouse | product | component |
| --- | --- | --- | --- |
| demo:factory | demo:warehouse | demo:bicycle | demo:frame |

Returned exactly one row without inference. This verifies the explicit three-link join using current files. The historical GraphDB result independently agrees.

### Complete declared vocabulary (direct parse)

| Class | Declared immediate superclass(es) |
| --- | --- |
| sc:Component | None asserted |
| sc:Distributor | sc:Organization |
| sc:Location | None asserted |
| sc:Manufacturer | sc:Organization |
| sc:Organization | None asserted |
| sc:Product | None asserted |
| sc:Retailer | sc:Organization |
| sc:Store | sc:Location |
| sc:Supplier | sc:Organization |
| sc:Warehouse | sc:Location |
| sc:Wholesaler | sc:Organization |

| Object property | Domain | Range | Other declared features |
| --- | --- | --- | --- |
| sc:componentSuppliedBy | sc:Component | sc:Supplier | inverse sc:suppliesComponent |
| sc:dependsOnSupplier | sc:Product | sc:Supplier | chain sc:requiresComponent / sc:componentSuppliedBy |
| sc:downstreamOf | sc:Organization | sc:Organization | inverse sc:upstreamOf |
| sc:manufacturedBy | sc:Product | sc:Manufacturer | inverse sc:manufacturesProduct |
| sc:manufacturesProduct | sc:Manufacturer | sc:Product | None asserted |
| sc:operatedBy | sc:Location | sc:Organization | inverse sc:operatesLocation |
| sc:operatesLocation | sc:Organization | sc:Location | None asserted |
| sc:requiresComponent | sc:Product | sc:Component | None asserted |
| sc:sellsProduct | sc:Organization | sc:Product | None asserted |
| sc:stocksAtLocation | sc:Organization | sc:Product | chain sc:operatesLocation / sc:stocksProduct |
| sc:stocksProduct | sc:Location | sc:Product | None asserted |
| sc:suppliedBy | sc:Organization | sc:Organization | inverse sc:suppliesTo |
| sc:suppliesComponent | sc:Supplier | sc:Component | None asserted |
| sc:suppliesTo | sc:Organization | sc:Organization | subproperty of sc:upstreamOf |
| sc:upstreamOf | sc:Organization | sc:Organization | owl:TransitiveProperty |

| Datatype property | Domain | Range | Functional? |
| --- | --- | --- | --- |
| sc:companyName | sc:Organization | http://www.w3.org/2001/XMLSchema#string | False |
| sc:componentCode | sc:Component | http://www.w3.org/2001/XMLSchema#string | True |
| sc:componentName | sc:Component | http://www.w3.org/2001/XMLSchema#string | False |
| sc:locationCode | sc:Location | http://www.w3.org/2001/XMLSchema#string | True |
| sc:locationName | sc:Location | http://www.w3.org/2001/XMLSchema#string | False |
| sc:organizationCode | sc:Organization | http://www.w3.org/2001/XMLSchema#string | True |
| sc:productCode | sc:Product | http://www.w3.org/2001/XMLSchema#string | True |
| sc:productName | sc:Product | http://www.w3.org/2001/XMLSchema#string | False |

Explicit disjoint class pairs (OWL direction shown as stored):

- `sc:Component` / `sc:Location`
- `sc:Component` / `sc:Organization`
- `sc:Location` / `sc:Organization`
- `sc:Location` / `sc:Product`
- `sc:Organization` / `sc:Product`

### Full data and rule coverage

All data are small synthetic research fixtures, not real supply-chain operational records. Production/receipt dates are November 16, 2026 09:00 and 11:00 UTC (2 hours apart), not benchmark execution dates. The ontology has no declared `ProductBatch`, `StockReceipt`, `batchProduct`, `receiptBatch`, `receiptLocation`, `producedAt` or `receivedAt`; those appear in the shapes and fixtures. The core model does not have shipment, purchase order or customer order execution data. The current schema is narrower than several earlier design discussions.

The following table inventories each named shape from the source. A targetless nested shape is used by another shape; its existence is not proof of universal enforcement.

#### `shape:ComponentShape`

`sh:targetClass`: `sc:Component`; `sh:targetSubjectsOf`: `sc:componentCode`, `sc:componentName`, `sc:componentSuppliedBy`; `sh:class`: `sc:Component`

| Path | Constraints | Message |
| --- | --- | --- |
| sc:componentCode | sh:datatype = http://www.w3.org/2001/XMLSchema#string; sh:minLength = 1; sh:maxCount = 1 | componentCode must be non-empty text with at most one value. |
| sc:componentName | sh:datatype = http://www.w3.org/2001/XMLSchema#string; sh:minLength = 1 | componentName must be non-empty text. |
| sc:componentSuppliedBy | sh:nodeKind = sh:BlankNodeOrIRI; sh:class = sc:Supplier | componentSuppliedBy must link to a Supplier resource or one of its subclasses. |

#### `shape:LocationShape`

`sh:targetClass`: `sc:Location`; `sh:targetSubjectsOf`: `sc:locationCode`, `sc:locationName`, `sc:operatedBy`, `sc:stocksProduct`; `sh:class`: `sc:Location`

| Path | Constraints | Message |
| --- | --- | --- |
| sc:locationCode | sh:datatype = http://www.w3.org/2001/XMLSchema#string; sh:minLength = 1; sh:maxCount = 1 | locationCode must be non-empty text with at most one value. |
| sc:locationName | sh:datatype = http://www.w3.org/2001/XMLSchema#string; sh:minLength = 1 | locationName must be non-empty text. |
| sc:operatedBy | sh:nodeKind = sh:BlankNodeOrIRI; sh:class = sc:Organization | operatedBy must link to a Organization resource or one of its subclasses. |
| sc:stocksProduct | sh:nodeKind = sh:BlankNodeOrIRI; sh:class = sc:Product | stocksProduct must link to a Product resource or one of its subclasses. |

#### `shape:ManufacturerShape`

`sh:targetClass`: `sc:Manufacturer`; `sh:targetSubjectsOf`: `sc:manufacturesProduct`; `sh:class`: `sc:Manufacturer`

| Path | Constraints | Message |
| --- | --- | --- |
| sc:manufacturesProduct | sh:nodeKind = sh:BlankNodeOrIRI; sh:class = sc:Product | manufacturesProduct must link to a Product resource or one of its subclasses. |

#### `shape:NamedOrganizationShape`

`sh:targetSubjectsOf`: `sc:companyName`

| Path | Constraints | Message |
| --- | --- | --- |
| sc:organizationCode | sh:minCount = 1 | A named organization needs its registered organization code. |

#### `shape:OrganizationShape`

`sh:targetClass`: `sc:Organization`; `sh:targetSubjectsOf`: `sc:companyName`, `sc:downstreamOf`, `sc:operatesLocation`, `sc:organizationCode`, `sc:sellsProduct`, `sc:stocksAtLocation`, `sc:suppliedBy`, `sc:suppliesTo`, `sc:upstreamOf`; `sh:class`: `sc:Organization`

| Path | Constraints | Message |
| --- | --- | --- |
| sc:companyName | sh:datatype = http://www.w3.org/2001/XMLSchema#string; sh:minLength = 1 | companyName must be non-empty text. |
| sc:downstreamOf | sh:nodeKind = sh:BlankNodeOrIRI; sh:class = sc:Organization | downstreamOf must link to a Organization resource or one of its subclasses. |
| sc:operatesLocation | sh:nodeKind = sh:BlankNodeOrIRI; sh:class = sc:Location | operatesLocation must link to a Location resource or one of its subclasses. |
| sc:organizationCode | sh:datatype = http://www.w3.org/2001/XMLSchema#string; sh:minLength = 1; sh:maxCount = 1 | organizationCode must be non-empty text with at most one value. |
| sc:sellsProduct | sh:nodeKind = sh:BlankNodeOrIRI; sh:class = sc:Product | sellsProduct must link to a Product resource or one of its subclasses. |
| sc:stocksAtLocation | sh:nodeKind = sh:BlankNodeOrIRI; sh:class = sc:Product | stocksAtLocation must link to a Product resource or one of its subclasses. |
| sc:suppliedBy | sh:nodeKind = sh:BlankNodeOrIRI; sh:class = sc:Organization | suppliedBy must link to a Organization resource or one of its subclasses. |
| sc:suppliesTo | sh:nodeKind = sh:BlankNodeOrIRI; sh:class = sc:Organization | suppliesTo must link to a Organization resource or one of its subclasses. |
| sc:upstreamOf | sh:nodeKind = sh:BlankNodeOrIRI; sh:class = sc:Organization | upstreamOf must link to a Organization resource or one of its subclasses. |

#### `shape:OrganizationStockShape`

`sh:targetSubjectsOf`: `sc:stocksAtLocation`

SPARQL constraint: Organization stock must be backed by a batch receipt at a location it operates.
```sparql
PREFIX sc: <http://example.com/supplychain#>
            SELECT $this ?value WHERE {
                $this sc:stocksAtLocation ?value .
                FILTER NOT EXISTS {
                    $this sc:operatesLocation ?location .
                    ?receipt a sc:StockReceipt ;
                        sc:receiptLocation ?location ;
                        sc:receiptBatch/sc:batchProduct ?value .
                }
            }
```

#### `shape:ProductBatchShape`

`sh:targetClass`: `sc:ProductBatch`; `sh:targetSubjectsOf`: `sc:batchProduct`, `sc:producedAt`; `sh:class`: `sc:ProductBatch`

| Path | Constraints | Message |
| --- | --- | --- |
| sc:batchProduct | sh:minCount = 1; sh:maxCount = 1; sh:node = shape:ProductionReadyProductShape | A batch must reference exactly one production-ready product. |
| sc:producedAt | sh:minCount = 1; sh:maxCount = 1; sh:datatype = http://www.w3.org/2001/XMLSchema#dateTime; sh:pattern = (Z\|[+-][0-9]{2}:[0-9]{2})$ | Record exactly one production timestamp with a time zone. |

#### `shape:ProductShape`

`sh:targetClass`: `sc:Product`; `sh:targetSubjectsOf`: `sc:dependsOnSupplier`, `sc:manufacturedBy`, `sc:productCode`, `sc:productName`, `sc:requiresComponent`; `sh:class`: `sc:Product`

| Path | Constraints | Message |
| --- | --- | --- |
| sc:dependsOnSupplier | sh:nodeKind = sh:BlankNodeOrIRI; sh:class = sc:Supplier | dependsOnSupplier must link to a Supplier resource or one of its subclasses. |
| sc:manufacturedBy | sh:nodeKind = sh:BlankNodeOrIRI; sh:class = sc:Manufacturer | manufacturedBy must link to a Manufacturer resource or one of its subclasses. |
| sc:productCode | sh:datatype = http://www.w3.org/2001/XMLSchema#string; sh:minLength = 1; sh:minCount = 1; sh:maxCount = 1; sh:pattern = \S | Each product needs exactly one non-blank productCode. |
| sc:productName | sh:datatype = http://www.w3.org/2001/XMLSchema#string; sh:minLength = 1 | productName must be non-empty text. |
| sc:requiresComponent | sh:nodeKind = sh:BlankNodeOrIRI; sh:class = sc:Component | requiresComponent must link to a Component resource or one of its subclasses. |

SPARQL constraint: Two different product resources cannot share the same productCode.
```sparql
PREFIX sc: <http://example.com/supplychain#>
            SELECT DISTINCT $this ?value WHERE {
                $this sc:productCode ?value .
                ?other sc:productCode ?otherCode .
                FILTER (!sameTerm($this, ?other))
                BIND (LCASE(REPLACE(STR(?value), "^\\s+|\\s+$", "")) AS ?key)
                BIND (LCASE(REPLACE(STR(?otherCode), "^\\s+|\\s+$", "")) AS ?otherKey)
                FILTER (?key = ?otherKey)
            }
```

#### `shape:ProductionReadyProductShape`

`sh:class`: `sc:Product`

| Path | Constraints | Message |
| --- | --- | --- |
| sc:requiresComponent | sh:minCount = 1; sh:class = sc:Component | A product must have at least one registered component before production or stocking. |
| sc:manufacturedBy OR inverse sc:manufacturesProduct | sh:minCount = 1; sh:class = sc:Manufacturer | A product must have a recorded manufacturer before production or stocking. |

#### `shape:StockReceiptShape`

`sh:targetClass`: `sc:StockReceipt`; `sh:targetSubjectsOf`: `sc:receiptBatch`, `sc:receiptLocation`, `sc:receivedAt`; `sh:class`: `sc:StockReceipt`

| Path | Constraints | Message |
| --- | --- | --- |
| sc:receiptBatch | sh:minCount = 1; sh:maxCount = 1; sh:node = shape:ProductBatchShape | A stock receipt must reference exactly one valid production batch. |
| sc:receiptLocation | sh:minCount = 1; sh:maxCount = 1; sh:class = sc:Location | A stock receipt must reference exactly one registered location. |
| sc:receivedAt | sh:minCount = 1; sh:maxCount = 1; sh:datatype = http://www.w3.org/2001/XMLSchema#dateTime; sh:pattern = (Z\|[+-][0-9]{2}:[0-9]{2})$ | Record exactly one receipt timestamp with a time zone. |
| sc:receiptBatch / sc:producedAt | sh:lessThanOrEquals = sc:receivedAt | A batch cannot be received before it was produced. |

#### `shape:StockedLocationShape`

`sh:targetSubjectsOf`: `sc:stocksProduct`

SPARQL constraint: Each stocked product must have a receipt for one of its batches at this location.
```sparql
PREFIX sc: <http://example.com/supplychain#>
            SELECT $this ?value WHERE {
                $this sc:stocksProduct ?value .
                FILTER NOT EXISTS {
                    ?receipt a sc:StockReceipt ;
                        sc:receiptLocation $this ;
                        sc:receiptBatch/sc:batchProduct ?value .
                }
            }
```

#### `shape:SupplierShape`

`sh:targetClass`: `sc:Supplier`; `sh:targetSubjectsOf`: `sc:suppliesComponent`; `sh:class`: `sc:Supplier`

| Path | Constraints | Message |
| --- | --- | --- |
| sc:suppliesComponent | sh:nodeKind = sh:BlankNodeOrIRI; sh:class = sc:Component | suppliesComponent must link to a Component resource or one of its subclasses. |

### Important limits identified in the current sources

- Product name is optional; if present, it must be non-empty text. Product code is mandatory, nonblank, exactly one, normalized unique. Name shapes using `minLength 1` do not necessarily reject whitespace-only names.
- Code uniqueness is global only for `productCode`, not every code. Functional OWL datatype properties are not equivalent to SHACL uniqueness across resources.
- `ProductionReadyProductShape` is nested by `ProductBatchShape`; it is not automatically applied to every catalog product. The stock rules require receipts, not a universal shipment/order chronology. Component cycles have no dedicated rule in this current basic shape file.
- Validation uses asserted types (with class hierarchy) before OWL RL. The update branch does not run a full OWL consistency check or prove inferred data meets every shape. GraphDB validation may use different server semantics and supported constraints; do not assume exact parity without comparison tests.
- The code protects deletion of schema triples, but does not implement a comprehensive schema-addition ban, authorization, network API, or general transaction database. The single-file lock protects cooperating runner invocations only.
- Duplicate identical RDF triples collapse because a graph is a set; that is different from two distinct products sharing the same code. The `isomorphic` check detects unchanged graphs, not business duplicates.
- The file runner reloads the complete graph for each invocation; inferred triples are not persisted. No performance, fault-injection, concurrent update, or scalability test has been recorded.

## Development and experiment history

The following sections preserve the chronology, exact historical observations, repeated attempts, source-based findings, and evidence limitations from the December 10 report. References to recovered earlier files mean they were inspected in that report, not all independently accessible as original files now. Historical captions use stable screenshot IDs; all are indexed in the final section.

### Progress summary

My work has progressed from small OWL and Python examples to a supply-chain ontology, a local validation-and-query pipeline, and a working GraphDB demonstration. I separately imported the ontology and instance data, queried the factory-to-warehouse-to-bicycle-to-frame path, and reproduced that path through Python. I also tested accepted and rejected product inserts. The strongest validation evidence is the Python response identifying a missing productCode. Along the way I encountered environment errors, an inconsistent Protégé model, a rejected shapes upload, and graph-display settings that hid useful connections. The later City Bicycle experiment remains incomplete. I also explored component-cycle checks and a possible cloud research environment, but their evidence and completion status differ from the verified GraphDB checks.

### What this expanded report covers

The recent work follows the GraphDB import, validation and Python connection described in the previous progress report. To preserve the full development history, this version also includes the earlier learning examples, repeated attempts, prepared query variants, failures and research ideas. The exact earlier update sent to Dean Singh was not recovered, so no more precise meeting-to-meeting boundary is assumed.

| Evidence label | Meaning in this report |
| --- | --- |
| Recorded result | Visible in an original screenshot, retained notebook output or original terminal text. |
| Source inspection | Present in the supplied code, ontology, data, query, shape or proposal. This proves preparation or implementation, not a successful run. |
| Historical account | Recovered discussion describes the attempt, but the original output or exact test files are missing. No verified count or pass/fail is assigned. |
| Planned / unverified | An idea, suggested exercise or unfinished check without a recovered execution result. |

The screenshot appendix preserves all 60 recovered captures in order, including two exact duplicate pairs. Repeated captures are not automatically counted as separate executions. No fresh execution was used to manufacture historical results.

Reading guide: Sections 1–9 cover the earlier examples and local pipeline; Sections 10–13 cover GraphDB; Section 14 records research ideas; Sections 15–18 separate completion, missing evidence and sources. Appendix A preserves every recovered screenshot.

### 1. Foundations before the supply-chain demonstration

The earlier examples established how classes, individuals, relationships, literals, inverse properties, disjointness and property chains fit together. These are supporting experiments, separate from the later supply-chain repository.

The November 12 proposal also records earlier Pizza/university ontology work, DL queries and HermiT consistency explanations. The Pizza file and those original reasoner sessions were not recovered, so they remain prior work described in the proposal rather than independently verified runs.

| Artifact | Example actually present | What is established |
| --- | --- | --- |
| person.rdf | Male and Female under Person; john hasSiblings mary; hasSiblings is symmetric; hasChild is inverse of hasParents. | The model and sample assertions exist. A retained reasoner output for the inferred reverse sibling/parent links is missing. |
| Hospital.owx | John_Doe is a Patient and hasPatientID 1234. Despite its extension, the contents are Turtle. | A small literal-valued identifier model exists. No original validation output accompanies it. |
| Hospital_Ontology.owx | Patient, Doctor, PatientID and BloodType; blood-type subclasses; functional hasBloodType; inverse-functional hasPatientID and isTreating; asymmetric isTreating. | A richer OWL/XML model exists, with domain/range and disjointness experiments. |
| University_Multihop.owl | Student to Course via isEnrolledIn; Course to Professor via isTaughtBy; property chain defines hasProfessor. | The ontology and generating notebook are available. |
| Genetics.owl | Yashas hasParent Dad; Dad hasParent Grandpa; hasParent/hasParent defines hasGrandparent. | The family-path example is present. This is not evidence of a genetic-inheritance inference. |

#### A concrete modeling mistake in the hospital example

Hospital_Ontology.owx includes Type_A_Negative hasBloodType John_Doe. The declared domain and range would classify the subject as a Patient and John_Doe as a BloodType. Those classes are declared disjoint. This is a source-based explanation of a likely contradiction, not a recovered reasoner verdict for that file. It illustrates why the direction of a relationship matters.

#### Generated examples with retained outputs

data_generate.ipynb retains “Success! University_Multihop.owl has been generated.” and “Genetics.owl created!” The university example contains students Yashas, Alice, Bob and Charlie, courses AIT_626, ECE_554, CS_101 and CS_400, and professors Dr_Liao, Dr_Smith and Dr_Johnson. For example, Yashas is enrolled in AIT_626, which is taught by Dr_Liao. The property chain expresses the intended student-to-professor relationship; the retained notebook output proves file generation, not a separately observed reasoner result.

Source: person.rdf; Hospital.owx; Hospital_Ontology.owx; data_generate.ipynb; University_Multihop.owl; Genetics.owl.

### 2. Employee validation: a useful failed gate

The employee notebook, tech_py.ipynb, builds an RDF graph in Python and applies different SHACL rules to Managers and Developers. Its retained output shows both the intended audit behavior and a control-flow problem.

| Record | Input and rule | Original result |
| --- | --- | --- |
| Alice | Manager on Project_Apollo, clearance 4. Manager shape requires the value 5. | HasValueConstraintComponent violation. |
| Bob | Developer on Project_Apollo, clearance 3. Developer shape requires an integer no greater than 4. | No Bob violation is listed in the retained report. |
| Charlie | Developer on Project_Zeus, clearance "Level 2" stored as a string. | DatatypeConstraintComponent and MaxInclusiveConstraintComponent violations. |

```text
--- RUNNING SHACL SECURITY AUDIT ---
Audit Passed? False
Validation Report
Conforms: False
Results (3):
```

The three reported results are constraint violations, not three different invalid employees: Charlie accounts for two results and Alice for one. The range-related result is reported by this validator even though Charlie’s value is a string.

#### What failed after the audit

The notebook prints the report when conforms is false, but then continues into SPARQL unconditionally. The section labeled “EXTRACTING VALID ROSTER” prints every employee, including the records that failed validation:

```text
Employee: Alice | Project: Project_Apollo | Clearance: 4
Employee: Bob | Project: Project_Apollo | Clearance: 3
Employee: Charlie | Project: Project_Zeus | Clearance: Level 2
```

This demonstrated that running SHACL is not enough to stop bad data from reaching the next stage. The later course and supply-chain code adds an explicit branch that stops processing when validation fails. That change is visible in the code; a separate original run proving every gate branch is not available.

#### Remaining detail in this early prototype

The manager rule uses sh:hasValue 5. The rule text says “exactly level 5,” but the supplied shape does not also set a maximum count. The source therefore requires the value 5 to be present; it does not by itself forbid an additional clearance value. This is a source-review finding to keep separate from the three observed violations.

Source: tech_py.ipynb, retained cell output. The uploaded and project-source copies match.

### 3. Course pipeline variants and alternative ordering

| Version / repeated file | What changed or was tried | Execution evidence |
| --- | --- | --- |
| main.py and main(1).py | Build CS101, CS201 and CS301 with credits 3. CS301 requires CS201, which requires CS101. Run SHACL first, then an external multihop query only if valid. | Both source files are byte-identical. No original terminal output was recovered for this version. |
| main_updated-v2.py | Adds AIT626_NLP_Theory and ECE554_Embedded_ML; AIT626 requires CS301 and ECE554 requires CS201. Adds a third stage for the basic extraction query. | A changed source version exists. Its successful and failed runs are not recorded in the recovered outputs. |
| extract_multihop.rq and extract_multihop(1).rq | Match start prerequisite mid, then mid prerequisite end; exclude start=end and shorten URI labels. | The copies are identical. This is an explicit two-edge path, not an unlimited prerequisite traversal. |
| extract.rq and extract(1).rq | Select course names and credits, filter credits=3 and sort by name. | Identical copies of the filtered query; no original results table recovered. |
| rules.shacl and rules(1).shacl | Require each present credit value to be an integer from 1 to 4. | Identical rules. No minCount is supplied, so this shape alone does not require a credit value to exist. |

#### Examples that were prepared, not proven runs

The README examples propose replacing a credit with the string “Three” or integer 5 to make the validation gate halt. Its sample “Audit Passed” and course output are illustrative documentation, not original execution evidence. For the basic chain, CS301 → CS201 → CS101 is a path implied by the source data; the report does not claim a captured result row for that run.

#### A second ordering: query, validate the result, then process

simple_pipeline.py explores SPARQL → SHACL → Python. It uses CONSTRUCT to return an RDF graph of courses and credits. The credit pattern is OPTIONAL so a course with missing credits remains a target for validation instead of disappearing from the result. Unlike the earlier rules.shacl, this embedded shape requires exactly one credit value as well as integer type and the 1–4 range. The script also stops on an empty result. The code is available; no original run output for this variant was recovered.

Source: main.py; main(1).py; main_updated-v2.py; extract*.rq; rules*.shacl; README.md and README(1).md; simple_pipeline.py.

### 4. Supply-chain ontology development in Protégé

The class-tree captures preserve several versions of the model. They should be read as snapshots of an evolving design, not as a complete edit history.

| Capture / stage | Observed design | Difference from the earlier view |
| --- | --- | --- |
| S03 and S04 | Wholesaler and Distributor at the top level. Organization contains Retailer, Carrier, Manufacturer and Supplier. Order, OrderLine and ProductBatch are present. | The same early arrangement is captured twice. |
| S05 | Wholesaler and Distributor moved under Organization. Order, OrderLine, Carrier and ProductBatch remain visible. | Organization categories are grouped together. |
| S06 | Component, Location, Organization and Product form the simpler core. Location has Store and Warehouse; Organization has Wholesaler, Distributor, Manufacturer, Retailer and Supplier. | Order, OrderLine, Carrier and ProductBatch are no longer visible in this snapshot. |
| S07 and S08 | locationCode is functional, with Location domain and string range. Inferred hierarchy shows Location disjoint with Component, Product and Organization. | Moves from arranging classes to identifier and logical-constraint inspection. |

#### Logical relationships in the supplied core ontology

| Feature | Concrete example in SupplyChain.rdf |
| --- | --- |
| Subclass structure | Manufacturer and Supplier are kinds of Organization; Warehouse and Store are kinds of Location. |
| Inverse relationships | manufacturedBy / manufacturesProduct; componentSuppliedBy / suppliesComponent; operatedBy / operatesLocation; suppliedBy / suppliesTo; downstreamOf / upstreamOf. |
| Chains and transitivity | requiresComponent then componentSuppliedBy defines dependsOnSupplier. operatesLocation then stocksProduct defines stocksAtLocation. upstreamOf is transitive; suppliesTo is a subproperty of upstreamOf. |
| Identifier properties | productCode, componentCode, organizationCode and locationCode are functional datatype properties. |

#### Factory identity experiment and observed inconsistency

S19–S20 show FactoryA and FactoryB as distinct Manufacturers. S21 shows TestBicycle as a Product without visible property values. S22 reports inconsistency while FactoryA has manufacturedBy FactoryC. In the supplied model, that property has Product domain, while Manufacturer is an Organization, disjoint with Product. This could explain the contradiction; the complete explanation and repaired model are missing.

The current ontology does not declare manufacturedBy functional. The captures therefore do not establish a completed “multiple manufacturers imply sameAs” experiment. Product and Component are also not declared disjoint in this supplied version. These details matter when comparing older experiments with the current model.

Source: SupplyChain.rdf; S03–S08 and S18–S22.

### 5. Ontology files, saved data and version differences

#### The schema and the records were separate materials

SupplyChain.rdf defines the vocabulary and logical relationships. supplychain_data.ttl holds the concrete demo records. The packaged SupplyChain.owl is byte-for-byte the same ontology as SupplyChain.rdf and remains RDF/XML. The filename change did not create new domain content.

| Record in the data | Key facts |
| --- | --- |
| factory | Manufacturer; Demo Factory; organizationCode ORG-001; operates warehouse; stocksAtLocation bicycle. |
| warehouse | Warehouse; Demo Warehouse; stocksProduct bicycle. |
| bicycle | Product; BIKE-001; Bicycle; manufacturedBy factory; requiresComponent frame. |
| frame | Component; componentName Frame. |
| batch and receipt | Batch is for bicycle, produced 2026-11-16 at 09:00 UTC. Receipt links the batch to warehouse at 11:00 UTC. |
| helmet | Product; HELMET-001; Helmet. Present in the supplied saved data, though the built-in DEMO_DATA source does not include it. |

#### Variants that must not be treated as interchangeable

| Variant | Verified difference / significance |
| --- | --- |
| supplychain.owx | Save dialogs select OWL/XML, and a later directory lists the file beside SupplyChain.rdf [S12–S14]. Its actual contents were not recovered. The runner explicitly parses RDF/XML, so extension changes alone do not establish parser compatibility. |
| Original query versus later query snapshot | The original supplychain.sparql is 615 bytes and holds a product listing plus an insertion example. The project-source and packaged query are 3,270 bytes and preserve many commented experiments. |
| Two supplychain_test.ttl copies | The uploaded 1,066-byte test file is identical to supplychain_data.ttl. The current project-source test file additionally contains gloves with GLOVE-001 and name Gloves. A filename containing “test” does not establish an executed test. |
| Pipeline package | SupplyChain_OWL_Pipeline.zip preserves the original model and changes the default ontology filename to SupplyChain.owl; it includes separate query exercises. |
| Standalone integrated example | SupplyChain_OWL_SHACL_Integrated_Example.zip is a different, smaller teaching model. Its README explicitly says it does not replace the original files. |

A model-alignment gap remains: ProductBatch, StockReceipt, batch/receipt links and timestamps occur in the data and shapes, but their declarations are absent from the supplied core ontology. Their use in the demo should not be described as a fully documented extension of that ontology.

Source: SupplyChain.rdf; both ZIP archives; supplied data/test variants; supplychain.sparql variants; S12–S14.

### 6. Local supply-chain runner and setup problems

The main local runner implements more than a query demonstration. Its source separates loading, validation, querying and checked persistence. The following describes source behavior; only the specific retained outputs below are counted as executed evidence.

| Stage | Behavior implemented in supplychain_pipeline.py |
| --- | --- |
| Load | Parse the ontology as RDF/XML. Prefer existing --state data; otherwise use --data or --demo. --data and --demo are mutually exclusive. |
| Audit existing graph | Run pySHACL on the loaded graph with inference="none". Stop when it does not conform. |
| Read | Apply OWL RL expansion in memory for SELECT, ASK, CONSTRUCT or DESCRIBE. Do not save inferred triples. |
| Update | Apply INSERT/DELETE to a temporary copy, prohibit ontology-triple removal, validate the proposed state, and save asserted instance data only if it conforms. |
| Persistence and scope | Use a file lock and atomic replacement; avoid rewriting an isomorphic unchanged graph. Restrict operations to a single default graph and reject GRAPH, SERVICE, FROM, USING and WITH. |

#### Original successful demo output

```text
python supplychain_pipeline.py --demo
Graph loaded: 136 asserted triples
SHACL check before SPARQL execution
Validation Report
Conforms: True
subject,predicate,object
```

Pasted text.txt then contains the whole-graph CSV output, including application triples and inference-related statements such as reflexive sameAs and datatype axioms. S11 separately shows a filtered application-data query and terminal rows for warehouse, receipt and frame. The 136 figure belongs to that local run. It is not a current GraphDB repository size or a count of the later displayed CSV rows.

#### Two different environment failures were recorded

| Attempt | Observed result | What is missing |
| --- | --- | --- |
| Activate from nested package folder [S15] | ontology/Scripts/activate failed with CommandNotFoundException. S16 is the exact same image. | No corrected activation command is shown. S17 only locates the environment directory. |
| Launch direct Python 3.14 [S23] | ModuleNotFoundError: No module named filelock at the import. | No installation/fix transcript is shown for that interpreter. Later successful Python requests establish that work continued in another recorded shell state. |

The main runner does not perform a separate complete OWL consistency check. A SHACL pass and OWL RL query expansion must not be reported as proof of full OWL 2 DL consistency.

Source: supplychain_pipeline.py; Pasted text.txt; S10–S11, S15–S17, S23.

### 7. Local SPARQL experiments and prepared variants

The enlarged supplychain.sparql file preserves commented alternatives as well as its final active query. Keeping an experiment in a file is evidence of preparation. It is not proof that every block ran. The two gloves insertion occurrences are retained separately below.

| Experiment / variant | Prepared change and evidence |
| --- | --- |
| LQ01 Product list with optional name | Require Product and productCode; include productName if present; sort by code.<br>Status: Active original/later query variants. Exact retained result table missing. |
| LQ02 Product list with required name | Require code and name, so products with no name would be omitted.<br>Status: Commented alternative in the larger query file. |
| LQ03 Whole graph | SELECT subject, predicate, object; sort all three.<br>Status: Original CSV output retained in Pasted text.txt after a conforming audit. |
| LQ04 Demo records only | Filter record IRIs to demo namespace and predicates to sc: or useful types; exclude owl:Thing type.<br>Status: Query text and visible returned rows in S11. |
| LQ05 Helmet insert | Add helmet as Product with HELMET-001 and name Helmet.<br>Status: Prepared block; helmet exists in supplied saved data. Exact insertion receipt missing. |
| LQ06 Warehouse ASK | Ask whether warehouse is a Location.<br>Status: Prepared query. No original Boolean output recovered. |
| LQ07 CONSTRUCT | Build receipt-to-location and batch-to-product triples.<br>Status: Prepared query; no original returned graph recovered. |
| LQ08 DESCRIBE helmet | Inspect the helmet resource.<br>Status: Prepared query; no original returned description recovered. |
| LQ09 Gloves insert, first occurrence | Insert Product gloves, GLOVE-001, name Gloves.<br>Status: Commented block. A project-source test snapshot contains gloves, but exact run/save link is absent. |
| LQ10 Gloves rename | DELETE old name and INSERT Cycling Gloves.<br>Status: Prepared modify operation. No result or final renamed snapshot recovered. |
| LQ11 Gloves deletion | DELETE WHERE gloves has any property/value.<br>Status: Prepared deletion. No original deletion receipt recovered. |
| LQ12 Duplicate code | Insert helmetCopy with " helmet-001 ", varying case and surrounding whitespace.<br>Status: Prepared negative test for normalized uniqueness; no original rejection output recovered. |
| LQ13 Missing code | Insert uncoded with a product name but no productCode.<br>Status: Prepared local test. Later GraphDB tests separately verify missing-code rejection. |
| LQ14 Wrong manufacturer class | Set helmet manufacturedBy warehouse.<br>Status: Prepared negative relationship test; no original local output recovered. |
| LQ15 Receipt before production | Change receipt time to 08:00 UTC, before the 09:00 production time.<br>Status: Prepared negative temporal test; no original update output recovered. |
| LQ16 Gloves insert, second occurrence | The same GLOVE-001/Gloves insertion appears again later in the file.<br>Status: Repeated prepared block, not proof of a second execution or a different result. |

Source: Original 615-byte supplychain.sparql; 3,270-byte project/packaged version; queries/01–04; S11; Pasted text.txt.

### 8. SHACL rule coverage versus tested coverage

The supplied supplychain_basic.shacl goes beyond a single missing-code rule. The distinction below prevents the presence of a rule from being mistaken for a verified result.

| Rule family in the supplied source | Example and intended check | Recovered test coverage |
| --- | --- | --- |
| Resource classes and relationship values | A manufacturedBy target must be a Manufacturer; required components must be Component resources. Subjects using product properties must satisfy ProductShape. | Local negative examples prepared; specific GraphDB relationship-type rejection not recovered. |
| Names and identifiers | Non-empty strings for names; identifier cardinality/type restrictions. Named organizations require a registered code. | Demo data supplies ORG-001. Individual negative outcomes for the organization/code/name cases are missing. |
| Required product code | Exactly one non-blank productCode; string datatype, min/max count and non-whitespace pattern. | GraphDB missing-code failure directly verified in Python [S44]; valid products accepted [S39, S44]. Blank, multiple-code and wrong-datatype cases not individually verified. |
| Code uniqueness | Compare different products after trimming whitespace and normalizing letter case. | Exact and normalized duplicate fixtures are prepared; original rejection output missing. |
| Production-ready product | Batch-linked products must have a component and a recorded manufacturer, including the inverse manufacturer route. | Baseline has both links. No isolated failing production-readiness test recovered. |
| Batch record | Exactly one batchProduct and a production dateTime with timezone. | Baseline data exists; missing/multiple/timestamp-datatype tests unverified. |
| Receipt record | Exactly one valid batch, location and receipt timestamp with timezone; production must not be later than receipt. | Early-receipt fixture and timestamp-update example exist; original violation report missing. |
| Warehouse stock backing | A stocked product needs a receipt for a batch of that product at the location. | Baseline receipt supplied; separate missing-receipt rejection unverified. |
| Organization stock backing | Organization stock must be backed by receipt at a location it operates. | Rule and baseline links exist; separate failing update unverified. |
| Component cycles | No dedicated cycle rule exists in the recovered basic shapes file. | Historical cycle-specific variants discussed separately on the next page; GraphDB cycle enforcement unverified. |

A passing baseline does not independently test every rule. ProductShape requires a code; the extra manufacturer and component links are required by ProductionReadyProductShape in batch/stock workflows. Accepting a standalone product therefore does not prove complete traceability for that new product.

Source: supplychain_basic.shacl; supplied demo data; local query variants; S39–S44. SHACL reference: R1.

### 9. Negative fixtures, component cycles and standalone example

#### Corrupted saved-data fixture

| Prepared record | Deliberate problem | What the recovered record proves |
| --- | --- | --- |
| brokenBike | Product has no productCode and manufacturedBy points to warehouse. | The fixture combines missing identifier and wrong relationship class. |
| duplicateHelmet | A different product uses HELMET-001, already used by helmet. | An exact duplicate-code fixture was written. |
| earlyReceipt | Receipt is at 08:00 UTC for a batch produced at 09:00 UTC. | A receipt-before-production fixture was written. |

S23 shows a command typed to read supplychain_corrupted.ttl with queries/01_read_products.sparql. No result of that command is visible. The prepared file is available, so the fixture can be reviewed, but a verified initial-audit rejection, violation count and no-write result are not claimed.

#### Two different component-cycle attempts were discussed

The recovered discussion describes an insertion of metalTube and two requiresComponent links, frame → metalTube and metalTube → frame. It also describes a combined shapes file and a later isolated cycle-only file. The original output text and the exact cycle files were not recovered, so the following is a historical account rather than verified pass/fail evidence.

| Historical variant | Reported difference in the discussion | What remains unverified |
| --- | --- | --- |
| Combined supplychain_cycle_test.shacl | The attempted update was described as encountering Product-class and missing-product-code complaints for the component nodes, without a cycle-specific complaint. | Original report, exact shape text and exact update are absent. No result count is carried into the verified results. |
| Isolated supplychain_cycle_only.shacl | The later account describes a cycle-specific message on frame and metalTube after separating the cycle rule. | Original report and rule are absent. This does not establish that GraphDB ran or enforced the cycle rule. |

There is a source-based reason to revisit the test model: requiresComponent has Product domain, and ProductShape also targets subjects of requiresComponent. Using that same property for component-to-component dependencies can trigger product requirements. Before repeating the cycle test, the intended meaning of component dependencies needs to be settled. A separate component-dependency relationship is a possible design change, not completed work.

#### Separate OWL + SHACL integrated teaching package

The smaller package includes read, inverse-inference, missing-code, disjoint-class and valid-insert exercises. It implements a limited OWL RL contradiction check in addition to SHACL and restricts updates to a single INSERT DATA. Its README explicitly labels the listed outcomes as expected and unverified. The suggested exercise of removing BIKE-001 from saved data is also a plan, not an observed result. These exercises are not merged with the original model or counted as successful runs.

Source: supplychain_corrupted.ttl; S23 and the file list in S44; recovered discussion; both cycle files and original cycle outputs missing; standalone package and README(2).md.

### 10. GraphDB setup and separate imports

I moved from file-based processing to GraphDB Workbench at localhost:7200. The recovered screens show GraphDB 11.5.3. The first welcome screen had no valid license and no accessible repository, and the desktop log repeated the license warning [S24–S25]. Later imports and queries show that I reached a usable setup, but the exact license-resolution step is not captured.

| Step | Recorded action and result |
| --- | --- |
| Repository settings [S26–S27] | Prepared supplychain with OWL2-RL Optimized. SHACL validation and consistency checks were unchecked in this initial creation form. This is separate from the later supplychain-validation repository. |
| Ontology upload [S28–S29] | Workbench > Import > Upload RDF files; context from data; replacement unchecked. SupplyChain.owl imported successfully with 114 statements added. |
| Separate instance import [S33] | supplychain-validation history lists SupplyChain.owl with 114 and supplychain_data.ttl with 25 statements added. |
| Shapes upload failed [S34–S35] | The .shacl file reached the reserved context but returned RDF Parse Error: Invalid file format. |
| Shapes upload succeeded [S36] | The later Turtle-named supplychain_basic.ttl imported successfully into the reserved SHACL shapes graph. |

http://rdf4j.org/schema/rdf4j#SHACLShapeGraph

_[See screenshot S36](#s36)_

_Selected exhibit 1: import history. The ontology and instance data were imported separately. The failed .shacl attempt and later successful Turtle shapes import are both preserved. [S36]_

The import figures describe specific upload events, not the repository’s final stored or inferred total. The later validation repository’s complete creation settings are missing. Its Python SHACL response is stronger evidence of actual validation than the initial supplychain creation form. The exact bytes of the renamed supplychain_basic.ttl were not recovered, so complete rule-by-rule GraphDB coverage is not inferred from a successful import.

Source: S24–S36. GraphDB SHACL documentation: R2.

### 11. Traceability queries after upload

#### The factory, warehouse, bicycle and frame path

```sparql
PREFIX sc: <http://example.com/supplychain#>
SELECT ?factory ?warehouse ?product ?component WHERE {
  ?factory sc:operatesLocation ?warehouse .
  ?warehouse sc:stocksProduct ?product .
  ?product sc:requiresComponent ?component .
}
```

| factory | warehouse | product | component |
| --- | --- | --- | --- |
| demo:factory | demo:warehouse | demo:bicycle | demo:frame |

Workbench reports one result row [S30]. The Python client later connects to supplychain-validation and also prints Results found: 1 with the same four entities [S43]. These are separate access paths with the same recovered result. They are not evidence of a large dataset or multiple supply chains.

_[See screenshot S30](#s30)_

_Selected exhibit 2: traceability result. This result detail shows the factory, warehouse, bicycle and frame in one row. The exact query is reproduced above; the complete capture is S30 in the appendix. [S30]_

#### Other recorded query results

| Query / inspection | Original result and limit |
| --- | --- |
| Bicycle types [S32] | Two displayed rows: owl:Thing and sc:Product. |
| validBicycle properties [S40] | Five rows: Product type, Thing type, sameAs self, productCode and productName. The insert itself added only three statements. |
| Schema inspection [S60] | Visible rows 43–63 include subclass, disjointness, equivalentClass and sameAs statements. Full query and overall result count are not visible. |

The successful three-link query joins the displayed relationships directly. It does not by itself isolate proof that each OWL property chain, inverse rule or transitive rule fired. Those reasoning features need their own before/after tests.

Other tabs visible in S57 are ProductName&code, BicycleRelationships, 3hop, multikop, ProductSameManufacturer, CircularComponent, missingProductCode, OWLInsprct, insertCityBike and Unnamed. Their labels preserve additional lines of investigation. The capture does not show the inactive tabs’ full text or results, so it cannot establish a completed same-manufacturer or GraphDB cycle test.

Source: S30–S32, S40, S43, S60. SPARQL reference: R3.

### 12. Accepted and rejected GraphDB updates, including repeats

| Record | Request / follow-up | Original outcome |
| --- | --- | --- |
| First missing-code capture [S37] | INSERT invalidBicycle as Product, without productCode. | HTTP 500. Detailed validation body is not shown. |
| First read-back [S38] | ASK whether invalidBicycle has any property/value. | NO. No triples for that subject were returned. |
| Valid Workbench insert [S39] | validBicycle with BIKE-VALID-001 and name Test Bicycle. | 3 statements added. |
| Read accepted product [S40] | SELECT all property/value pairs for validBicycle. | 5 displayed rows, including inferred/self statements. |
| Repeated invalid capture [S41] | The same no-code invalidBicycle request is shown again. | HTTP 500 again. A distinct capture, without a verified execution timestamp. |
| Repeated read-back [S42] | ASK again for invalidBicycle triples. | NO again. The later check has the same result. |
| Python valid test [S44] | pythonValidBike with BIKE-PY-001 and Python Test Bicycle. | SUCCESS: 204. No separate stored-property read-back for that Python subject is captured. |
| Python invalid test [S44] | pythonInvalidBike, missing the required productCode. | REJECTED / HTTP ERROR: 500, with a SHACL validation report. |

#### What the detailed Python rejection proves

The response identifies pythonInvalidBike, result path productCode, source constraint MinCountConstraintComponent and conforms false. Its shape requires minCount 1 and reports “Each product needs exactly one non-blank productCode.” This verifies a SHACL missing-value rejection. The other HTTP 500 captures lack this detailed body.

_[See screenshot S44](#s44)_

_Selected exhibit 3: Python update checks. The terminal records an accepted valid product, then a rejected product and the productCode validation details. [S44]_

Source: S37–S44. These are recorded checks, not a complete validation test suite.

### 13. Graph exploration, display failures and City Bicycle

The graph views changed several times while I tried to make the supply chain easier to inspect. The repository selector also changes between supplychain and supplychain-validation in the captures, so the whole sequence is not treated as a single continuously documented database state.

| Attempt / repeated view | Different result or limitation |
| --- | --- |
| Initial connected neighborhood [S31] | Bicycle is shown with warehouse, frame, factory and batch links. |
| Broad schema/instance view [S45] | Product, types, domains/ranges and data are mixed, making the display less focused. |
| Preferred predicates, first entry [S46] | productName/productCode are entered as a combined value; no demonstrated corrected filter. |
| Broad view again [S47, S48] | The mixed graph remains. S48 is byte-identical to S47, not proof of another query. |
| Preferred predicates edited again [S49] | Another incomplete/combined entry is visible. No final success is shown in that settings form. |
| Separate name/code filter [S50] | With Show preferred predicates only selected, bicycle is isolated. These are literal-valued properties; the screenshot proves the display, not deleted stored links. |
| Connected view recovered [S51] | Warehouse, factory, frame and batch links are visible again. The exact corrective setting sequence is not fully captured. |
| productName as focus [S52–S54] | Schema/inferred view first, then two separate isolated-property captures showing 0 connections. No improved result appears in the second isolated view. |
| IRI and ontology lookups [S55–S56] | A mistyped exaample.com input is visible, followed by opening the ontology IRI. The latter is an ontology resource, not the bicycle record. |

#### City Bicycle: an unfinished new-record experiment

```sparql
INSERT DATA {
  demo:cityBike a sc:Product ;
    sc:productName "City Bicycle" .
}
```

S57 records HTTP 500 for this no-code request. S58 shows a lookup moving from a label-like candidate to the demo/cityBike IRI suggestion. S59 then shows cityBike with 0 connections displayed. A successful corrected insert, its full stored properties and completed manufacturer/component links are not captured. The later isolated view cannot establish that the rejected request succeeded. The next check is a direct stored-property query, followed by a corrected insert and a traceability read-back.

Source: S31, S45–S60. Query-tab labels visible in S57 are not proof that every named query was executed.

### 14. Research ideas and broader architecture

#### Persistent graph and a university-managed cloud pilot

The November 12 AWS Semantic Web Research Access Proposal documents a proposed research environment, rather than a deployed system. It connects the local Protégé/Python work to a persistent graph, repeatable validation and measurable experiments.

| Idea in the proposal | Intended role | Current evidence |
| --- | --- | --- |
| Neptune, S3 and EC2 | Persistent RDF/SPARQL store; source/snapshot/report files; Python, pySHACL and reasoner jobs. | Written proposal. No provisioning, cloud import or measured cloud query result recovered. |
| VPC, IAM Identity Center, monitoring and budgets | University-managed access, private network controls, logs and a priced pilot ceiling. | Proposed setup. No deployed configuration or approved cost estimate recovered. |
| Separate validation and OWL reasoning | Run SHACL and HermiT on controlled snapshots; keep asserted data, inferred data and reports separate. | Design goal. GraphDB demo and local OWL RL work do not establish this full workflow. |
| Performance comparison | Compare ingest time, query latency, graph size, reasoning cost and validation cost; reproduce local and persistent results. | Research question. No timing dataset, repeated benchmark or scale study recovered. |
| Later virtual knowledge graph | RDS PostgreSQL plus Ontop on ECS/Fargate for relational-to-RDF access without first copying everything. | Future extension, not implemented evidence. |
| Optional GraphRAG work | Bedrock/OpenSearch as later exploration, after a reproducible graph/validation baseline. | Optional proposal item; no completed experiment recovered. |

#### Other ideas retained in the project discussion

The recovered discussion also mentions one unified GraphDB-facing Python pipeline, comparison with the file runner, larger datasets, more property-chain and reasoning tests, and governance/automation. Those remain ideas unless a supplied source or output demonstrates implementation. Separate query files in queries/ were preferred for experiments so earlier queries could be retained; the packaged exercises support that workflow.

Earlier conceptual questions concerned what RDF, OWL and RDFLib each contribute, whether a saved ontology is already a knowledge graph, how file/memory storage differs from a database, and how a materialized graph differs from a virtual knowledge graph. These were learning and design discussions, not completed database or virtualization deployments.

#### Reference architecture that was collected

S09 is a reference diagram, not a build record. Its data layer includes federation, catalog, lineage, documents and lexical/GraphRAG stores. Its knowledge layer includes a graph database, reasoner, ontology catalog/versioning and mappings such as RML/R2RML/OBDA. Higher layers include context/memory graphs, truth maintenance, ontology induction/evaluation and user/agent/API/SPARQL/SQL interfaces. Governance includes version control, audit logs and access controls; orchestration includes maintenance/entity resolution and business-question agents. No completed implementation of these wider layers is claimed.

Source: AWS_Semantic_Web_Research_Access_Proposal.docx; S01–S02 and S09; recovered project discussion. Technology references: R4–R6.

### 15. Completed work, unfinished checks and review priorities

| Status | Work and practical meaning |
| --- | --- |
| Recorded, completed demonstrations | Generated university and family-path OWL files; ran the employee audit and observed its failure; ran a conforming local supply-chain demo; imported ontology and instance data separately into GraphDB; imported shapes after a failed attempt; queried the traceability path in Workbench and Python; accepted valid products and recorded a SHACL missing-code rejection; inspected graph/schema results. |
| Implemented/prepared in source | Local checked-update runner; expanded supply-chain shapes; course gate variants; CONSTRUCT-then-validate pipeline; insert/update/delete/ASK/CONSTRUCT/DESCRIBE examples; duplicate-code, wrong-class, early-receipt and corrupted-state fixtures; a separate small OWL+SHACL package. |
| Incomplete or unverified | City Bicycle accepted insertion and complete links; original local cycle outputs; cycle-rule enforcement inside GraphDB; independent coverage of every supplied SHACL rule; full OWL consistency and reasoning-rule tests; state-write/rollback/locking behavior under failure; larger data, benchmarks and cloud deployment. |

#### What I would like reviewed

First, the meaning of component-to-component dependencies needs to be settled before expanding the cycle rule. Second, ProductBatch and StockReceipt should be aligned across the ontology, data and shapes. Third, I need to choose the next research target: a small reproducible validation suite and local-versus-GraphDB comparison would provide stronger evidence before a larger cloud pilot.

#### Next experiments, with concrete evidence to save

| Next check | Evidence needed for a reviewable result |
| --- | --- |
| City Bicycle | Full SELECT of stored properties; accepted corrected insert with unique productCode; manufacturer/component links; traceability row afterward. |
| Component cycle | Save the exact ontology, shape and update. Run an acyclic control and a deliberate cycle, record the full report, then verify repository/file state after rejection. Repeat in GraphDB as a separate test. |
| Other negative fixtures | Run missing/blank/multiple/duplicate codes, wrong manufacturer class and early receipt independently, so one unrelated violation does not hide the rule being tested. |
| Persistence and reasoning | Save before/after asserted exports and output reports; isolate inverse, property-chain and transitive expectations; compare the same queries and data in the local runner and GraphDB. |

These are proposed next steps. They are not retrospective test results.

### 16. Missing records and how to read the evidence

This report is comprehensive for the recoverable material, not a claim that every unrecorded action has been reconstructed. The following gaps affect what can be concluded:

| Missing or partial record | Effect on the report |
| --- | --- |
| Exact previous update and full earlier chat transcript | The report includes the known foundations and later work, but cannot assign every experiment to a precise meeting interval or recover every spoken idea. |
| Earlier local rerun outputs | Discussion mentions an earlier demo audit, installing filelock and rerunning a product listing, and a later local multihop run. Original outputs are incomplete; their recalled graph-size figures are not reported as verified measurements. |
| Original local cycle reports and cycle-specific files | The two described variants are retained as a historical account. No verified violation count or cycle pass/fail is claimed. |
| Full graphdb_client.py and graphdb_update_test.py files | The screenshots prove their recorded read/update results and show part of the code. A complete independently reviewable client source is missing. |
| Renamed supplychain_basic.ttl bytes and validation-repository configuration | Successful shapes import and one specific SHACL rejection are verified. Exact parity with every rule in the supplied .shacl cannot be proved. |
| supplychain.owx contents and Protégé explanation/repair | Save workflow, directory presence and inconsistency warning are visible. The saved OWL/XML model and complete reasoner explanation are missing. |
| City Bicycle final state and accepted corrected insert | The failed request and isolated view are retained. Completion is not claimed. |
| Original outputs for most prepared query/update exercises | Commented query text, fixtures and README expectations are not promoted to executed results. |
| Benchmark logs and cloud provisioning records | No scale, performance, cost or deployment result is claimed. |

#### Screenshot selection for a quick review, in order

1. S36, import history: separates ontology, instance data and shapes, and preserves the failed/successful upload sequence.
2. S30, traceability query: shows the exact three-link question and its one returned row.
3. S44, Python update tests: shows accepted and rejected updates and the precise missing-code constraint. These three selected exhibits are enlarged in Sections 10–12; the appendix preserves all the other captures.

#### Counting and ordering rules

Import counts, returned rows, inserted statements and inferred statements are different measurements. They are labeled separately. Filename/upload sequence is used to organize screenshots; it is not treated as a precise execution timestamp, especially across time zones. S16 repeats the exact bytes of S15, and S48 repeats S47. The other similar screenshots remain separate records, but similarity or a new filename does not prove a new command was executed.

### 17. Source inventory: prototypes and local supply-chain work

| Available file(s) | What was reviewed |
| --- | --- |
| person.rdf; Hospital.owx; Hospital_Ontology.owx | Small family/identity and hospital OWL examples, including serialization differences and logical constraints. |
| data_generate.ipynb; University_Multihop.owl; Genetics.owl | Two generators, retained creation outputs, generated models and sample individuals. |
| tech_py.ipynb, including current project copy | Employee source, retained three-violation report and subsequent unfiltered roster output. The copies match. |
| main.py; main(1).py; main_updated-v2.py | Two identical base copies and a later expanded course pipeline. |
| extract.rq; extract(1).rq; extract_multihop.rq; extract_multihop(1).rq | Basic filtered extraction and explicit two-edge prerequisite query, with repeated identical copies. |
| rules.shacl; rules(1).shacl; README.md; README(1).md | Identical repeated course shapes and documentation. README sample outputs treated as examples. |
| simple_pipeline.py | CONSTRUCT result validation followed by Python processing. |
| SupplyChain.rdf; project-source copy; packaged SupplyChain.owl | Original supply-chain ontology and identical packaged ontology content. |
| supplychain_pipeline.py; current project copy; package variant | Local runner, source behavior and package default ontology filename adaptation. |
| supplychain_basic.shacl; current project and packaged copies | Full rules source. Renamed GraphDB .ttl file is visible in screenshots but unavailable as exact recovered bytes. |
| supplychain.sparql, original and later snapshots | Original product list versus later file with preserved commented query/update attempts. |
| supplychain_data.ttl; supplychain_test.ttl; current project copies | Baseline data, identical uploaded test copy and a current test snapshot containing additional gloves. |
| Pasted text.txt | Original local run text: 136 asserted triples, Conforms True and whole-graph CSV. |
| supplychain_corrupted.ttl | Deliberate missing-code/wrong-class product, duplicate product code and early receipt. |

The eight current project sources were reviewed directly: tech_py.ipynb, University_Multihop.owl, SupplyChain.rdf, supplychain.sparql, supplychain_basic.shacl, supplychain_data.ttl, supplychain_pipeline.py and supplychain_test.ttl. Repeated copies are preserved in the inventory so a changed snapshot is not silently substituted for an older run.

### 18. Source inventory: packages, ideas and references

| Available material | What was reviewed |
| --- | --- |
| SupplyChain_OWL_Pipeline.zip | README, preserved core ontology/runner/shapes/data, enlarged supplychain.sparql, and queries 01_read_products, 02_valid_insert, 03_invalid_insert and 04_duplicate_code. |
| SupplyChain_OWL_SHACL_Integrated_Example.zip | Standalone README, build_ontology.py, SupplyChain.owl, pipeline.py, supplychain.shacl.ttl, data and five query exercises: read, inference, missing code, disjoint class and valid insert. |
| README(2).md | Standalone example documentation. It explicitly labels the described outcomes as expected and not verified. |
| AWS_Semantic_Web_Research_Access_Proposal.docx | November 12 proposal covering persistent graph infrastructure, validation/reasoning separation, evaluation and optional later extensions. |
| 60 screenshot files | Every recovered screenshot is reproduced in Appendix A with its original filename, observation, proof limit and comparison with nearby captures. |
| Previous December 10 progress PDF/DOCX | Used to understand what the earlier short report covered; not used as independent proof of the original experiments. |

#### Primary technical references

These references explain the technologies. They are not evidence that a particular experiment was run.

- [R1. W3C, Shapes Constraint Language (SHACL)](https://www.w3.org/TR/shacl/)
- [R2. Ontotext, GraphDB 11.5 SHACL validation](https://graphdb.ontotext.com/documentation/11.5/shacl-validation.html)
- [R3. W3C, SPARQL 1.1 Query Language](https://www.w3.org/TR/sparql11-query/)
- [R4. W3C, OWL 2 Document Overview](https://www.w3.org/TR/owl2-overview/)
- [R5. RDFLib documentation](https://rdflib.readthedocs.io/)
- [R6. AWS, What is Amazon Neptune?](https://docs.aws.amazon.com/neptune/latest/userguide/intro.html)
- [R7. RDFLib, pySHACL source and documentation](https://github.com/RDFLib/pySHACL)
The document captions refer to stable local evidence IDs S01–S60. File names and short code excerpts are retained to support review against the originals. Screenshots are evidence, including unsuccessful or repeated views; no replacement diagrams or simulated outputs are presented as original work.


## Supplementary debugging and replay guide

This section provides practical reproduction steps based on recovered errors and the actual code. The commands below are suggested fixes/replays; unless the historical evidence explicitly confirms one, they are not asserted as commands that were executed before December 14.

### Environment, file formats, and SPARQL debugging

| Symptom | Diagnosis | Suggested verification / remedy |
|---|---|---|
| PowerShell `ontology/Scripts/activate` → `CommandNotFoundException` | Wrong relative path or shell activation command; screenshots locate environment but do not show completed fix | `Get-Location`, `Get-ChildItem`, then `& .\ontology\Scripts\Activate.ps1` if that directory exists; alternatively use that venv's python directly |
| Direct Python 3.14 → `ModuleNotFoundError: No module named 'filelock'` | Missing dependency in the invoked interpreter, not an ontology error | `python -c "import sys; print(sys.executable)"`; `python -m pip show filelock`; `python -m pip install filelock`; rerun with same interpreter |
| SPARQL `Expected end of text, found PREFIX` (historical discussion; no original trace recovered) | Multiple active query/update blocks or a PREFIX inserted after a completed query can cause a parse error | Keep prefixes at top and one SELECT/ASK/CONSTRUCT/DESCRIBE or legal semicolon-separated update batch; comment out unused examples. Current duplicate `sc:` declaration is in the prologue and current RDFLib parsed it successfully. |
| OWL/XML saved as `.owx` but runner uses RDF/XML | Serialization format differs from filename; rename alone cannot convert syntax | Re-export RDF/XML in Protégé or explicitly convert; use `Graph().parse(..., format="xml")` only for RDF/XML |
| GraphDB `.shacl` import invalid file format | Turtle content with unrecognized extension; failure is not a validation report | Copy to `.ttl` or choose Turtle format; import into reserved SHACL shape graph; confirm import history and negative transaction |
| Inconsistent Protégé ontology | Domain/range and disjointness can imply contradictory classifications | Inspect property direction and inferred class membership, remove unintended assertions, rerun reasoner and save explanation; original repaired model missing |
| Filtered graph shows zero edges | Preferred predicates `productName` and `productCode` are literals, and selected settings hide relationships | Use object predicates `operatesLocation`, `stocksProduct`, `requiresComponent`, `manufacturedBy`, `batchProduct`; query stored triples directly before concluding data vanished |
| HTTP 500 on missing productCode | Server error alone is ambiguous; Python response specifically identifies SHACL MinCount violation | Inspect RDF report and ASK to confirm no persisted invalid subject; then supply a unique code and re-query |
| `cityBike` search versus `City Bicycle` label | An IRI is not the display name; typo `exaample.com` also seen | Use full demo IRI or exact prefix; query all stored properties, then rerun a valid insert if absent |
| Current container lacks pySHACL / OWL RL | Fresh dependency installation did not resolve pySHACL | Install in a supported network-enabled environment; no new SHACL conformance claims made here |

### Replaying a valid insert and invalid updates without modifying original data

Save the following as separate `.sparql` files; examples are based on retained blocks, not fresh execution results. Use a new state path `replay_state.ttl` so the default saved file remains intact. First perform the valid change using the saved file as seed; subsequent calls load the newly written state.

`valid_gloves.sparql`:
```sparql
PREFIX sc: <http://example.com/supplychain#>
PREFIX demo: <http://example.com/supplychain/demo/>
INSERT DATA { demo:gloves a sc:Product ; sc:productCode "GLOVE-001" ; sc:productName "Gloves" . }
```

```powershell
python supplychain_pipeline.py --data supplychain_data.ttl --state replay_state.ttl --sparql valid_gloves.sparql
python supplychain_pipeline.py --state replay_state.ttl
```

Expected: conforming candidate and persisted third product. Current `supplychain_test.ttl` contains this record, but its exact historical execution trace is unavailable. A repeat identical insert should produce `No changes to save.` when state conforms; verify hashes before/after to prove this. Use the same state for the following negative example.

`invalid_missing_code.sparql`:
```sparql
PREFIX sc: <http://example.com/supplychain#>
PREFIX demo: <http://example.com/supplychain/demo/>
INSERT DATA { demo:uncoded a sc:Product ; sc:productName "Uncoded Product" . }
```

```powershell
Get-FileHash replay_state.ttl
python supplychain_pipeline.py --state replay_state.ttl --sparql invalid_missing_code.sparql
$LASTEXITCODE
Get-FileHash replay_state.ttl
```

Expected: candidate fails SHACL, exit 1, file unchanged. Test analogous cases using commented variants (duplicate normalized code, incorrect manufacturer, receipt before production, delete and rename). Keep the stdout/stderr, exit status and file hashes. Separate tests are required to distinguish exact duplicate, case difference, whitespace difference, multiple codes, whitespace-only code, missing name, wrong class and missing receipt. They are not established by the one passing baseline.

### GraphDB replay notes

Use GraphDB Workbench (historically version 11.5.3 at `http://localhost:7200`). Set up a test repository with a suitable ruleset and SHACL enabled. The initial `supplychain` repository form did not have SHACL or consistency checks checked; `supplychain-validation` later demonstrably rejected missing productCode. Import the core RDF/XML ontology and saved Turtle instances separately. Upload a Turtle copy of the shapes into `http://rdf4j.org/schema/rdf4j#SHACLShapeGraph`. Confirm support for the specific SPARQL-based constraints in your GraphDB configuration rather than assuming every pySHACL feature works identically. The historical detailed result proves missing-code enforcement, not the entire imported rule set. Do not overwrite an existing research repository when replaying.

Execute the exact traceability query from section 11. Then replay the historical valid and invalid patterns, with test IRIs that do not collide with previous records:

```sparql
PREFIX sc: <http://example.com/supplychain#>
PREFIX demo: <http://example.com/supplychain/demo/>
INSERT DATA {
  demo:validBicycle a sc:Product ;
    sc:productCode "BIKE-VALID-001" ; sc:productName "Test Bicycle" .
}
```

```sparql
PREFIX sc: <http://example.com/supplychain#>
PREFIX demo: <http://example.com/supplychain/demo/>
INSERT DATA { demo:invalidBicycle a sc:Product . }
```

```sparql
PREFIX demo: <http://example.com/supplychain/demo/>
ASK { demo:invalidBicycle ?p ?o . }
```

```sparql
PREFIX demo: <http://example.com/supplychain/demo/>
SELECT ?property ?value WHERE { demo:cityBike ?property ?value . }
```

The original `graphdb_client.py` and `graphdb_update_test.py` are not currently available as source. The screenshot S43 proves the Python read client returned one row; S44 proves the valid and invalid update status and report. No source code has been fabricated for those files. A corrected City Bicycle insert, with a new unique code and valid manufacturer/component/stock backing as applicable, remains a proposed experiment rather than a completed result.

### Suggested future measurement plan (not historical results)

Record exact dataset sizes, asserted vs inferred triples, elapsed ingest time, SHACL validation time, OWL expansion time, query latency over repeated warm/cold runs, write and rollback results, peak memory, and dependency/GraphDB versions. Compare local file runner versus GraphDB with identical asserted data and equivalent query semantics. Build positive/negative fixtures per shape and record expected/actual outcomes. Do not report an accuracy percentage until a defined test suite and denominator exist. Keep raw output and versioned queries for failures as well as successes.

### Additional technical documentation

- RDF 1.1 Concepts: https://www.w3.org/TR/rdf11-concepts/
- Turtle: https://www.w3.org/TR/turtle/
- SPARQL Update: https://www.w3.org/TR/sparql11-update/
- Protégé: https://protege.stanford.edu/
- OWL 2 RL profile: https://www.w3.org/TR/owl2-profiles/#OWL_2_RL
- GraphDB documentation: https://graphdb.ontotext.com/documentation/11.5/
- Ontop VKG: https://ontop-vkg.org/
- AWS semantic knowledge layer (also referenced in the supplied shapes): https://docs.aws.amazon.com/prescriptive-guidance/latest/semantic-layer-agentic-ai-ontology-reasoning-virtual-knowledge-graph/knowledge-layer.html

## Exact retained code, data and notebook output

For convenience the query file, fixtures and complete retained notebook stdout are included below. The ZIP also preserves the full original Python runner, shapes and both ontology sources. The source files and hashes, not reformatted snippets, are authoritative.

### Active and commented SPARQL file (complete)

```sparql
# The runner rereads this file on every run. Keep one read query or one update
# request here. An update request can contain multiple operations separated by ;.
#
# To test an insert, replace the SELECT below with this request (keep PREFIX):
# INSERT DATA {
#     <http://example.com/supplychain/demo/helmet> a sc:Product ;
#         sc:productCode "HELMET-001" ;
#         sc:productName "Helmet" .
# }

#PREFIX sc: <http://example.com/supplychain#>
#
#SELECT ?product ?code ?name
#WHERE {
#    ?product a sc:Product ;
#             sc:productCode ?code .
#    OPTIONAL { ?product sc:productName ?name }
#}
#ORDER BY ?code

#SELECT ?subject ?predicate ?object
#WHERE {
#    ?subject ?predicate ?object .
#}
#ORDER BY ?subject ?predicate ?object
#
#PREFIX demo: <http://example.com/supplychain/demo/>
#PREFIX sc:   <http://example.com/supplychain#>
#PREFIX rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
#PREFIX owl:  <http://www.w3.org/2002/07/owl#>
#
#SELECT ?record ?property ?value
#WHERE {
#   ?record ?property ?value .
#    FILTER(isIRI(?record) && STRSTARTS(STR(?record), STR(demo:)))
#    FILTER(STRSTARTS(STR(?property), STR(sc:)) ||
#           (?property = rdf:type && ?value != owl:Thing))
#}
#ORDER BY ?record ?property ?value
#
#PREFIX sc:   <http://example.com/supplychain#>
#PREFIX demo: <http://example.com/supplychain/demo/>
#
#INSERT DATA {
#    demo:helmet a sc:Product ;
#        sc:productCode "HELMET-001" ;
#        sc:productName "Helmet" .
#}

PREFIX sc:   <http://example.com/supplychain#>
PREFIX demo: <http://example.com/supplychain/demo/>
PREFIX xsd:  <http://www.w3.org/2001/XMLSchema#>

#SELECT ?code ?name
#WHERE {
#    ?product a sc:Product ;
#        sc:productCode ?code ;
#        sc:productName ?name .
#}
#ORDER BY ?code

#ASK {
#    demo:warehouse a sc:Location .
#}

#CONSTRUCT {
#    ?receipt sc:receiptLocation ?location .
#    ?batch sc:batchProduct ?product .
#}
#WHERE {
#    ?receipt sc:receiptLocation ?location ;
#        sc:receiptBatch ?batch .
#    ?batch sc:batchProduct ?product .
#}

#DESCRIBE demo:helmet

#INSERT DATA {
#    demo:gloves a sc:Product ;
#        sc:productCode "GLOVE-001" ;
#        sc:productName "Gloves" .
#}

#DELETE { demo:gloves sc:productName ?oldName . }
#INSERT { demo:gloves sc:productName "Cycling Gloves" . }
#WHERE  { demo:gloves sc:productName ?oldName . }

#DELETE WHERE {
#    demo:gloves ?property ?value .
#}

#INSERT DATA {
#    demo:helmetCopy a sc:Product ;
#        sc:productCode " helmet-001 " .
#}

#INSERT DATA {
#    demo:uncoded a sc:Product ;
#        sc:productName "Uncoded Product" .
#}

#INSERT DATA {
#    demo:helmet sc:manufacturedBy demo:warehouse .
#}

#DELETE { demo:receipt sc:receivedAt ?oldTime . }
#INSERT { demo:receipt sc:receivedAt "2026-11-16T08:00:00Z"^^xsd:dateTime . }
#WHERE  { demo:receipt sc:receivedAt ?oldTime . }

#PREFIX sc: <http://example.com/supplychain#>
#PREFIX demo: <http://example.com/supplychain/demo/>

#INSERT DATA {
#    demo:gloves a sc:Product ;
#        sc:productCode "GLOVE-001" ;
#        sc:productName "Gloves" .
#}

PREFIX sc: <http://example.com/supplychain#>

SELECT ?code ?name
WHERE {
    ?product a sc:Product ;
        sc:productCode ?code .
    OPTIONAL { ?product sc:productName ?name . }
}
ORDER BY ?code
```

### Built-in DEMO_DATA (complete)

```turtle

@prefix sc: <http://example.com/supplychain#> .
@prefix demo: <http://example.com/supplychain/demo/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

demo:factory a sc:Manufacturer ;
    sc:companyName "Demo Factory" ;
    sc:organizationCode "ORG-001" ;
    sc:operatesLocation demo:warehouse ;
    sc:stocksAtLocation demo:bicycle .

demo:bicycle a sc:Product ;
    sc:productName "Bicycle" ;
    sc:productCode "BIKE-001" ;
    sc:manufacturedBy demo:factory ;
    sc:requiresComponent demo:frame .

demo:frame a sc:Component ;
    sc:componentName "Frame" .

demo:warehouse a sc:Warehouse ;
    sc:locationName "Demo Warehouse" ;
    sc:stocksProduct demo:bicycle .

demo:batch a sc:ProductBatch ;
    sc:batchProduct demo:bicycle ;
    sc:producedAt "2026-11-16T09:00:00Z"^^xsd:dateTime .

demo:receipt a sc:StockReceipt ;
    sc:receiptBatch demo:batch ;
    sc:receiptLocation demo:warehouse ;
    sc:receivedAt "2026-11-16T11:00:00Z"^^xsd:dateTime .
```

### supplychain_data.ttl (complete)

```turtle
@prefix demo: <http://example.com/supplychain/demo/> .
@prefix sc: <http://example.com/supplychain#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

demo:helmet a sc:Product ;
    sc:productCode "HELMET-001" ;
    sc:productName "Helmet" .

demo:receipt a sc:StockReceipt ;
    sc:receiptBatch demo:batch ;
    sc:receiptLocation demo:warehouse ;
    sc:receivedAt "2026-11-16T11:00:00+00:00"^^xsd:dateTime .

demo:batch a sc:ProductBatch ;
    sc:batchProduct demo:bicycle ;
    sc:producedAt "2026-11-16T09:00:00+00:00"^^xsd:dateTime .

demo:factory a sc:Manufacturer ;
    sc:companyName "Demo Factory" ;
    sc:operatesLocation demo:warehouse ;
    sc:organizationCode "ORG-001" ;
    sc:stocksAtLocation demo:bicycle .

demo:frame a sc:Component ;
    sc:componentName "Frame" .

demo:warehouse a sc:Warehouse ;
    sc:locationName "Demo Warehouse" ;
    sc:stocksProduct demo:bicycle .

demo:bicycle a sc:Product ;
    sc:manufacturedBy demo:factory ;
    sc:productCode "BIKE-001" ;
    sc:productName "Bicycle" ;
    sc:requiresComponent demo:frame .
```

### supplychain_test.ttl (complete)

```turtle
@prefix demo: <http://example.com/supplychain/demo/> .
@prefix sc: <http://example.com/supplychain#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

demo:gloves a sc:Product ;
    sc:productCode "GLOVE-001" ;
    sc:productName "Gloves" .

demo:helmet a sc:Product ;
    sc:productCode "HELMET-001" ;
    sc:productName "Helmet" .

demo:receipt a sc:StockReceipt ;
    sc:receiptBatch demo:batch ;
    sc:receiptLocation demo:warehouse ;
    sc:receivedAt "2026-11-16T11:00:00+00:00"^^xsd:dateTime .

demo:batch a sc:ProductBatch ;
    sc:batchProduct demo:bicycle ;
    sc:producedAt "2026-11-16T09:00:00+00:00"^^xsd:dateTime .

demo:factory a sc:Manufacturer ;
    sc:companyName "Demo Factory" ;
    sc:operatesLocation demo:warehouse ;
    sc:organizationCode "ORG-001" ;
    sc:stocksAtLocation demo:bicycle .

demo:frame a sc:Component ;
    sc:componentName "Frame" .

demo:warehouse a sc:Warehouse ;
    sc:locationName "Demo Warehouse" ;
    sc:stocksProduct demo:bicycle .

demo:bicycle a sc:Product ;
    sc:manufacturedBy demo:factory ;
    sc:productCode "BIKE-001" ;
    sc:productName "Bicycle" ;
    sc:requiresComponent demo:frame .
```

### Original employee notebook stdout (complete)

```text
--- BUILDING THE GRAPH ---
Graph built successfully!

--- RUNNING SHACL SECURITY AUDIT ---
Audit Passed? False

Validation Report
Conforms: False
Results (3):
Constraint Violation in DatatypeConstraintComponent (http://www.w3.org/ns/shacl#DatatypeConstraintComponent):
	Severity: sh:Violation
	Source Shape: [ sh:datatype xsd:integer ; sh:maxInclusive Literal("4", datatype=xsd:integer) ; sh:message Literal("SECURITY ALERT: Developer clearance must be a valid number and cannot exceed level 4!") ; sh:path ex:hasClearance ]
	Focus Node: <http://example.com/tech#Charlie>
	Value Node: Literal("Level 2", datatype=xsd:string)
	Result Path: ex:hasClearance
	Message: SECURITY ALERT: Developer clearance must be a valid number and cannot exceed level 4!
Constraint Violation in HasValueConstraintComponent (http://www.w3.org/ns/shacl#HasValueConstraintComponent):
	Severity: sh:Violation
	Source Shape: [ sh:hasValue Literal("5", datatype=xsd:integer) ; sh:message Literal("SECURITY ALERT: Managers must have exactly level 5 clearance!") ; sh:path ex:hasClearance ]
	Focus Node: <http://example.com/tech#Alice>
	Result Path: ex:hasClearance
	Message: SECURITY ALERT: Managers must have exactly level 5 clearance!
Constraint Violation in MaxInclusiveConstraintComponent (http://www.w3.org/ns/shacl#MaxInclusiveConstraintComponent):
	Severity: sh:Violation
	Source Shape: [ sh:datatype xsd:integer ; sh:maxInclusive Literal("4", datatype=xsd:integer) ; sh:message Literal("SECURITY ALERT: Developer clearance must be a valid number and cannot exceed level 4!") ; sh:path ex:hasClearance ]
	Focus Node: <http://example.com/tech#Charlie>
	Value Node: Literal("Level 2", datatype=xsd:string)
	Result Path: ex:hasClearance
	Message: SECURITY ALERT: Developer clearance must be a valid number and cannot exceed level 4!


--- EXTRACTING VALID ROSTER VIA SPARQL ---
Employee: Alice | Project: Project_Apollo | Clearance: 4
Employee: Bob | Project: Project_Apollo | Clearance: 3
Employee: Charlie | Project: Project_Zeus | Clearance: Level 2
```

### University sample assertions (freshly parsed, not a reasoner log)

**`http://example.com/university#hasProfessor`:** 0 asserted edge(s)

**`http://example.com/university#isEnrolledIn`:** 7 asserted edge(s)

| Subject | Object |
| --- | --- |
| http://example.com/university#Alice | http://example.com/university#CS_101 |
| http://example.com/university#Bob | http://example.com/university#AIT_626 |
| http://example.com/university#Bob | http://example.com/university#CS_400 |
| http://example.com/university#Charlie | http://example.com/university#CS_101 |
| http://example.com/university#Charlie | http://example.com/university#ECE_554 |
| http://example.com/university#Yashas | http://example.com/university#AIT_626 |
| http://example.com/university#Yashas | http://example.com/university#ECE_554 |

**`http://example.com/university#isTaughtBy`:** 4 asserted edge(s)

| Subject | Object |
| --- | --- |
| http://example.com/university#AIT_626 | http://example.com/university#Dr_Liao |
| http://example.com/university#CS_101 | http://example.com/university#Dr_Johnson |
| http://example.com/university#CS_400 | http://example.com/university#Dr_Liao |
| http://example.com/university#ECE_554 | http://example.com/university#Dr_Smith |

## Complete screenshot record

The images below are extracted from the recovered December 10 report, retaining its screenshot IDs, original filename references, observation, proof limit, and comparison. Every recovered record is included even where images repeat or experiments failed. Click any image link to inspect the embedded copy. These records are not newly generated screenshots. Review the screenshot contents before publishing the bundle publicly; they may contain local machine paths or account/project details.

<a id="s01"></a>

### S01. Database options, first capture

![S01: Database options, first capture](evidence/screenshots/S01.png)

image.png

Shows: AWS database menu includes Aurora/RDS, ElastiCache, Neptune, DocumentDB, Keyspaces, Timestream, DynamoDB, Aurora DSQL, MemoryDB and Oracle Database@AWS.

Proves / limit: A technology-selection reference was collected; it does not show provisioning or benchmarking.

Comparison: Starting reference for database choices.

<a id="s02"></a>

### S02. Database options, second capture

![S02: Database options, second capture](evidence/screenshots/S02.png)

image(1).png

Shows: The same menu is captured again with the same database choices.

Proves / limit: A second reference capture exists. No different service result is visible.

Comparison: Same subject as S01; distinct image bytes, not a demonstrated second experiment.

<a id="s03"></a>

### S03. Initial supply-chain class hierarchy

![S03: Initial supply-chain class hierarchy](evidence/screenshots/S03.png)

image(2).png

Shows: Wholesaler and Distributor are top-level classes. Order, OrderLine, ProductBatch and Carrier are also present.

Proves / limit: The initial design included order and batch concepts as well as organizations, products and locations.

Comparison: Early model snapshot, before the simpler hierarchy.

<a id="s04"></a>

### S04. Repeated initial hierarchy

![S04: Repeated initial hierarchy](evidence/screenshots/S04.png)

image(3).png

Shows: The earlier class structure is shown again, including top-level Wholesaler and Distributor.

Proves / limit: The same arrangement was inspected again; no hierarchy change is visible.

Comparison: Repeated view of S03, with different capture framing.

<a id="s05"></a>

### S05. Organizations regrouped

![S05: Organizations regrouped](evidence/screenshots/S05.png)

image(4).png

Shows: Wholesaler and Distributor now appear under Organization alongside Carrier, Manufacturer, Retailer and Supplier.

Proves / limit: The hierarchy was reorganized; Order, OrderLine and ProductBatch remain visible.

Comparison: A structural change from S03 and S04.

<a id="s06"></a>

### S06. Simplified hierarchy

![S06: Simplified hierarchy](evidence/screenshots/S06.png)

image(5).png

Shows: Component, Location, Organization and Product remain, with organization and location subclasses. Order, OrderLine, ProductBatch and Carrier are absent from this view.

Proves / limit: The displayed model is smaller. The capture alone does not establish the exact editing steps.

Comparison: Simpler than S05 and consistent with the supplied core ontology.

<a id="s07"></a>

### S07. Functional location code

![S07: Functional location code](evidence/screenshots/S07.png)

image(6).png

Shows: Protégé shows locationCode as functional, with Location domain and xsd:string range.

Proves / limit: The location identifier property was configured and inspected.

Comparison: Moves from the class tree to data-property definitions.

<a id="s08"></a>

### S08. Inferred hierarchy and disjointness

![S08: Inferred hierarchy and disjointness](evidence/screenshots/S08.png)

image(7).png

Shows: The inferred class view is selected. Location is shown disjoint with Component, Product and Organization; the reasoner is active.

Proves / limit: Reasoner-assisted hierarchy inspection occurred. No full consistency report is shown.

Comparison: Inspects inferred structure rather than just asserted hierarchy.

<a id="s09"></a>

### S09. Broader architecture reference

![S09: Broader architecture reference](evidence/screenshots/S09.png)

image(8).png

Shows: A layered diagram covers data, knowledge, intelligence and interfaces, with governance/security and orchestration alongside them.

Proves / limit: A broader design reference was considered; it does not prove these layers were implemented.

Comparison: Extends the discussion beyond the local ontology prototype.

<a id="s10"></a>

### S10. Python environment location

![S10: Python environment location](evidence/screenshots/S10.png)

image(9).png

Shows: File Explorer shows the ontology virtual environment with Include, Lib, Scripts and pyvenv.cfg.

Proves / limit: A virtual-environment directory exists. Package installation or successful activation is not shown.

Comparison: Environment setup reference, separate from query output.

<a id="s11"></a>

### S11. Filtered local graph output

![S11: Filtered local graph output](evidence/screenshots/S11.png)

image(10).png

Shows: VS Code shows a demo-namespace SELECT and terminal rows for frame, receipt and warehouse, including receipt times and stocksProduct.

Proves / limit: The local demo command produced RDF rows. The visible tail does not show a graph-size or validation summary.

Comparison: Narrows the earlier whole-graph inspection toward application records.

<a id="s12"></a>

### S12. OWL save-format selection

![S12: OWL save-format selection](evidence/screenshots/S12.png)

image(20261124-035308).png

Shows: Protégé save-format dialog has OWL/XML Syntax selected; RDF/XML and other formats are listed.

Proves / limit: An alternative serialization was selected in the save workflow, not yet a completed save.

Comparison: Introduces a serialization choice distinct from the original RDF/XML file.

<a id="s13"></a>

### S13. OWL save location

![S13: OWL save location](evidence/screenshots/S13.png)

image(20261124-035327).png

Shows: The save dialog points to the SupplyChain folder and displays a SupplyChain.owx filename.

Proves / limit: A .owx destination was being chosen. This capture alone is not a successful-save receipt.

Comparison: Next step in the save workflow shown in S12.

<a id="s14"></a>

### S14. Saved-file directory

![S14: Saved-file directory](evidence/screenshots/S14.png)

image(20261124-035350).png

Shows: File Explorer lists supplychain.owx beside SupplyChain.rdf, SPARQL, SHACL, data, test and Python files.

Proves / limit: Both ontology file variants existed in the directory. The .owx contents are not among the recovered files.

Comparison: Shows a saved variant after the two dialogs, without proving its exact contents.

<a id="s15"></a>

### S15. Activation command failed

![S15: Activation command failed](evidence/screenshots/S15.png)

image(20261124-142844).png

Shows: PowerShell rejects ontology/Scripts/activate as an unrecognized command from inside the nested pipeline folder.

Proves / limit: This activation attempt failed with CommandNotFoundException.

Comparison: An environment/path failure, before the pipeline could be tested in that shell.

<a id="s16"></a>

### S16. Same activation error captured again

![S16: Same activation error captured again](evidence/screenshots/S16.png)

image(20261124-142920).png

Shows: The same activation command and error are visible.

Proves / limit: This is byte-for-byte identical to S15. It does not prove the command was rerun.

Comparison: Exact duplicate evidence retained as requested.

<a id="s17"></a>

### S17. Environment directory checked again

![S17: Environment directory checked again](evidence/screenshots/S17.png)

image(20261124-142953).png

Shows: File Explorer again shows Documents/ontology/ontology with Include, Lib, Scripts and pyvenv.cfg.

Proves / limit: The environment location was inspected after the activation error; a corrected command is not captured.

Comparison: A troubleshooting view following S15/S16, repeating the directory subject in S10.

<a id="s18"></a>

### S18. Product expression dialog

![S18: Product expression dialog](evidence/screenshots/S18.png)

image(20261124-153156).png

Shows: A Product class-expression dialog is open on its asserted class-hierarchy tab, with owl:Thing collapsed and OK disabled.

Proves / limit: An expression-editing attempt was in progress. No completed restriction or error result is visible.

Comparison: Records an unfinished modeling step rather than a completed axiom.

<a id="s19"></a>

### S19. FactoryA identity assertions

![S19: FactoryA identity assertions](evidence/screenshots/S19.png)

image(20261124-153752).png

Shows: FactoryA is a Manufacturer and is explicitly different from FactoryB and FactoryC.

Proves / limit: Distinct factory identities were asserted and inspected.

Comparison: Prepares the factory identity/reasoning experiment.

<a id="s20"></a>

### S20. FactoryB identity assertions

![S20: FactoryB identity assertions](evidence/screenshots/S20.png)

image(20261124-153834).png

Shows: FactoryB is a Manufacturer and is explicitly different from FactoryA and FactoryC.

Proves / limit: A second factory was checked with the same identity pattern.

Comparison: Repeats the identity check for a different subject, not a different result.

<a id="s21"></a>

### S21. TestBicycle created

![S21: TestBicycle created](evidence/screenshots/S21.png)

image(20261124-153910).png

Shows: TestBicycle appears as a Product, with no object or data properties shown in its property panel.

Proves / limit: A test product individual was created. Manufacturer links or a completed identity inference are not shown.

Comparison: Adds a product to the factory experiment.

<a id="s22"></a>

### S22. Protégé inconsistency warning

![S22: Protégé inconsistency warning](evidence/screenshots/S22.png)

image(20261124-154101).png

Shows: Protégé reports an inconsistent ontology while FactoryA, typed Manufacturer, has manufacturedBy FactoryC.

Proves / limit: A reasoning failure was observed. The complete explanation and repair are not captured.

Comparison: Unlike S19/S20, a contradictory modeling state is now visibly reported.

<a id="s23"></a>

### S23. Missing filelock dependency

![S23: Missing filelock dependency](evidence/screenshots/S23.png)

image(20261201-033906).png

Shows: A direct Python 3.14 invocation stops at from filelock import FileLock, Timeout with ModuleNotFoundError. A corrupted-state command is typed below.

Proves / limit: That interpreter lacked filelock. The typed corruption command has no visible result.

Comparison: A different environment failure from the earlier activation-path error.

<a id="s24"></a>

### S24. GraphDB welcome screen blocked

![S24: GraphDB welcome screen blocked](evidence/screenshots/S24.png)

image(20261201-053715).png

Shows: Workbench at localhost:7200 shows No valid license and No accessible repositories.

Proves / limit: GraphDB Workbench was reached, but this capture shows no usable repository.

Comparison: Database setup stage before the later successful imports.

<a id="s25"></a>

### S25. GraphDB license log

![S25: GraphDB license log](evidence/screenshots/S25.png)

image(20261201-053721).png

Shows: GraphDB Desktop logs repeatedly state that no license was set.

Proves / limit: The license warning was also recorded in the desktop log. The exact resolution is absent.

Comparison: Another view of the setup obstacle in S24.

<a id="s26"></a>

### S26. Repository configuration, upper form

![S26: Repository configuration, upper form](evidence/screenshots/S26.png)

image(20261201-054544).png

Shows: Repository ID supplychain and OWL2-RL Optimized ruleset are selected. SHACL validation and consistency-check boxes are unchecked.

Proves / limit: The initial repository settings were prepared; this form is not proof of validation being enabled.

Comparison: Moves past the welcome screen toward repository creation.

<a id="s27"></a>

### S27. Repository configuration, lower form

![S27: Repository configuration, lower form](evidence/screenshots/S27.png)

image(20261201-054547).png

Shows: The lower repository form shows index settings, query timeout 0, result limit 0 and the Create button.

Proves / limit: The remaining setup options were reviewed. It is the same creation workflow as S26.

Comparison: Continuation of the configuration form, not another repository result.

<a id="s28"></a>

### S28. Ontology import settings

![S28: Ontology import settings](evidence/screenshots/S28.png)

image(20261201-054739).png

Shows: Workbench import settings select the context from the data; replacement is unchecked.

Proves / limit: A file import was configured using the file context. Completion is shown next.

Comparison: First recorded import-settings step.

<a id="s29"></a>

### S29. Ontology import succeeded

![S29: Ontology import succeeded](evidence/screenshots/S29.png)

image(20261201-054946).png

Shows: Import history for supplychain reports SupplyChain.owl imported successfully and 114 statements added.

Proves / limit: The ontology upload completed in this repository.

Comparison: A successful result after the import form in S28.

<a id="s30"></a>

### S30. Three-link traceability query

![S30: Three-link traceability query](evidence/screenshots/S30.png)

image(20261201-055139).png

Shows: A SELECT follows operatesLocation, stocksProduct and requiresComponent and returns one factory/warehouse/bicycle/frame row.

Proves / limit: The demo traceability path was queried successfully in GraphDB.

Comparison: Moves from upload confirmation to a concrete data relationship check.

<a id="s31"></a>

### S31. Initial bicycle graph

![S31: Initial bicycle graph](evidence/screenshots/S31.png)

image(20261201-055255).png

Shows: A bicycle-centered visual graph shows the related warehouse, frame, factory and batch neighborhood.

Proves / limit: Connected demo records were inspected visually after querying.

Comparison: Visual confirmation of relationships rather than another tabular result.

<a id="s32"></a>

### S32. Bicycle type query

![S32: Bicycle type query](evidence/screenshots/S32.png)

image(20261201-060257).png

Shows: The rdf:type query for demo:bicycle returns owl:Thing and sc:Product, two displayed rows.

Proves / limit: The repository returns both the broad and product types for this individual.

Comparison: A focused type inspection, distinct from the traceability query.

<a id="s33"></a>

### S33. Validation repository imports

![S33: Validation repository imports](evidence/screenshots/S33.png)

image(20261201-061115).png

Shows: An upload file picker is open. Behind it, supplychain-validation lists successful ontology and instance-data imports, with 114 and 25 added statements.

Proves / limit: The validation repository has separately imported schema and data; the selected next file has not yet completed.

Comparison: A second repository context, not an additional current-total count.

<a id="s34"></a>

### S34. Shapes context being selected

![S34: Shapes context being selected](evidence/screenshots/S34.png)

image(20261201-061329).png

Shows: The import-settings form has Named graph selected, but its context input is empty.

Proves / limit: A named-graph import was being configured. The correct context is not established by this form alone.

Comparison: Setup step before the failed SHACL import.

<a id="s35"></a>

### S35. SHACL extension rejected

![S35: SHACL extension rejected](evidence/screenshots/S35.png)

image(20261201-061426).png

Shows: supplychain_basic.shacl shows RDF Parse Error: Invalid file format; ontology and data imports remain successful.

Proves / limit: This shapes import failed. It is a parser/import failure, not a data-validation failure.

Comparison: First recorded shapes-upload outcome.

<a id="s36"></a>

### S36. Turtle shapes import succeeded

![S36: Turtle shapes import succeeded](evidence/screenshots/S36.png)

image(20261201-061758).png

Shows: supplychain_basic.ttl imports successfully into http://rdf4j.org/schema/rdf4j#SHACLShapeGraph. The earlier .shacl error remains listed.

Proves / limit: The later shapes upload succeeded in the reserved context; the ontology/data counts remain 114/25.

Comparison: A successful Turtle upload after the extension-related failure in S35.

<a id="s37"></a>

### S37. Missing-code insert, first capture

![S37: Missing-code insert, first capture](evidence/screenshots/S37.png)

image(20261201-062036).png

Shows: INSERT DATA for demo:invalidBicycle as Product, without a code, returns HTTP 500.

Proves / limit: This request failed. Its detailed validation body is not visible in this screenshot.

Comparison: First recorded negative update in Workbench.

<a id="s38"></a>

### S38. Absence check after first rejection

![S38: Absence check after first rejection](evidence/screenshots/S38.png)

image(20261201-062139).png

Shows: ASK for any triples with subject demo:invalidBicycle returns NO.

Proves / limit: No triples for that subject were returned after the failed update.

Comparison: Checks persistence after S37 rather than repeating the insertion.

<a id="s39"></a>

### S39. Valid product insert

![S39: Valid product insert](evidence/screenshots/S39.png)

image(20261201-062305).png

Shows: validBicycle has Product type, code BIKE-VALID-001 and name Test Bicycle; Workbench reports 3 statements added.

Proves / limit: A product containing the required code was accepted.

Comparison: Successful counterpart to the missing-code request.

<a id="s40"></a>

### S40. Accepted product inspected

![S40: Accepted product inspected](evidence/screenshots/S40.png)

image(20261201-062322).png

Shows: The property query returns five rows: Product and Thing types, self sameAs, productCode and productName.

Proves / limit: The accepted individual can be read back, including inferred/self statements.

Comparison: Five displayed rows are not five newly inserted statements; S39 inserted three.

<a id="s41"></a>

### S41. Missing-code insert, repeated capture

![S41: Missing-code insert, repeated capture](evidence/screenshots/S41.png)

image(20261201-062341).png

Shows: The invalidBicycle no-code INSERT again returns HTTP 500.

Proves / limit: A later capture records the same failed request outcome; it is retained separately.

Comparison: No changed result from S37; intervening valid insertion did not make this request succeed.

<a id="s42"></a>

### S42. Repeated absence check

![S42: Repeated absence check](evidence/screenshots/S42.png)

image(20261201-062354).png

Shows: ASK for any invalidBicycle triples again returns NO.

Proves / limit: The later read-back again finds no triples for that subject.

Comparison: Same result as S38, after the repeated error capture.

<a id="s43"></a>

### S43. Python GraphDB read

![S43: Python GraphDB read](evidence/screenshots/S43.png)

image(20261201-063331).png

Shows: python graphdb_client.py connects to supplychain-validation and prints Results found: 1 with factory, warehouse, bicycle and frame.

Proves / limit: The Python client reached GraphDB and reproduced the traceability row.

Comparison: Same data result as S30 through a different access method.

<a id="s44"></a>

### S44. Python accepted/rejected updates

![S44: Python accepted/rejected updates](evidence/screenshots/S44.png)

image(20261201-063446).png

Shows: graphdb_update_test.py reports SUCCESS: 204 for a valid product and HTTP 500 for pythonInvalidBike; the RDF report shows conforms false and productCode MinCountConstraintComponent.

Proves / limit: This is the strongest direct evidence that the missing-code request was rejected by SHACL.

Comparison: Adds the detailed reason that the Workbench error captures lacked.

<a id="s45"></a>

### S45. Mixed schema and instance graph

![S45: Mixed schema and instance graph](evidence/screenshots/S45.png)

image(20261201-134346).png

Shows: The visual graph includes Product, type/domain/range relationships and instance nodes.

Proves / limit: A broad graph view was inspected; the screen mixes model vocabulary and data.

Comparison: Exploration resumes with a less focused display than the bicycle-only view.

<a id="s46"></a>

### S46. Preferred-predicate attempt one

![S46: Preferred-predicate attempt one](evidence/screenshots/S46.png)

image(20261201-134632).png

Shows: The preferred-predicate setting contains a combined productName/productCode entry, with Show preferred predicates only unchecked.

Proves / limit: A display-filter configuration was attempted. It does not establish a valid list of separate predicate IRIs.

Comparison: First recorded attempt to simplify the graph through predicate settings.

<a id="s47"></a>

### S47. Mixed graph still displayed

![S47: Mixed graph still displayed](evidence/screenshots/S47.png)

image(20261201-134646).png

Shows: The broad Product/class and instance graph remains visible.

Proves / limit: The desired focused display is not established in this capture.

Comparison: The mixed schema view remains after the first settings attempt.

<a id="s48"></a>

### S48. Mixed graph duplicate capture

![S48: Mixed graph duplicate capture](evidence/screenshots/S48.png)

image(20261201-134801).png

Shows: The same Product/class and instance graph is visible.

Proves / limit: This image is byte-for-byte identical to S47. It is another saved capture, not proof of another run.

Comparison: Exact duplicate retained without inventing a new result.

<a id="s49"></a>

### S49. Preferred-predicate attempt two

![S49: Preferred-predicate attempt two](evidence/screenshots/S49.png)

image(20261201-134812).png

Shows: The preferred-predicate settings are open again with an incomplete/combined productName entry.

Proves / limit: Another edit attempt is visible; no corrected result is proved by the form.

Comparison: A settings variation after the repeated broad graph views.

<a id="s50"></a>

### S50. Name/code-only view isolates bicycle

![S50: Name/code-only view isolates bicycle](evidence/screenshots/S50.png)

image(20261201-135104).png

Shows: productName and productCode are separate preferred predicates, Show preferred predicates only is checked, and bicycle appears isolated.

Proves / limit: The resulting display has no relationship edges shown. It does not show that stored links were removed.

Comparison: A changed display after selecting literal-valued name/code properties.

<a id="s51"></a>

### S51. Connected bicycle view recovered

![S51: Connected bicycle view recovered](evidence/screenshots/S51.png)

image(20261201-135414).png

Shows: The bicycle is connected to warehouse, frame, factory and batch; factory details include Manufacturer and ORG-001.

Proves / limit: A useful relationship view is visible again.

Comparison: Different display result from the isolated node in S50.

<a id="s52"></a>

### S52. productName schema view

![S52: productName schema view](evidence/screenshots/S52.png)

image(20261201-135920).png

Shows: The graph centers on the productName property, with Include schema statements and Include inferred enabled.

Proves / limit: A property/schema node was explored, producing a mixed vocabulary view.

Comparison: Focus moved from a bicycle individual to its naming predicate.

<a id="s53"></a>

### S53. productName isolated view

![S53: productName isolated view](evidence/screenshots/S53.png)

image(20261201-140038).png

Shows: productName is displayed as a lone node with 0 connections shown.

Proves / limit: The selected property node has no connections in this display; product data completeness is not established.

Comparison: A narrower display than S52.

<a id="s54"></a>

### S54. productName isolated again

![S54: productName isolated again](evidence/screenshots/S54.png)

image(20261201-140154).png

Shows: The productName node remains isolated, with 0 connections shown, in a later capture.

Proves / limit: The displayed outcome is unchanged. The image is distinct from S53.

Comparison: Repeated inspection without a new data result.

<a id="s55"></a>

### S55. IRI search typo

![S55: IRI search typo](evidence/screenshots/S55.png)

image(20261201-151641).png

Shows: Easy graph contains the incomplete input http://exaample.com/supply... .

Proves / limit: A mistyped namespace was entered. The capture does not prove the search was submitted.

Comparison: Another lookup attempt, using an incorrect IRI spelling.

<a id="s56"></a>

### S56. Ontology IRI opened

![S56: Ontology IRI opened](evidence/screenshots/S56.png)

image(20261201-152024).png

Shows: The supplychain ontology node is shown with owl:Ontology/owl:Thing types and No properties found.

Proves / limit: The ontology resource was opened, rather than the bicycle individual.

Comparison: A different kind of node from the earlier product and property views.

<a id="s57"></a>

### S57. City Bicycle insertion rejected

![S57: City Bicycle insertion rejected](evidence/screenshots/S57.png)

image(20261201-152421).png

Shows: The cityBike INSERT gives Product type and name City Bicycle but no productCode; Workbench returns HTTP 500.

Proves / limit: The cityBike request failed. Its detailed validation body is absent.

Comparison: New subject, same missing-code pattern as earlier negative inserts.

<a id="s58"></a>

### S58. City Bicycle lookup changed

![S58: City Bicycle lookup changed](evidence/screenshots/S58.png)

image(20261201-152700).png

Shows: The lookup contains City Bicycle in a candidate IRI while autocomplete suggests the actual demo/cityBike resource.

Proves / limit: An IRI-versus-label lookup was being corrected. No full stored-property result is visible.

Comparison: Moves from the failed insertion to finding the intended resource.

<a id="s59"></a>

### S59. City Bicycle isolated

![S59: City Bicycle isolated](evidence/screenshots/S59.png)

image(20261201-152756).png

Shows: cityBike is displayed alone, with 0 connections shown.

Proves / limit: Only the displayed graph state is established. Successful corrected insertion and complete stored properties are unverified.

Comparison: A later view after S57/S58, without a captured accepted insert.

<a id="s60"></a>

### S60. Schema results inspected

![S60: Schema results inspected](evidence/screenshots/S60.png)

image(20261201-154828).png

Shows: Visible rows 43–63 include Location, Manufacturer and Organization class, subclass, disjointness and identity statements.

Proves / limit: Schema results were inspected. The full query and overall result count are outside the capture.

Comparison: Final recovered graph-inspection output; no complete reasoning test follows.

---

**End of archive.** Historical claims are limited to retained evidence. No GitHub project remote, raw history for every attempted run, original cycle-specific validation report, or independently verified complete GraphDB final dataset was recovered. No unmeasured performance or success percentage is claimed. The current December 14 replay covers parsing and asserted SPARQL only; full validation and OWL RL are blocked by missing packages in this environment. The eight input files are unchanged.
