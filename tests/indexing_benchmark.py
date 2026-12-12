from backend.database.connections import mongo_db

collection = mongo_db.sites

query = {"city_id": "C005"}

# Find existing index

index_name = None
temporary = False

for index in collection.list_indexes():

    keys = list(index["key"].items())

    if (
        keys
        and keys[0] == ("city_id", 1)
        and not index.get("partialFilterExpression")
        and not index.get("sparse")
        and not index.get("hidden")
    ):
        index_name = index["name"]
        break

# Create temporary index if needed

if index_name is None:

    index_name = collection.create_index(
        [("city_id", 1)],
        name="athar_benchmark_city_id"
    )

    temporary = True


def explain(hint):

    result = mongo_db.command(
        "explain",
        {
            "find": "sites",
            "filter": query,
            "hint": hint
        },
        verbosity="executionStats"
    )

    stats = result["executionStats"]

    return {
        "returned": stats["nReturned"],
        "examined": stats["totalDocsExamined"],
        "keys": stats["totalKeysExamined"],
        "time": stats["executionTimeMillis"]
    }


try:

    # Without using index

    before = explain({"$natural": 1})

    # With index

    after = explain(index_name)

    assert before["returned"] == after["returned"]

    reduction = (
        (before["examined"] - after["examined"])
        / max(before["examined"], 1)
    ) * 100

    print("\nATHAR INDEXING BENCHMARK")
    print("=" * 45)

    print("Total sites:", collection.count_documents({}))
    print("Query:", query)
    print("Index:", index_name)

    print("\nWITHOUT INDEX")

    for key, value in before.items():
        print(key, ":", value)

    print("\nWITH INDEX")

    for key, value in after.items():
        print(key, ":", value)

    print("\nDocument scan reduction:")
    print(f"{reduction:.2f}%")

    print("=" * 45)

finally:

    if temporary:
        collection.drop_index(index_name)