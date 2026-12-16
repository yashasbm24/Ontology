
import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

GRAPHDB_URL = "http://localhost:7200"
REPOSITORY = "supplychain-validation"

QUERY_ENDPOINT = f"{GRAPHDB_URL}/repositories/{REPOSITORY}"


def run_query(sparql):
    """Execute a read-only SPARQL query against GraphDB."""

    url = QUERY_ENDPOINT + "?" + urlencode({"query": sparql})

    request = Request(
        url,
        headers={"Accept": "application/sparql-results+json"}
    )

    with urlopen(request, timeout=30) as response:
        return json.load(response)


def main():
    query = """
    PREFIX sc: <http://example.com/supplychain#>

    SELECT ?factory ?warehouse ?product ?component
    WHERE {
        ?factory sc:operatesLocation ?warehouse .
        ?warehouse sc:stocksProduct ?product .
        ?product sc:requiresComponent ?component .
    }
    """

    print("Connecting to GraphDB...")
    print("Repository:", REPOSITORY)

    try:
        result = run_query(query)

        rows = result["results"]["bindings"]

        print("Connection successful!")
        print("Results found:", len(rows))

        for row in rows:
            print("\nFactory:", row["factory"]["value"])
            print("Warehouse:", row["warehouse"]["value"])
            print("Product:", row["product"]["value"])
            print("Component:", row["component"]["value"])

    except HTTPError as error:
        print("HTTP error:", error.code)
        print(error.read().decode("utf-8", errors="replace"))

    except URLError as error:
        print("Connection failed:", error.reason)


if __name__ == "__main__":
    main()
