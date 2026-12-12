import argparse

from pathlib import Path
from copy import deepcopy
from uuid import uuid5, NAMESPACE_URL
from datetime import datetime, timezone, timedelta

from bson import json_util
from pymongo.write_concern import WriteConcern


parser = argparse.ArgumentParser()
parser.add_argument("--apply", action="store_true")
args = parser.parse_args()

ROOT = Path(__file__).resolve().parent

data = json_util.loads(
    (ROOT / "data" / "demo_seed.json").read_text(
        encoding="utf-8"
    )
)

tasks = []
now = datetime.now(timezone.utc)


def enqueue(kind, payload):

    task_id = uuid5(
        NAMESPACE_URL,
        f"ATHAR:{kind}:{payload['_id']}"
    ).hex

    tasks.append({
        "_id": task_id,
        "kind": kind,
        "payload": deepcopy(payload),
        "status": "pending",
        "attempts": 0,
        "created_at": now + timedelta(
            milliseconds=len(tasks)
        )
    })


# 1. Booking events

for booking in data["bookings"]:

    history = booking["status_history"]

    for i, event in enumerate(history):

        status = event["status"]

        kind = (
            "booking_created"
            if status == "requested"
            else f"booking_{status}"
        )

        payload = deepcopy(booking)

        payload["status"] = status
        payload["status_history"] = history[:i + 1]

        enqueue(kind, payload)


# 2. Visit events

for visit in data["visits"]:

    enqueue("visit_completed", visit)


# 3. Review events

for review in data["reviews"]:

    enqueue("review_created", review)


# ATHAR: restore visitor profiles
for user in data["users"]:
    if user.get("role") == "visitor":
        enqueue("profile_updated", {
            "_id": user["_id"],
            "user_id": user["_id"]
        })


# 4. Validate tasks

ids = [task["_id"] for task in tasks]

assert len(ids) == len(set(ids))

print("=== ATHAR EVENT INITIALIZATION ===")

for kind in sorted({t["kind"] for t in tasks}):

    count = sum(
        t["kind"] == kind for t in tasks
    )

    print(kind, ":", count)

print("Total tasks:", len(tasks))
print("Validation: PASSED")


# 5. Preview mode

if not args.apply:

    print("\nPreview mode.")
    print("No database changes were made.")

    raise SystemExit(0)


# 6. Connect to MongoDB

from backend.database.connections import (
    mongo_db,
    mongo_client
)


# Protect existing data

if mongo_db.sync_tasks.count_documents({}) > 0:

    raise SystemExit(
        "Existing synchronization tasks found. "
        "Initialization cancelled."
    )


# Verify imported documents

for name in ["bookings", "visits", "reviews"]:

    expected = {
        doc["_id"] for doc in data[name]
    }

    actual = {
        doc["_id"]
        for doc in mongo_db[name].find({}, {"_id": 1})
    }

    if actual != expected:

        raise SystemExit(
            f"Data mismatch in {name}"
        )


# 7. Insert synchronization tasks

def initialize(session):

    mongo_db.sync_tasks.insert_many(
        tasks,
        session=session
    )


with mongo_client.start_session() as session:

    session.with_transaction(
        initialize,
        write_concern=WriteConcern("majority")
    )

print("Synchronization tasks created successfully.")
print("Start the synchronization worker.")