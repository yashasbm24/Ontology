"""Drive the SupplyChain KG end to end against a NEW GraphDB repo. Stdlib only.
Writes a JSON log of every step to results.json next to this script."""
import json, os, sys, uuid
from urllib.parse import urlencode, quote
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

BASE = "http://localhost:7200"
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = r"C:\Users\yasha\Documents\ontology\SupplyChain_OWL_Pipeline\SupplyChain_OWL_Pipeline"
SHAPES_CTX = "<http://rdf4j.org/schema/rdf4j#SHACLShapeGraph>"
log = []


def http(method, url, data=None, headers=None):
    req = Request(url, data=data, headers=headers or {}, method=method)
    try:
        with urlopen(req, timeout=120) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")
    except URLError as e:
        return -1, str(e.reason)


def rec(step, status, body="", **extra):
    entry = {"step": step, "status": status, "body": body[:4000], **extra}
    log.append(entry)
    print(f"\n### {step} -> HTTP {status}")
    if body:
        print(body[:1500])
    for k, v in extra.items():
        print(f"{k}: {v}")


def size(repo):
    return http("GET", f"{BASE}/repositories/{repo}/size")[1]


def select(repo, q):
    s, b = http("GET", f"{BASE}/repositories/{repo}?" + urlencode({"query": q, "infer": "true"}),
                headers={"Accept": "application/sparql-results+json"})
    if s != 200:
        return s, b, None
    res = json.loads(b)
    if "boolean" in res:
        return s, b, res["boolean"]
    rows = [{k: v["value"] for k, v in row.items()} for row in res["results"]["bindings"]]
    return s, b, rows


def update(repo, q):
    return http("POST", f"{BASE}/repositories/{repo}/statements",
                data=urlencode({"update": q}).encode(),
                headers={"Content-Type": "application/x-www-form-urlencoded"})


def load(repo, path, ctype, ctx=None):
    url = f"{BASE}/repositories/{repo}/statements"
    if ctx:
        url += "?context=" + quote(ctx, safe="")
    with open(path, "rb") as f:
        return http("POST", url, data=f.read(), headers={"Content-Type": ctype})


def read(name):
    with open(os.path.join(SRC, name), encoding="utf-8") as f:
        return f.read()


def main():
    s, b = http("GET", f"{BASE}/rest/repositories")
    ids = [r["id"] for r in json.loads(b)]
    repo = "supplychain-kg" if "supplychain-kg" not in ids else "supplychain-kg2"
    rec("existing repos", s, ", ".join(ids), using=repo)

    # create repo (multipart)
    cfg = open(os.path.join(HERE, "repo-config.ttl"), encoding="utf-8").read().replace(
        '"supplychain-kg"', f'"{repo}"')
    boundary = uuid.uuid4().hex
    body = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"config\"; filename=\"config.ttl\"\r\n"
            f"Content-Type: text/turtle\r\n\r\n{cfg}\r\n--{boundary}--\r\n").encode()
    s, b = http("POST", f"{BASE}/rest/repositories", data=body,
                headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    rec("create repo", s, b)
    if s >= 300:
        return finish(repo)
    s, b = http("GET", f"{BASE}/rest/repositories/{repo}")
    rec("repo config as stored", s, b)

    # imports
    s, b = load(repo, os.path.join(SRC, "SupplyChain.owl"), "application/rdf+xml")
    rec("3a load SupplyChain.owl", s, b, size=size(repo))
    s, b = load(repo, os.path.join(SRC, "supplychain_basic.shacl"), "text/turtle", SHAPES_CTX)
    rec("3b load SHACL shapes (before data)", s, b, size=size(repo))
    s, b = load(repo, os.path.join(SRC, "supplychain_data.ttl"), "text/turtle")
    rec("3c load supplychain_data.ttl (validated)", s, b, size=size(repo))

    # reads
    for q in ["01_read_products", "05_multihop", "06_property_path", "07_variable_multihop"]:
        s, b, rows = select(repo, read(f"queries/{q}.sparql"))
        rec(f"4 query {q}", s, "" if rows is not None else b, rows=rows,
            count=None if rows is None else len(rows))
    P = "PREFIX sc: <http://example.com/supplychain#>\n"
    for label, q in [
        ("dependsOnSupplier", "SELECT ?p ?s WHERE { ?p sc:dependsOnSupplier ?s }"),
        ("stocksAtLocation", "SELECT ?o ?p WHERE { ?o sc:stocksAtLocation ?p }"),
        ("manufacturesProduct", "SELECT ?m ?p WHERE { ?m sc:manufacturesProduct ?p }"),
        ("types of demo:factory", "SELECT ?t WHERE { <http://example.com/supplychain/demo/factory> a ?t }"),
    ]:
        s, b, rows = select(repo, P + q)
        rec(f"4 inference {label}", s, "" if rows is not None else b, rows=rows,
            count=None if rows is None else len(rows))

    # updates
    def exists(iri):
        return select(repo, f"ASK {{ <{iri}> ?p ?o }}")[2]
    D = "http://example.com/supplychain/demo/"
    for q, subj in [("03_invalid_insert", "uncoded"), ("04_duplicate_code", "helmetCopy"),
                    ("02_valid_insert", "gloves"), ("08_insert_cycle", "metalTube")]:
        before = size(repo)
        s, b = update(repo, read(f"queries/{q}.sparql"))
        rec(f"6 update {q}", s, b, subject_exists=exists(D + subj), size_before=before, size_after=size(repo))

    # extra cycle shape, then retry 08 on a fresh cycle
    s, b = load(repo, os.path.join(SRC, "supplychain_cycle_only.shacl"), "text/turtle", SHAPES_CTX)
    rec("6 load supplychain_cycle_only.shacl", s, b, size=size(repo))
    s, b = update(repo, read("queries/08_insert_cycle.sparql"))
    rec("6 retry 08_insert_cycle (after cycle shape)", s, b, subject_exists=exists(D + "metalTube"))
    cyc = P + "PREFIX demo: <%s>\nINSERT DATA { demo:wheel a sc:Component . demo:spoke a sc:Component . demo:wheel sc:requiresComponent demo:spoke . demo:spoke sc:requiresComponent demo:wheel . }" % D
    s, b = update(repo, cyc)
    rec("6 new cycle wheel<->spoke (after cycle shape)", s, b, subject_exists=exists(D + "spoke"))
    finish(repo)


def finish(repo):
    with open(os.path.join(HERE, "results.json"), "w", encoding="utf-8") as f:
        json.dump({"repo": repo, "log": log}, f, indent=2)


if __name__ == "__main__":
    main()
