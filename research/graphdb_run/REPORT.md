# GraphDB run report: SupplyChain KG (2026-12-14)

**Result: working end to end.** The new repo `supplychain-kg` reasons with OWL 2 RL, validates every write with SHACL, and rejects bad data. That includes the SPARQL-based uniqueness rule and the cycle rule.

## Environment
- GraphDB **11.5.3 Free** (Workbench 3.5.3, RDF4J 5.3.1), at http://localhost:7200.
- At first, Smart App Control blocked the Desktop app when I launched it. It ran fine once the user started it from the Start Menu.
- Existing repos `supplychain` (INACTIVE) and `supplychain-validation` were not touched. I only downloaded the validation repo's config.

## Repo config: `repo-config.ttl`
- An `rdf4j:ShaclSail` wraps the `graphdb:Sail` as its delegate (`sail:delegate`).
- Ruleset `owl2-rl-optimized`, consistency checks on, sameAs off, context index on.
- SHACL: validation on, `eclipseRdf4jShaclExtensions` true (enables sh:sparql constraints), DASH on, shapes graph `rdf4j:SHACLShapeGraph`.

**Pitfall I hit and fixed:** my first config used a flat `graphdb:Sail` with `shacl:*` / `graphdb:isShacl` properties. GraphDB accepted it (HTTP 201) but silently created a repo with **no SHACL**: `isShacl=false`, the shapes were stored as ordinary triples, and every bad insert was accepted. Logs of those runs: `run1_no_shacl.*`, `run2_no_shacl.*`. That config is kept as `repo-config.v1-flat-NOSHACL.ttl`. The fix was the ShaclSail wrapper, the structure in GraphDB's own SHACL template (`/rest/repositories/<id>/download-ttl`). I deleted and recreated only the `supplychain-kg` repo, which I had made a few minutes earlier.

## Imports (sizes are explicit statements; shapes don't count)
| Step | HTTP | Size |
|---|---|---|
| a. SupplyChain.owl (rdf+xml) | 204 | 114 |
| b. supplychain_basic.shacl into the SHACL shape graph (loaded before the data) | 204 | 114 |
| c. supplychain_data.ttl (validated against the shapes) | 204 | 139 |

The sample data conforms to all 12 shape groups. Load order shapes → data works.

## Read queries (infer=true)
| Query | Rows | Result |
|---|---|---|
| 01_read_products | 2 | bicycle BIKE-001 "Bicycle", helmet HELMET-001 "Helmet" |
| 05_multihop | 1 | factory → warehouse → bicycle → frame |
| 06_property_path | 1 | factory → frame |
| 07_variable_multihop (`requiresComponent+`) | 1 | frame |

## Inference checks
| Pattern | Explicit | With inference | Verdict |
|---|---|---|---|
| `manufacturesProduct` | 0 | 1 (factory → bicycle) | inverse of `manufacturedBy` **fires** |
| `stocksAtLocation` | 1 | 1 | Chain `operatesLocation/stocksProduct` would give factory → bicycle, but the data already states that triple. The chain is untested. |
| `dependsOnSupplier` | 0 | 0 | Chain `requiresComponent/componentSuppliedBy`. No supplier data exists, so it is untested. |
| types of demo:factory | | Manufacturer, Organization, owl:Thing | subclass reasoning works |

## Update tests (POST /statements)
| Test | HTTP | Subject exists after | Validation message |
|---|---|---|---|
| 03_invalid_insert (no code) | **500 rejected** | no | MinCount: "Each product needs exactly one non-blank productCode." |
| 04_duplicate_code (" helmet-001 ") | **500 rejected** | no | SPARQLConstraint: "Two different product resources cannot share the same productCode." GraphDB **does enforce** the sh:sparql uniqueness rule (case- and whitespace-insensitive). |
| 02_valid_insert (gloves) | **204 accepted** | yes | none |
| 08_insert_cycle (frame ↔ metalTube) | **500 rejected** | no | Base shapes only: ProductShape's MinCount productCode fires on frame and metalTube. |
| + supplychain_cycle_only.shacl, retry 08 | **500 rejected** | no | Now also SPARQLConstraint "Circular component dependency detected." ×2. Full report: `full_08_report.nt` |
| wheel ↔ spoke cycle (extra) | 500 rejected | no | same pattern |

## Python scripts (copies with REPOSITORY = supplychain-kg)
- `graphdb_client_kg.py`: connected, 1 row (factory/warehouse/bicycle/frame).
- `graphdb_update_test_kg.py`: valid product accepted (204). Invalid product rejected (500, productCode message).

Final repo size: 145 explicit statements, which includes the accepted test products gloves and pythonValidBike.

## Issues and suggested fixes
1. **Repo config:** always create SHACL repos with the `rdf4j:ShaclSail` wrapper (use `repo-config.ttl` here). Check `isShacl=true` on `GET /rest/repositories/<id>` after creating one.
2. **Components are treated as products.** `ProductShape` targets the subjects of `sc:requiresComponent`, so any component with a sub-component must have a productCode. That is why 08 failed for the "wrong" reason before the cycle shape was added. Fix: remove `sc:requiresComponent` from the ProductShape targets, or add a separate `ComponentShape`/`sc:hasSubComponent` property. This is the "component dependency" design question in your README.
3. **Add the cycle shape to the main shapes file.** `supplychain_cycle_only.shacl` works in GraphDB, but `supplychain_cycle_test.shacl` doesn't contain it.
4. **Inference coverage:** add a supplier (`componentSuppliedBy`) to the sample data to exercise `dependsOnSupplier`. Drop the explicit `demo:factory sc:stocksAtLocation demo:bicycle` so the chain is actually tested.
5. **Error handling:** GraphDB returns SHACL rejections as **HTTP 500** with the validation report in N-Triples. Clients should parse `sh:resultMessage` / `sh:focusNode` rather than treat every 500 as a server crash.
6. ProductBatch and StockReceipt are still not defined in the OWL. GraphDB loads them anyway, but there is no reasoning over them.

