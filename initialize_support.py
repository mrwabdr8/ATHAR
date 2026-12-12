import argparse

from pathlib import Path
from getpass import getpass
from collections import Counter, defaultdict
from bson import json_util

parser = argparse.ArgumentParser()
parser.add_argument("--apply", action="store_true")
args = parser.parse_args()

ROOT = Path(__file__).resolve().parent

data = json_util.loads(
    (ROOT / "data" / "demo_seed.json").read_text(
        encoding="utf-8"
    )
)

# Prepare Redis data

cities = defaultdict(dict)

for site in data["sites"]:
    cities[site["city_id"]][site["_id"]] = 1

ranking = Counter(
    visit["site_id"]
    for visit in data["visits"]
)

# Demo accounts

emails = [
    "admin@example.com",
    "athar.visitor@example.com",
    "omar@example.com",
    "mona@example.com"
]

print("City groups:", len(cities))
print("Ranked sites:", len(ranking))
print("Demo accounts:", len(emails))

if not args.apply:
    print("Preview mode. No changes made.")
    raise SystemExit(0)

from backend.database.connections import (
    mongo_db,
    redis_client
)

from backend.utils.security import hash_password

# Initialize Redis

with redis_client.pipeline() as pipe:

    for city_id, sites in cities.items():
        pipe.zadd(f"city:{city_id}:sites", sites)

    if ranking:
        pipe.zadd("ranking:sites:all", dict(ranking))

    pipe.execute()

print("Redis initialization completed.")

# Activate demo accounts

for email in emails:

    user = mongo_db.users.find_one({"email": email})

    if not user:
        print("Account missing:", email)
        continue

    if user.get("password_hash"):
        print("Already activated:", email)
        continue

    print("\nAccount:", email)

    password = getpass("New password: ")
    confirm = getpass("Confirm password: ")

    if password != confirm or len(password) < 8:
        print("Invalid password")
        continue

    mongo_db.users.update_one(
        {"_id": user["_id"], "password_hash": None},
        {"$set": {
            "password_hash": hash_password(password)
        }}
    )

    print("Account activated.")

print("Support initialization completed.")