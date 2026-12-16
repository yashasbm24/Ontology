from graphdb_v13_common import update, describe, select
q = """PREFIX sc: <http://example.com/supplychain#>
PREFIX demo: <http://example.com/supplychain/demo/>
INSERT DATA { demo:frame a sc:Product ; sc:productCode "FRAME-001" . }"""
ok, st, kind, det = update(q)
print("disjointness test: accepted" if ok else f"disjointness test: HTTP {st}")
if not ok: describe(kind, det)
print("frame typed Product after:", select("ASK { <http://example.com/supplychain/demo/frame> a <http://example.com/supplychain#Product> }", infer=False))
for p in ["stocksAtLocation", "dependsOnSupplier"]:
    a = select(f"SELECT * WHERE {{ ?a <http://example.com/supplychain#{p}> ?b }}", infer=False)
    b = select(f"SELECT * WHERE {{ ?a <http://example.com/supplychain#{p}> ?b }}", infer=True)
    print(p, "explicit", len(a), "with inference", len(b))
