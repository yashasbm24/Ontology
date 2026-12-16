"""v1.3 read client: runs the read queries against supplychain-kg and prints rows."""
import os
import sys
from urllib.error import HTTPError, URLError

from graphdb_v13_common import REPOSITORY, classify_error, describe, select, short

HERE = os.path.dirname(os.path.abspath(__file__))
QUERIES = ["01_read_products", "05_multihop", "06_property_path", "07_variable_multihop",
           "10_depends_on_supplier", "11_stocks_at_location", "12_subcomponents"]


def main():
    print("Repository:", REPOSITORY)
    results = {}
    for name in QUERIES:
        with open(os.path.join(HERE, "queries", name + ".sparql"), encoding="utf-8") as f:
            q = f.read()
        print(f"\n== {name}")
        try:
            rows = select(q)
        except HTTPError as e:
            describe(*classify_error(e.code, e.read().decode("utf-8", "replace")))
            continue
        except URLError as e:
            print("  Connection failed:", e.reason)
            sys.exit(1)
        results[name] = rows
        print(f"  {len(rows)} row(s)")
        for row in rows:
            print("   ", ", ".join(f"{k}={short(v)}" for k, v in row.items()))
    return results


if __name__ == "__main__":
    main()
