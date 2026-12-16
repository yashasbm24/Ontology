
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode

REPOSITORY = "supplychain-validation"
UPDATE_URL = f"http://localhost:7200/repositories/{REPOSITORY}/statements"

PREFIXES = """
PREFIX sc: <http://example.com/supplychain#>
PREFIX demo: <http://example.com/supplychain/demo/>
"""

def execute_update(sparql):
    body = urlencode({"update": sparql}).encode("utf-8")

    request = Request(
        UPDATE_URL,
        data=body,
        headers={
            "Content-Type": "application/x-www-form-urlencoded"
        },
        method="POST"
    )

    try:
        with urlopen(request, timeout=30) as response:
            print("SUCCESS:", response.status)
            return True

    except HTTPError as error:
        print("REJECTED / HTTP ERROR:", error.code)
        print(error.read().decode("utf-8", errors="replace"))
        return False

    except URLError as error:
        print("CONNECTION ERROR:", error.reason)
        return False


valid_insert = PREFIXES + """
INSERT DATA {
    demo:pythonValidBike a sc:Product ;
        sc:productCode "BIKE-PY-001" ;
        sc:productName "Python Test Bicycle" .
}
"""

invalid_insert = PREFIXES + """
INSERT DATA {
    demo:pythonInvalidBike a sc:Product .
}
"""

print("\nTEST 1: Valid Product")
execute_update(valid_insert)

print("\nTEST 2: Invalid Product")
execute_update(invalid_insert)
