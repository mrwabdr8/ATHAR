import os
import time
import statistics
import uuid
import redis

from dotenv import load_dotenv
from pymongo import MongoClient
from bson.json_util import dumps, loads

load_dotenv()

# MongoDB Connection

mongo = MongoClient(os.getenv("MONGO_URI"))
db = mongo[os.getenv("MONGO_DB")]

# Redis Connection

cache = redis.Redis(
    host=os.getenv("REDIS_HOST"),
    port=int(os.getenv("REDIS_PORT")),
    password=os.getenv("REDIS_PASSWORD"),
    db=int(os.getenv("REDIS_DB", "0")),
    decode_responses=True
)

cache.ping()

prefix = "benchmark:" + uuid.uuid4().hex
key = prefix + ":S001"

mongo_times = []
redis_times = []

try:

    # Prepare cache

    site = db.sites.find_one({"_id": "S001"})

    if site is None:
        raise RuntimeError("Site S001 not found")

    cache.setex(key, 300, dumps(site))

    # MongoDB Benchmark

    for _ in range(100):

        start = time.perf_counter()

        data = db.sites.find_one({"_id": "S001"})

        mongo_times.append(
            (time.perf_counter() - start) * 1000
        )

    # Redis Benchmark

    for _ in range(100):

        start = time.perf_counter()

        data = loads(cache.get(key))

        redis_times.append(
            (time.perf_counter() - start) * 1000
        )

    # Calculate Results

    mongo_avg = statistics.mean(mongo_times)
    redis_avg = statistics.mean(redis_times)

    improvement = (
        (mongo_avg - redis_avg) / mongo_avg
    ) * 100

    speedup = mongo_avg / redis_avg

    print("\nATHAR Performance Benchmark")
    print("------------------------------")
    print("Requests per database: 100")
    print(f"MongoDB Average: {mongo_avg:.4f} ms")
    print(f"Redis Average: {redis_avg:.4f} ms")
    print(f"Speedup: {speedup:.2f}x")
    print(f"Latency Reduction: {improvement:.2f}%")

finally:

    cache.delete(key)
    cache.close()
    mongo.close()