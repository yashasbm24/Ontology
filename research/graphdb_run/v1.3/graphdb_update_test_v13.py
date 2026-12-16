"""v1.3 update tests: each insert, its expected outcome, and what GraphDB actually did."""
import os

from graphdb_v13_common import REPOSITORY, describe, select, update

HERE = os.path.dirname(os.path.abspath(__file__))
DEMO = "http://example.com/supplychain/demo/"

# (query file, expect accepted?, ASK pattern that is true only if the insert landed)
TESTS = [
    ("03_invalid_insert", False, f"<{DEMO}uncoded> ?p ?o"),
    ("04_duplicate_code", False, f"<{DEMO}helmetCopy> ?p ?o"),
    ("02_valid_insert", True, f"<{DEMO}gloves> ?p ?o"),
    ("08_insert_cycle", False, f"<{DEMO}frame> <http://example.com/supplychain#requiresComponent> ?x"),
    ("09_insert_cycle_v13", False, f"<{DEMO}metalTube> <http://example.com/supplychain#hasSubComponent> ?x"),
]


def main():
    print("Repository:", REPOSITORY)
    summary = []
    for name, expect_ok, ask in TESTS:
        with open(os.path.join(HERE, "queries", name + ".sparql"), encoding="utf-8") as f:
            q = f.read()
        print(f"\n== {name} (expect {'ACCEPT' if expect_ok else 'REJECT'})")
        ok, status, kind, detail = update(q)
        if ok:
            print(f"  ACCEPTED (HTTP {status})")
        else:
            print(f"  HTTP {status}")
            describe(kind, detail)
        landed = select(f"ASK {{ {ask} }}", infer=False)
        verdict = "PASS" if ok == expect_ok and landed == expect_ok else "FAIL"
        print(f"  data present after: {landed} -> {verdict}")
        msgs = sorted({r["message"] for r in detail}) if kind == "shacl" else ([kind] if kind else [])
        summary.append({"test": name, "http": status, "accepted": ok, "kind": kind,
                        "messages": msgs, "present_after": landed, "verdict": verdict})
    print("\nSUMMARY")
    for s in summary:
        print(f"  {s['verdict']}  {s['test']}: HTTP {s['http']} {s['kind'] or 'accepted'} {s['messages']}")
    return summary


if __name__ == "__main__":
    main()
