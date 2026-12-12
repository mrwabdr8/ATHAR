import redis

from pymongo import MongoClient
from neo4j import GraphDatabase
from influxdb_client import InfluxDBClient
from pinecone import Pinecone

from backend import config


# 1. MongoDB Connection

mongo_client = MongoClient(
    config.MONGO_URI,
    serverSelectionTimeoutMS=5000
)

mongo_db = mongo_client[config.MONGO_DB]


# 2. Redis Connection

redis_client = redis.Redis(
    host=config.REDIS_HOST,
    port=config.REDIS_PORT,
    password=config.REDIS_PASSWORD,
    db=config.REDIS_DB,
    decode_responses=True,
    socket_timeout=5,
    socket_connect_timeout=5
)


# 3. Neo4j Connection

neo4j_driver = GraphDatabase.driver(
    config.NEO4J_URI,
    auth=(
        config.NEO4J_USER,
        config.NEO4J_PASSWORD
    ),
    connection_timeout=5
)


# 4. InfluxDB Connection

influx_client = InfluxDBClient(
    url=config.INFLUXDB_URL,
    token=config.INFLUXDB_TOKEN,
    org=config.INFLUXDB_ORG,
    timeout=5000
)


# 5. Pinecone Connection

pinecone_client = Pinecone(
    api_key=config.PINECONE_API_KEY
)

pinecone_index = pinecone_client.index(
    config.PINECONE_INDEX
)


# 6. InfluxDB Health Check

def check_influxdb():

    bucket = influx_client.buckets_api().find_bucket_by_name(
        config.INFLUXDB_BUCKET
    )

    if bucket is None:
        raise RuntimeError("Bucket not found")


# 7. Database Health Checks

def check_databases():

    results = {}

    checks = {
        "mongodb": lambda: mongo_client.admin.command("ping"),
        "redis": lambda: redis_client.ping(),
        "neo4j": lambda: neo4j_driver.verify_connectivity(),
        "influxdb": check_influxdb,
        "pinecone": lambda: pinecone_index.describe_index_stats()
    }

    for name, check in checks.items():

        try:
            check()
            results[name] = "connected"

        except Exception as error:
            results[name] = "disconnected"
            print(name, type(error).__name__)

    return results