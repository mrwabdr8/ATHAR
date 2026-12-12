import argparse

from pathlib import Path
from bson import json_util
from pymongo.write_concern import WriteConcern

parser = argparse.ArgumentParser()

parser.add_argument(
    "--apply",
    action="store_true"
)

parser.add_argument("--extend-tours", action="store_true")

args = parser.parse_args()

ROOT = Path(__file__).resolve().parent

seed_file = ROOT / "data" / "demo_seed.json"

if not seed_file.exists():
    raise SystemExit("Demo data file not found.")

data = json_util.loads(
    seed_file.read_text(encoding="utf-8")
)

collections = [
    "users",
    "cities",
    "interests",
    "sites",
    "providers",
    "tours",
    "bookings",
    "visits",
    "reviews",
    "stay_inventory"
]


if args.extend_tours:

    import json
    from datetime import datetime, timezone, timedelta

    from backend.database.connections import (
        mongo_db, neo4j_driver, redis_client
    )

    graph_file = ROOT / "data" / "graph_seed.json"

    graph = json.loads(
        graph_file.read_text(encoding="utf-8")
    )

    cities = [
        ("C001", "Hebron", "الخليل", "G001"),
        ("C002", "Bethlehem", "بيت لحم", "G002"),
        ("C003", "Jericho", "أريحا", "G001"),
        ("C004", "Nablus", "نابلس", "G002"),
        ("C005", "Jerusalem", "القدس", "G001"),
        ("C006", "Ramallah", "رام الله", "G002")
    ]

    options = [
        ("Walking Tour", "جولة مشي", 35, 60),
        ("Cultural Tour", "جولة ثقافية", 55, 120),
        ("Historical Tour", "جولة تاريخية", 75, 180),
        ("Heritage Tour", "جولة تراثية", 95, 240)
    ]

    start = datetime.now(timezone.utc).replace(
        hour=9, minute=0, second=0, microsecond=0
    ) + timedelta(days=3)

    def add_relationship(source, target, rel_type):

        if not any(
            r["source"] == source
            and r["target"] == target
            and r["type"] == rel_type
            for r in graph["relationships"]
        ):
            graph["relationships"].append({
                "source": source,
                "target": target,
                "type": rel_type,
                "props": {}
            })

    with neo4j_driver.session() as session:

        for i, (cid, en, ar, gid) in enumerate(cities):

            site_ids = [
                s["_id"] for s in data["sites"]
                if s["city_id"] == cid
            ]

            if not site_ids:
                continue

            provider = next(
                p for p in data["providers"]
                if p["_id"] == gid
            )

            provider["covered_sites"] = sorted(set(
                provider.get("covered_sites", []) + site_ids
            ))

            result = mongo_db.providers.update_one(
                {"_id": gid, "type": "guide"},
                {"$addToSet": {
                    "covered_sites": {"$each": site_ids}
                }}
            )

            if result.matched_count != 1:
                raise RuntimeError(f"Missing guide: {gid}")

            for j, (kind, kind_ar, price, duration) in enumerate(options):

                tid = f"TDEMO-{cid}-{j+1}"

                tour = next(
                    (t for t in data["tours"] if t["_id"] == tid),
                    None
                )

                if tour is None:

                    tour = {
                        "_id": tid,
                        "name": f"{en} {kind}",
                        "name_en": f"{en} {kind}",
                        "name_ar": f"{kind_ar} في {ar}",
                        "guide_id": gid,
                        "site_ids": (
                            site_ids[:1] if j == 0 else site_ids
                        ),
                        "price": price,
                        "currency": "ILS",
                        "duration_minutes": duration,
                        "capacity": 20,
                        "available_seats": 20,
                        "scheduled_at": start + timedelta(
                            days=i + j * 7
                        ),
                        "synthetic": True
                    }

                    data["tours"].append(tour)

                mongo_db.tours.update_one(
                    {"_id": tid},
                    {"$setOnInsert": tour},
                    upsert=True
                )

                session.run("""
                    MATCH (g:Guide {id: $gid})
                    MERGE (t:Tour {id: $tid})
                    SET t.name = $name
                    MERGE (g)-[:OFFERS]->(t)
                    WITH g, t
                    UNWIND $sites AS sid
                    MATCH (s:Site {id: sid})
                    MERGE (g)-[:COVERS]->(s)
                    MERGE (t)-[:INCLUDES]->(s)
                """,
                    gid=gid,
                    tid=tid,
                    name=tour["name"],
                    sites=tour["site_ids"]
                ).consume()

                if not any(
                    n["id"] == tid for n in graph["nodes"]
                ):
                    graph["nodes"].append({
                        "id": tid,
                        "label": "Tour",
                        "props": {
                            "id": tid,
                            "name": tour["name"]
                        }
                    })

                add_relationship(gid, tid, "OFFERS")

                for sid in tour["site_ids"]:
                    add_relationship(gid, sid, "COVERS")
                    add_relationship(tid, sid, "INCLUDES")

                print("READY:", tour["name"])

    seed_file.write_text(
        json_util.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    graph_file.write_text(
        json.dumps(graph, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    for pattern in [
        "api:v1:tours:*",
        "api:v1:providers:*",
        "api:v1:site:*:details"
    ]:
        for key in redis_client.scan_iter(pattern):
            redis_client.delete(key)

    print("SUCCESS: Demo tours ready.")

    raise SystemExit(0)


# 1. Validate demo data

print("=== ATHAR DEMO DATA ===")

total = 0

for name in collections:

    documents = data[name]

    ids = [doc["_id"] for doc in documents]

    if len(ids) != len(set(ids)):
        raise SystemExit(
            f"Duplicate IDs in {name}"
        )

    print(name, ":", len(documents))

    total += len(documents)

for user in data["users"]:

    if user.get("password_hash"):
        raise SystemExit(
            "Password hash found in exported data."
        )

print("Total records:", total)
print("Data validation: PASSED")


# 2. Preview mode

if not args.apply:

    print("\nPreview mode.")
    print("No database changes were made.")

    raise SystemExit(0)


# 3. Connect to MongoDB

from backend.database.connections import (
    mongo_db,
    mongo_client
)

# 4. Protect existing databases

for name in mongo_db.list_collection_names():

    if name.startswith("system."):
        continue

    if mongo_db[name].count_documents({}) > 0:

        raise SystemExit(
            "Database is not empty. "
            "Initialization cancelled."
        )


# 5. Restore demo records

def restore_data(session):

    for name in collections:

        if data[name]:

            mongo_db[name].insert_many(
                data[name],
                session=session
            )


with mongo_client.start_session() as session:

    session.with_transaction(
        restore_data,
        write_concern=WriteConcern("majority")
    )


# 6. Verify imported data

print("\n=== IMPORT VERIFICATION ===")

for name in collections:

    count = mongo_db[name].count_documents({})

    assert count == len(data[name])

    print(name, ":", count)

print("\nMongoDB initialization completed.")