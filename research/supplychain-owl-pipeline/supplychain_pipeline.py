"""Run one SPARQL query or an update batch against the supply chain graph."""

import argparse
import os
import sys
from tempfile import NamedTemporaryFile
from pathlib import Path
from xml.sax import SAXException

from filelock import FileLock, Timeout
from owlrl import DeductiveClosure, OWLRL_Semantics
from pyparsing import ParseBaseException
from pyshacl import validate
from pyshacl.errors import ConstraintLoadError, ReportableRuntimeError, ShapeLoadError
from rdflib import Graph
from rdflib.compare import isomorphic
from rdflib.exceptions import ParserError
from rdflib.plugins.sparql.parserutils import CompValue
from rdflib.plugins.sparql.processor import prepareQuery, prepareUpdate

HERE = Path(__file__).resolve().parent
DEFAULT_ONTOLOGY = HERE / "SupplyChain.owl"
DEFAULT_SHAPES = HERE / "supplychain_basic.shacl"
DEFAULT_SPARQL = HERE / "supplychain.sparql"
DEFAULT_STATE = HERE / "supplychain_data.ttl"

DEMO_DATA = """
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
"""


def build_graph(
    ontology_path: Path = DEFAULT_ONTOLOGY,
    data_path: Path | None = None,
    *,
    demo: bool = False,
) -> Graph:
    """Load the ontology and optionally add a Turtle file or demo records."""
    if data_path is not None and demo:
        raise ValueError("Choose a data file or demo records.")
    graph = Graph().parse(ontology_path, format="xml")
    graph.bind("sc", "http://example.com/supplychain#")
    if data_path is not None:
        graph.parse(data_path, format="turtle")
    if demo:
        graph.parse(data=DEMO_DATA, format="turtle")
    return graph


def validate_graph(graph: Graph, shapes_path: Path = DEFAULT_SHAPES) -> tuple[bool, str]:
    """Return the SHACL conformance flag and readable validation report."""
    shapes_graph = Graph().parse(shapes_path, format="turtle")
    # Check asserted types while allowing SHACL to follow the class hierarchy.
    conforms, _, report = validate(graph, shacl_graph=shapes_graph, inference="none")
    return conforms, str(report)


def check_graph_scope(expression):
    """Keep SPARQL on the single local graph that the runner can save."""
    if isinstance(expression, CompValue):
        if expression.name in {"Graph", "ServiceGraphPattern", "DatasetClause"} or any(
            expression.get(key) if key in expression else False
            for key in ("quads", "using", "withClause")
        ):
            raise ValueError("Use the local default graph without GRAPH, SERVICE, FROM, USING, or WITH.")
        for value in expression.values():
            check_graph_scope(value)
    elif isinstance(expression, (list, tuple)):
        for value in expression:
            check_graph_scope(value)


def read_sparql(path: Path):
    """Parse one read query or a standard semicolon-separated update request."""
    source = path.read_text(encoding="utf-8-sig")
    try:
        query = prepareQuery(source)
    except ParseBaseException:
        update = prepareUpdate(source)
        if not update.algebra:
            raise ValueError("Add a SPARQL query or update to the SPARQL file.")
        for operation in update.algebra:
            if operation.name not in {"InsertData", "DeleteData", "DeleteWhere", "Modify"}:
                raise ValueError(f"Unsupported update operation: {operation.name}. Use INSERT or DELETE.")
            check_graph_scope(operation)
        return None, update
    check_graph_scope(query.algebra)
    return query, None


def save_data(graph: Graph, schema_triples: set, destination: Path) -> None:
    """Save asserted instance triples with an atomic file replacement."""
    data = Graph()
    for prefix, namespace in graph.namespaces():
        data.bind(prefix, namespace)
    for triple in graph:
        if triple not in schema_triples:
            data.add(triple)

    with NamedTemporaryFile(dir=destination.parent, suffix=".ttl", delete=False) as temp:
        temporary_path = Path(temp.name)
    try:
        data.serialize(destination=temporary_path, format="turtle")
        os.replace(temporary_path, destination)
    finally:
        temporary_path.unlink(missing_ok=True)


def run(args) -> int:
    query, update = read_sparql(args.sparql)
    with FileLock(str(args.state) + ".lock", timeout=10):
        graph = build_graph(args.ontology)
        schema_triples = set(graph)
        if args.state.exists():
            graph.parse(args.state, format="turtle")
            print(f"Loaded saved data from {args.state}")
        elif args.data is not None:
            graph.parse(args.data, format="turtle")
        elif args.demo:
            graph.parse(data=DEMO_DATA, format="turtle")

        print(f"Graph loaded: {len(graph)} asserted triples")
        conforms, report = validate_graph(graph, args.shapes)
        print(f"SHACL check before SPARQL execution\n{report}",
              file=sys.stdout if conforms else sys.stderr)
        if not conforms:
            return 1

        if update is not None:
            preview = graph + Graph()
            preview.update(update)
            if not schema_triples.issubset(preview):
                raise ValueError("The update removed ontology triples. Edit the ontology file directly.")

            conforms, report = validate_graph(preview, args.shapes)
            print(f"SHACL check of the proposed changes\n{report}",
                  file=sys.stdout if conforms else sys.stderr)
            if not conforms:
                return 1

            if isomorphic(graph, preview):
                print("No changes to save.")
            else:
                save_data(preview, schema_triples, args.state)
                print(f"Saved instance data to {args.state}")
            return 0

        # Expand the validated graph for this read only. Saved data stays asserted.
        DeductiveClosure(OWLRL_Semantics).expand(graph)
        result = graph.query(query)
        if result.type == "ASK":
            print(result.askAnswer)
        elif result.type == "SELECT":
            print(result.serialize(format="csv").decode("utf-8"), end="")
        else:
            print(result.serialize(format="turtle").decode("utf-8"), end="")
        return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ontology", type=Path, default=DEFAULT_ONTOLOGY)
    parser.add_argument("--shapes", type=Path, default=DEFAULT_SHAPES)
    parser.add_argument("--sparql", type=Path, default=DEFAULT_SPARQL)
    parser.add_argument("--state", type=Path, default=DEFAULT_STATE,
                        help="Turtle file where validated instance data is stored")
    seed = parser.add_mutually_exclusive_group()
    seed.add_argument("--data", type=Path, help="Initial Turtle instance data, used before a state file exists")
    seed.add_argument("--demo", action="store_true", help="Use demo records before a state file exists")
    args = parser.parse_args()
    args.state = args.state.resolve()

    try:
        for path in (args.ontology, args.shapes, args.sparql, args.data):
            if path is not None and (
                args.state == path.resolve()
                or (args.state.exists() and path.exists() and args.state.samefile(path))
            ):
                raise ValueError("Choose a state file separate from the input files.")
        return run(args)
    except (OSError, ValueError, ParserError, ParseBaseException, SAXException, Timeout,
            ConstraintLoadError, ShapeLoadError, ReportableRuntimeError) as error:
        parser.exit(2, f"Could not run the supply chain pipeline: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
