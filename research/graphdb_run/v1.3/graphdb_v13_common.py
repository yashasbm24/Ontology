"""Shared helpers for the v1.3 GraphDB clients (stdlib only).

GraphDB rejects a write that breaks a SHACL rule with HTTP 500 and returns the
sh:ValidationReport as N-Triples. An OWL consistency-check failure (for example a
resource typed with two disjoint classes) is also HTTP 500, with a plain-text message.
classify_error() tells these apart from ordinary server errors.
"""
import json
import re
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

GRAPHDB_URL = "http://localhost:7200"
REPOSITORY = "supplychain-kg"
QUERY_ENDPOINT = f"{GRAPHDB_URL}/repositories/{REPOSITORY}"
UPDATE_ENDPOINT = f"{QUERY_ENDPOINT}/statements"

SH = "http://www.w3.org/ns/shacl#"
_TRIPLE = re.compile(r'^(\S+)\s+<([^>]+)>\s+(.+?)\s*\.\s*$')


def _term(raw):
    """Turn an N-Triples term into a readable string."""
    raw = raw.strip()
    if raw.startswith("<") and raw.endswith(">"):
        return raw[1:-1]
    if raw.startswith('"'):
        m = re.match(r'^"((?:[^"\\]|\\.)*)"', raw)
        if m:
            return bytes(m.group(1), "utf-8").decode("unicode_escape", errors="replace") \
                if "\\" in m.group(1) else m.group(1)
    return raw


def short(iri):
    """Shorten well-known namespaces for printing."""
    for ns, p in [("http://example.com/supplychain/demo/", "demo:"),
                  ("http://example.com/supplychain#", "sc:"),
                  (SH, "sh:")]:
        if iri.startswith(ns):
            return p + iri[len(ns):]
    return iri


def parse_shacl_report(body):
    """Return one dict per sh:ValidationResult in an N-Triples report body."""
    by_subject = {}
    for line in body.splitlines():
        m = _TRIPLE.match(line)
        if m:
            s, p, o = m.groups()
            by_subject.setdefault(s, {}).setdefault(p, []).append(o)
    results = []
    for props in by_subject.values():
        types = [_term(t) for t in props.get("http://www.w3.org/1999/02/22-rdf-syntax-ns#type", [])]
        if SH + "ValidationResult" not in types:
            continue
        get = lambda k: _term(props[SH + k][0]) if SH + k in props else None
        results.append({
            "focus": get("focusNode"),
            "path": get("resultPath"),
            "value": get("value"),
            "component": get("sourceConstraintComponent"),
            "message": get("resultMessage"),
        })
    return results


def classify_error(status, body):
    """('shacl', results) | ('owl-consistency', text) | ('server-error', text)."""
    if "http://www.w3.org/ns/shacl#ValidationReport" in body:
        return "shacl", parse_shacl_report(body)
    if "onsistency" in body or "inconsisten" in body.lower():
        return "owl-consistency", body.strip()[:800]
    return "server-error", body.strip()[:800]


def describe(kind, detail):
    """Print a classified error for a person to read."""
    if kind == "shacl":
        seen = set()
        print(f"  REJECTED by SHACL validation ({len(detail)} result(s)):")
        for r in detail:
            key = (r["focus"], r["path"], r["message"])
            if key in seen:
                continue
            seen.add(key)
            comp = short(r["component"] or "").replace("sh:", "")
            line = f"   - {short(r['focus'] or '?')}"
            if r["path"]:
                line += f" [{short(r['path'])}]"
            if r["value"]:
                line += f" value={short(r['value'])!r}"
            print(f"{line}: {r['message'] or '(no message)'}  <{comp}>")
    elif kind == "owl-consistency":
        print("  REJECTED by OWL consistency check:")
        print("   ", detail.replace("\n", "\n    "))
    else:
        print("  SERVER ERROR (not a validation failure):")
        print("   ", detail)


def select(sparql, infer=True):
    url = QUERY_ENDPOINT + "?" + urlencode({"query": sparql, "infer": str(infer).lower()})
    req = Request(url, headers={"Accept": "application/sparql-results+json"})
    with urlopen(req, timeout=60) as r:
        res = json.load(r)
    if "boolean" in res:
        return res["boolean"]
    return [{k: v["value"] for k, v in row.items()} for row in res["results"]["bindings"]]


def update(sparql):
    """Run a SPARQL update. Returns (ok, status, kind, detail)."""
    req = Request(UPDATE_ENDPOINT, data=urlencode({"update": sparql}).encode("utf-8"),
                  headers={"Content-Type": "application/x-www-form-urlencoded"}, method="POST")
    try:
        with urlopen(req, timeout=60) as r:
            return True, r.status, None, None
    except HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        kind, detail = classify_error(e.code, body)
        return False, e.code, kind, detail
    except URLError as e:
        return False, -1, "connection", str(e.reason)
