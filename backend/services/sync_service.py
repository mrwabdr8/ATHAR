
import time
import sys

from datetime import datetime, timezone

from influxdb_client import Point
from influxdb_client.client.write_api import SYNCHRONOUS

from backend.config import (
    INFLUXDB_BUCKET,
    INFLUXDB_ORG
)

from backend.database.connections import (
    mongo_db,
    redis_client,
    neo4j_driver,
    influx_client,
    pinecone_index
)

db = mongo_db


def utc(value):

    if value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)

    return value.astimezone(timezone.utc)


# 1. Redis Cache

def invalidate(pattern):

    for key in redis_client.scan_iter(pattern):
        redis_client.delete(key)


# 2. InfluxDB Events

def write_event(kind, task_id, timestamp, tags, fields):

    point = (
        Point("tourism_activity")
        .tag("event_type", kind)
        .tag("sync_id", task_id)
        .time(utc(timestamp))
    )

    for key, value in tags.items():

        if value is not None:
            point.tag(key, str(value))

    for key, value in fields.items():

        if value is not None:
            point.field(key, value)

    with influx_client.write_api(
        write_options=SYNCHRONOUS
    ) as writer:

        writer.write(
            bucket=INFLUXDB_BUCKET,
            org=INFLUXDB_ORG,
            record=point
        )


# 3. Booking Synchronization

def sync_booking(task):

    booking = task["payload"]

    timestamp = booking["status_history"][-1]["timestamp"]

    write_event(
        task["kind"],
        task["_id"],
        timestamp,
        {
            "booking_type": booking["type"],
            "target_id": booking["target_id"]
        },
        {
            "count": 1,
            "event_id": task["_id"]
        }
    )

    invalidate("api:v1:tours:*")
    invalidate("api:v1:providers:*")


# 4. Visit Synchronization

def sync_visit(task):

    visit = task["payload"]

    site = db.sites.find_one({
        "_id": visit["site_id"]
    })

    if not site:
        raise ValueError("Site not found")

    user = db.users.find_one({
        "_id": visit["visitor_id"]
    })

    timestamp = utc(visit["visited_at"])

    with neo4j_driver.session() as session:

        result = session.run(
            """
            MATCH (s:Site {id: $site_id})

            MERGE (v:Visitor {id: $visitor_id})

            ON CREATE SET v.name = $name

            MERGE (v)-[r:VISITED {
                visit_id: $visit_id
            }]->(s)

            SET r.date = datetime($timestamp)

            RETURN count(r) AS total
            """,
            site_id=visit["site_id"],
            visitor_id=visit["visitor_id"],
            visit_id=visit["_id"],
            name=user["name"] if user else "Visitor",
            timestamp=timestamp.isoformat()
        ).single()

        if not result or result["total"] == 0:
            raise ValueError("Graph site not found")

    count = db.visits.count_documents({
        "site_id": visit["site_id"]
    })

    redis_client.zadd(
        "ranking:sites:all",
        {visit["site_id"]: count}
    )

    fields = {
        "count": 1,
        "event_id": visit["_id"]
    }

    booking = db.bookings.find_one({
        "_id": visit["booking_id"]
    })

    if booking:

        hours = (
            timestamp - utc(booking["created_at"])
        ).total_seconds() / 3600

        fields["lead_time_hours"] = float(hours)

    write_event(
        task["kind"],
        task["_id"],
        timestamp,
        {
            "site_id": visit["site_id"],
            "city_id": site["city_id"]
        },
        fields
    )


    # ATHAR: refresh integrated statistics
    invalidate("api:v1:site:*")


# 5. Review Synchronization

def sync_review(task):

    from backend.routers.search import get_model

    review = task["payload"]

    vector = get_model().encode(
        review["comment"],
        normalize_embeddings=True
    ).tolist()

    pinecone_index.upsert(
        namespace="visitor-reviews",
        vectors=[{
            "id": review["_id"],
            "values": vector,
            "metadata": {
                "target_id": review["target_id"],
                "target_type": review["target_type"],
                "rating": review["rating"],
                "comment": review["comment"]
            }
        }]
    )

    write_event(
        task["kind"],
        task["_id"],
        review["created_at"],
        {
            "target_id": review["target_id"],
            "target_type": review["target_type"]
        },
        {
            "count": 1,
            "rating": int(review["rating"]),
            "event_id": review["_id"]
        }
    )

    invalidate("api:v1:site:*")


# 6. Visitor Profile Synchronization

def sync_profile(task):

    user_id = task["payload"]["user_id"]

    user = db.users.find_one({
        "_id": user_id,
        "role": "visitor"
    })

    if not user:
        raise ValueError("Visitor not found")

    interests = user.get(
        "interest_ids",
        user.get("interests", [])
    )

    languages = user.get(
        "preferred_languages",
        user.get("languages", [])
    )

    def update_graph(tx):

        tx.run(
            """
            MERGE (v:Visitor {id: $id})

            SET v.name = $name,
                v.preferred_languages = $languages
            """,
            id=user_id,
            name=user["name"],
            languages=languages
        ).consume()

        tx.run(
            """
            MATCH (v:Visitor {id: $id})
                  -[r:INTERESTED_IN]->(:Interest)

            DELETE r
            """,
            id=user_id
        ).consume()

        result = tx.run(
            """
            MATCH (v:Visitor {id: $id})

            UNWIND $interests AS interest_id

            MATCH (i:Interest {id: interest_id})

            MERGE (v)-[:INTERESTED_IN]->(i)

            RETURN count(i) AS total
            """,
            id=user_id,
            interests=interests
        ).single()

        if result["total"] != len(interests):

            raise ValueError("Missing graph interests")

    with neo4j_driver.session() as session:

        session.execute_write(update_graph)


# 7. Process Tasks

def process_tasks():

    tasks = list(
        db.sync_tasks.find({
            "status": {
                "$in": ["pending", "failed"]
            },
            "attempts": {"$lt": 5}
        }).sort("created_at", 1).limit(100)
    )

    for task in tasks:

        task_id = task["_id"]

        db.sync_tasks.update_one(
            {"_id": task_id},
            {"$inc": {"attempts": 1}}
        )

        try:

            kind = task["kind"]

            if kind.startswith("booking_"):

                sync_booking(task)

            elif kind == "visit_completed":

                sync_visit(task)

            elif kind == "review_created":

                sync_review(task)

            elif kind == "profile_updated":

                sync_profile(task)

            else:

                raise ValueError("Unknown task type")

            db.sync_tasks.update_one(
                {"_id": task_id},
                {
                    "$set": {
                        "status": "completed",
                        "processed_at": datetime.now(
                            timezone.utc
                        )
                    },
                    "$unset": {"error": ""}
                }
            )

            print("[SUCCESS]", kind, task_id)

        except Exception as error:

            db.sync_tasks.update_one(
                {"_id": task_id},
                {
                    "$set": {
                        "status": "failed",
                        "error": type(error).__name__
                    }
                }
            )

            print(
                "[FAILED]",
                task_id,
                type(error).__name__
            )

    print("Processed tasks:", len(tasks))


# 8. Run Worker

if __name__ == "__main__":

    if "--watch" in sys.argv:

        print("ATHAR Synchronization Worker Started")

        while True:

            process_tasks()
            time.sleep(10)

    else:

        process_tasks()