## Files in this folder
`repo-config.ttl`, `run_all.py` (full driver; rerun with the venv python), `run_all.log`, `results.json`, `full_08_report.nt`, `graphdb_client_kg.py`, `graphdb_update_test_kg.py`, their `*_kg.log` files, and the no-SHACL logs from the earlier runs.

---

# v1.3: fixes applied (2026-12-14)

Everything is in `graphdb_run\v1.3\`. The original v1.2 files in `SupplyChain_OWL_Pipeline` are unchanged. To rerun everything (it rebuilds only `supplychain-kg`):
`ontology\Scripts\python.exe graphdb_run\v1.3\run_all_v13.py` (log: `run_all_v13.log`, data: `results_v13.json`).

## What changed
| File | Change |
|---|---|
| `SupplyChain_v1.3.owl` | New `sc:hasSubComponent` (Component→Component). `requiresComponent` stays Product→Component. **Product disjointWith Component**. Declared the previously missing `ProductBatch` and `StockReceipt` (disjoint with Product and with each other), plus `batchProduct`, `receiptBatch`, `receiptLocation` (object, functional) and `producedAt`, `receivedAt` (xsd:dateTime, functional). 114 → 144 triples. |
| `supplychain_basic_v1.3.shacl` | Version 1.3. ComponentShape now also targets subjects of `hasSubComponent` and checks that the value is a Component. New `NoComponentCycleShape` (sh:sparql `$this hasSubComponent ?value . ?value hasSubComponent* $this` → "Circular component dependency detected."). Also catches self-loops. |
| `supplychain_data_v1.3.ttl` | Added supplier `demo:steelCo` (ORG-002), `frame componentSuppliedBy steelCo`, `demo:metalTube` and `frame hasSubComponent metalTube`. **Removed** the stated `factory stocksAtLocation bicycle`, so it now has to be inferred. |
| `queries/09–12` | 09 cycle via hasSubComponent, 10 dependsOnSupplier, 11 stocksAtLocation, 12 bicycle → all nested components. 01–08 copied unchanged. |
| `graphdb_v13_common.py`, `graphdb_client_v13.py`, `graphdb_update_test_v13.py` | Stdlib clients that parse GraphDB's error body. They separate **SHACL rejection** (each focus node, path, value, message and constraint type) from **OWL consistency failure** and from real server errors. The update test checks expected vs actual outcome and prints PASS/FAIL. |

## Before / after
| Check | v1.2 | v1.3 |
|---|---|---|
| Load ontology → shapes → data | 204 / 204 / 204 (size 139) | 204 / 204 / 204 (size 175) |
| 01 / 05 / 06 / 07 | 2 / 1 / 1 / 1 rows | same: 2 / 1 / 1 / 1 |
| `dependsOnSupplier` (chain) | 0 rows, no data, untested | **1 row**: bicycle → steelCo (0 stated, inferred) ✅ |
| `stocksAtLocation` (chain) | 1 row, but stated, so untested | **1 row**: factory → bicycle (0 stated, inferred) ✅ |
| 12 sub-components | n/a | **2 rows**: frame, metalTube ✅ |
| 03 missing code | rejected | rejected, MinCount productCode ✅ |
| 04 duplicate " helmet-001 " | rejected | rejected, SPARQL uniqueness (both helmet and helmetCopy flagged) ✅ |
| 02 gloves | accepted | accepted ✅ |
| 08 requiresComponent between components | rejected for the wrong reason (productCode) | still rejected. That is now the *correct* reason: `requiresComponent` means "this is a product", and components aren't products ✅ |
| Cycle | needed the separate cycle_only shape | **09 rejected only by the cycle rule**: frame and metalTube each get "Circular component dependency detected." ✅ |
| OWL disjointness (extra: `frame a sc:Product`) | n/a | **rejected by GraphDB consistency check** `cax_dw_1` (Product disjointWith Component) ✅ (`check_disjoint.log`) |

All 5 update tests PASS. The final repo size is 178 (gloves added).

## Remaining issues and notes
1. **SHACL runs before OWL consistency.** For 08, SHACL rejects first, so the disjointness error only appears when the SHACL rules pass (as in the extra test). Both layers work. Clients should handle both; the v13 clients do.
2. **Supplier dependencies through sub-components aren't inferred.** `dependsOnSupplier` = `requiresComponent ∘ componentSuppliedBy` only. If metalTube had its own supplier, bicycle would not depend on it. Option: add a second chain `requiresComponent ∘ hasSubComponent ∘ componentSuppliedBy`, or make a transitive super-property of `hasSubComponent` and use it in the chain. Note that OWL 2 RL / GraphDB supports chains but not `*` paths.
3. GraphDB still reports rule violations as **HTTP 500**. That is expected GraphDB behaviour; use the v13 helper `classify_error()` to handle them.
4. Repeated results in reports (for example "2 result(s)" for 03) come from several constraints on the same property (minCount and pattern) reporting the same message. The v13 client removes the duplicates.
5. I haven't touched the older `supplychain_cycle_test.shacl` / `supplychain_cycle_only.shacl`; v1.3 makes them redundant.
