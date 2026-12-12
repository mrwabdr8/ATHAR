import os
import time
import subprocess

from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import PyMongoError
from pymongo.write_concern import WriteConcern

load_dotenv()

client = MongoClient(
    os.getenv("MONGO_URI"),
    serverSelectionTimeoutMS=2000
)

db = client[os.getenv("MONGO_DB")]

collection = db.replication_test.with_options(
    write_concern=WriteConcern(w="majority", wtimeout=3000)
)

# Check cluster health

status = client.admin.command("replSetGetStatus")

members = status["members"]

if len(members) != 3 or any(
    m["health"] != 1 or m["stateStr"] not in
    ["PRIMARY", "SECONDARY"] for m in members
):
    raise RuntimeError("Cluster is not ready")

# Identify current primary

primary = next(
    m["name"] for m in members
    if m["stateStr"] == "PRIMARY"
)

containers = {
    "mongodb:27017": "athar_mongodb",
    "mongodb2:27018": "athar_mongodb2",
    "mongodb3:27019": "athar_mongodb3"
}

container = containers[primary]

print("Original Primary:", primary)
print("Stopping:", container)

try:

    start = time.monotonic()

    subprocess.run(
        ["docker", "stop", container],
        check=True
    )

    # Test recovery

    while time.monotonic() - start < 60:

        try:

            result = collection.replace_one(
                {"_id": "BENCHMARK_TEST"},
                {
                    "_id": "BENCHMARK_TEST",
                    "message": "Recovery successful"
                },
                upsert=True
            )

            if result.acknowledged:

                elapsed = time.monotonic() - start

                print("New Primary:", client.primary)
                print("Recovery Time:", round(elapsed, 2), "seconds")
                print("Write Successful: True")
                break

        except PyMongoError:

            print("Waiting for election...")
            time.sleep(0.5)

    else:
        print("Recovery test failed")

finally:

    subprocess.run(
        ["docker", "start", container],
        check=True
    )

    client.close()

    print("Original node restarted")