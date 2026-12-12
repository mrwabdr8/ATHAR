import requests
import time

from backend.database.connections import mongo_db

BASE_URL = "http://127.0.0.1:8001"

session = requests.Session()
results = []


def test(name, path, params, expected=200,
         validator=None):

    start = time.perf_counter()

    try:

        response = session.get(
            BASE_URL + path,
            params=params,
            timeout=120
        )

        passed = response.status_code == expected

        if passed and validator:
            passed = bool(validator(response.json()))

        elapsed = (
            time.perf_counter() - start
        ) * 1000

        results.append((name, passed))

        print(
            f"[{'PASS' if passed else 'FAIL'}] "
            f"{name} | {response.status_code} | "
            f"{elapsed:.2f} ms"
        )

        if not passed:
            print(response.text[:1000])

        return passed

    except Exception as error:

        results.append((name, False))

        print(f"[FAIL] {name}: {error}")

        return False


def search_results(data):

    if isinstance(data, list):
        return data

    return data["results"]


def result_id(item):

    data = item.get("data") or {}

    return (
        data.get("_id")
        or data.get("id")
        or item.get("id")
        or item.get("_id")
    )


def search_ids(data):

    return [
        result_id(item)
        for item in search_results(data)
    ]


# ==========================================
# 1. SEMANTIC SEARCH
# ==========================================

print("\n=== SEMANTIC SEARCH ===")


test(
    "English exact search",
    "/search",
    {"q": "Dome of the Rock"},
    validator=lambda d:
        search_ids(d)[:1] == ["S010"]
)


test(
    "Arabic exact search",
    "/search",
    {"q": "قبة الصخرة"},
    validator=lambda d:
        search_ids(d)[:1] == ["S010"]
)


test(
    "Archaeological semantic search",
    "/search",
    {
        "q": "Ancient archaeological sites",
        "top_k": 5
    },
    validator=lambda d: bool(
        set(search_ids(d))
        & {"S005", "S006", "S008", "S019"}
    )
)


test(
    "Religious semantic search",
    "/search",
    {
        "q": "Religious heritage",
        "top_k": 5
    },
    validator=lambda d: bool(
        set(search_ids(d))
        & {"S002", "S003", "S010", "S011", "S012"}
    )
)


hebron_sites = {
    site["_id"]
    for site in mongo_db.sites.find(
        {"city_id": "C001"}
    )
}


test(
    "City filter",
    "/search",
    {
        "q": "Historical heritage",
        "city_id": "C001"
    },
    validator=lambda d:
        bool(search_ids(d))
        and set(search_ids(d)).issubset(hebron_sites)
)


test(
    "Top K limit",
    "/search",
    {
        "q": "Historical heritage",
        "top_k": 2
    },
    validator=lambda d:
        1 <= len(search_results(d)) <= 2
)


test(
    "Semantic review search",
    "/search",
    {
        "q": "جولة جميلة",
        "search_type": "reviews"
    },
    validator=lambda d:
        len(search_results(d)) > 0
)


test(
    "Irrelevant query",
    "/search",
    {"q": "xyz123"},
    validator=lambda d:
        len(search_results(d)) == 0
)


test(
    "Invalid short query",
    "/search",
    {"q": "a"},
    expected=422
)


test(
    "Invalid search type",
    "/search",
    {
        "q": "History",
        "search_type": "invalid"
    },
    expected=422
)


test(
    "Invalid Top K",
    "/search",
    {
        "q": "History",
        "top_k": 100
    },
    expected=422
)


# ==========================================
# 2. SMART TRIP PLANNER
# ==========================================

print("\n=== SMART TRIP PLANNER ===")


base_params = {
    "city_id": "C001",
    "budget": 500,
    "hours": 8,
    "interests": "History and architecture",
    "participants": 1
}


tour_map = {
    tour["_id"]: tour
    for tour in mongo_db.tours.find()
}


def selected_tours(data):

    assert "recommended_plan" in data

    found = set()

    def walk(value):

        if isinstance(value, dict):

            for key, item in value.items():

                if (
                    key in ["id", "_id", "tour_id"]
                    and isinstance(item, str)
                    and item in tour_map
                ):
                    found.add(item)

                walk(item)

        elif isinstance(value, list):

            for item in value:
                walk(item)

    walk(data["recommended_plan"])
    walk(data.get("alternatives", []))

    return [tour_map[t] for t in found]


def validate_plan(data, params, require_tour=False):

    tours = selected_tours(data)

    if require_tour and not tours:
        return False

    for tour in tours:

        price = tour.get(
            "price",
            tour.get("price_per_person")
        )

        duration = tour.get(
            "duration_minutes",
            tour.get("duration_min")
        )

        if price * params["participants"] > params["budget"]:
            return False

        if duration > params["hours"] * 60:
            return False

        if tour["available_seats"] < params["participants"]:
            return False

        if not set(tour["site_ids"]).issubset(hebron_sites):
            return False

    return True


baseline = test(
    "Valid trip with available tour",
    "/planner",
    base_params,
    validator=lambda d:
        validate_plan(d, base_params, True)
)


if baseline:

    for name, changes in [

        ("Budget constraint", {"budget": 1}),

        ("Duration constraint", {"hours": 0.1}),

        ("Capacity constraint", {"participants": 100}),

        ("Group budget constraint", {
            "budget": 100,
            "participants": 2
        })

    ]:

        params = {**base_params, **changes}

        test(
            name,
            "/planner",
            params,
            validator=lambda d, p=params:
                validate_plan(d, p)
        )

else:

    print(
        "[SKIP] Four planner constraint tests: "
        "baseline tour test did not pass."
    )


test(
    "Negative budget",
    "/planner",
    {**base_params, "budget": -100},
    expected=422
)


test(
    "Invalid duration",
    "/planner",
    {**base_params, "hours": 30},
    expected=422
)


test(
    "Invalid participants",
    "/planner",
    {**base_params, "participants": 0},
    expected=422
)


test(
    "Invalid interests",
    "/planner",
    {**base_params, "interests": "a"},
    expected=422
)


# ==========================================
# 3. FINAL REPORT
# ==========================================

total = len(results)

passed = sum(
    success for _, success in results
)

failed = total - passed

skipped = 0 if baseline else 4

print("\n" + "=" * 50)
print("ATHAR AI TEST REPORT")
print("=" * 50)

print("Total executed:", total)
print("Passed:", passed)
print("Failed:", failed)
print("Skipped:", skipped)

print(
    f"Success Rate: {passed / total * 100:.2f}%"
)

if failed:

    print("\nFAILED TESTS")

    for name, success in results:

        if not success:
            print("-", name)

print("=" * 50)

session.close()