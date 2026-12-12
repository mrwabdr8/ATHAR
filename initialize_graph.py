import argparse
import json

from pathlib import Path

ROOT = Path(__file__).resolve().parent

GRAPH_FILE = ROOT / "data" / "graph_seed.json"
DEMO_FILE = ROOT / "data" / "demo_seed.json"

LABELS = {
    "Visitor", "City", "Site", "Guide",
    "Guesthouse", "Interest", "Tour"
}

RELATIONSHIPS = {
    "LOCATED_IN",
    "INTERESTED_IN",
    "RELATED_TO",
    "COVERS",
    "NEAR",
    "OFFERS",
    "INCLUDES"
}

parser = argparse.ArgumentParser()

mode = parser.add_mutually_exclusive_group()

mode.add_argument("--export", action="store_true")
mode.add_argument("--apply", action="store_true")

args = parser.parse_args()


# 1. Validate graph structure

def validate(data):

    ids = set()

    for node in data["nodes"]:

        assert node["label"] in LABELS
        assert node["id"] not in ids

        ids.add(node["id"])

    for rel in data["relationships"]:

        assert rel["type"] in RELATIONSHIPS
        assert rel["source"] in ids
        assert rel["target"] in ids

    print("Nodes:", len(data["nodes"]))

    print(
        "Relationships:",
        len(data["relationships"])
    )

    print("Graph validation: PASSED")


# 2. Export existing graph

if args.export:

    from bson import json_util
    from backend.database.connections import neo4j_driver

    demo = json_util.loads(
        DEMO_FILE.read_text(encoding="utf-8")
    )

    visitor_names = {
        u["_id"]: u["name"]
        for u in demo["users"]
        if u["role"] == "visitor"
    }

    nodes = []
    relationships = []

    with neo4j_driver.session() as session:

        result = session.run("""
            MATCH (n)
            RETURN labels(n) AS labels,
                   n.id AS id,
                   n.name AS name,
                   n.category AS category,
                   n.languages AS languages
        """)

        for row in result:

            label = row["labels"][0]

            name = row["name"]

            if label == "Visitor":
                name = visitor_names[row["id"]]

            props = {
                "id": row["id"],
                "name": name,
                "category": row["category"],
                "languages": row["languages"]
            }

            nodes.append({
                "id": row["id"],
                "label": label,
                "props": {
                    k: v for k, v in props.items()
                    if v is not None
                }
            })

        result = session.run("""
            MATCH (a)-[r]->(b)
            WHERE type(r) <> 'VISITED'
            RETURN a.id AS source,
                   b.id AS target,
                   type(r) AS type,
                   r.distance_km AS distance_km
        """)

        for row in result:

            props = {}

            if row["distance_km"] is not None:

                props["distance_km"] = (
                    row["distance_km"]
                )

            relationships.append({
                "source": row["source"],
                "target": row["target"],
                "type": row["type"],
                "props": props
            })

    data = {
        "nodes": nodes,
        "relationships": relationships
    }

    validate(data)

    GRAPH_FILE.parent.mkdir(exist_ok=True)

    GRAPH_FILE.write_text(
        json.dumps(
            data,
            indent=2,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )

    print("Graph exported successfully.")
    print("File:", GRAPH_FILE)

    raise SystemExit(0)


# 3. Load exported graph

data = json.loads(
    GRAPH_FILE.read_text(encoding="utf-8")
)

validate(data)


# 4. Preview mode

if not args.apply:

    print("Preview mode.")
    print("No database changes were made.")

    raise SystemExit(0)


# 5. Restore graph on a new installation

from backend.database.connections import neo4j_driver


def restore_graph(tx):

    count = tx.run("""
        MATCH (n)
        RETURN count(n) AS total
    """).single()["total"]

    if count > 0:
        raise RuntimeError(
            "Neo4j is not empty. Import cancelled."
        )

    for node in data["nodes"]:

        label = node["label"]

        tx.run(
            f"CREATE (n:{label}) SET n = $props",
            props=node["props"]
        ).consume()

    for rel in data["relationships"]:

        rel_type = rel["type"]

        tx.run(f"""
            MATCH (a {{id: $source}})
            MATCH (b {{id: $target}})
            MERGE (a)-[r:{rel_type}]->(b)
            SET r += $props
        """,
            source=rel["source"],
            target=rel["target"],
            props=rel["props"]
        ).consume()


with neo4j_driver.session() as session:

    session.execute_write(restore_graph)

    for label in sorted(LABELS):

        session.run(f"""
            CREATE CONSTRAINT athar_{label}_id
            IF NOT EXISTS
            FOR (n:{label})
            REQUIRE n.id IS UNIQUE
        """).consume()

print("Neo4j initialization completed.")