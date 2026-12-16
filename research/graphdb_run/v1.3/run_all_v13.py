"""Rebuild supplychain-kg with the v1.3 files and run every read and update test.
Only ever deletes/recreates the repo named supplychain-kg. Writes results_v13.json."""
import io
import json
import os
import uuid
from contextlib import redirect_stdout
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

import graphdb_client_v13
import graphdb_update_test_v13
from graphdb_v13_common import GRAPHDB_URL as BASE, REPOSITORY as REPO, classify_error, describe

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(os.path.dirname(HERE), "repo-config.ttl")
SHAPES_CTX = "<http://rdf4j.org/schema/rdf4j#SHACLShapeGraph>"
assert REPO == "supplychain-kg"


def http(method, url, data=None, headers=None):
    try:
        with urlopen(Request(url, data=data, headers=headers or {}, method=method), timeout=120) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


def size():
    return int(http("GET", f"{BASE}/repositories/{REPO}/size")[1])


def main():
    out = {"repo": REPO, "steps": []}
    ids = [r["id"] for r in json.loads(http("GET", f"{BASE}/rest/repositories")[1])]
    if REPO in ids:
        print("delete existing", REPO, "->", http("DELETE", f"{BASE}/rest/repositories/{REPO}")[0])
    cfg = open(CONFIG, encoding="utf-8").read()
    b = uuid.uuid4().hex
    body = (f"--{b}\r\nContent-Disposition: form-data; name=\"config\"; filename=\"config.ttl\"\r\n"
            f"Content-Type: text/turtle\r\n\r\n{cfg}\r\n--{b}--\r\n").encode()
    s, _ = http("POST", f"{BASE}/rest/repositories", body, {"Content-Type": f"multipart/form-data; boundary={b}"})
    info = json.loads(http("GET", f"{BASE}/rest/repositories/{REPO}")[1])
    print(f"create {REPO} -> HTTP {s}, isShacl={info['params']['isShacl']['value']}")
    out["create"] = {"http": s, "isShacl": info["params"]["isShacl"]["value"]}

    for label, fname, ctype, ctx in [
        ("ontology", "SupplyChain_v1.3.owl", "application/rdf+xml", None),
        ("shapes", "supplychain_basic_v1.3.shacl", "text/turtle", SHAPES_CTX),
        ("data", "supplychain_data_v1.3.ttl", "text/turtle", None),
    ]:
        url = f"{BASE}/repositories/{REPO}/statements" + (f"?context={quote(ctx, safe='')}" if ctx else "")
        s, body = http("POST", url, open(os.path.join(HERE, fname), "rb").read(), {"Content-Type": ctype})
        n = size()
        print(f"load {label} ({fname}) -> HTTP {s}, size {n}")
        step = {"load": label, "http": s, "size": n}
        if s >= 300:
            kind, detail = classify_error(s, body)
            describe(kind, detail)
            step["error"] = {"kind": kind, "detail": detail}
        out["steps"].append(step)

    print("\n######## READ QUERIES")
    out["reads"] = graphdb_client_v13.main()
    print("\n######## UPDATE TESTS")
    out["updates"] = graphdb_update_test_v13.main()
    out["final_size"] = size()
    print("\nfinal size:", out["final_size"])
    json.dump(out, open(os.path.join(HERE, "results_v13.json"), "w", encoding="utf-8"), indent=2)


if __name__ == "__main__":
    main()
