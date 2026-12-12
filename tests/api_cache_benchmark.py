import time
import requests
import statistics

from backend.database.connections import redis_client


URL = "http://127.0.0.1:8001/cities"
CACHE_KEY = "api:v1:cities"

ITERATIONS = 30

miss_times = []
hit_times = []

session = requests.Session()


def measure_request(expected_cache):

    start = time.perf_counter()

    response = session.get(
        URL,
        timeout=30
    )

    elapsed = (
        time.perf_counter() - start
    ) * 1000

    response.raise_for_status()

    cache_status = response.headers.get(
        "X-Cache", "UNKNOWN"
    ).upper()

    if cache_status != expected_cache:

        raise RuntimeError(
            f"Expected {expected_cache}, "
            f"received {cache_status}"
        )

    return elapsed, response.json()


# Warm-up requests

for _ in range(5):

    redis_client.delete(CACHE_KEY)

    measure_request("MISS")
    measure_request("HIT")


print("\nATHAR API CACHE BENCHMARK")
print("=" * 45)


# Benchmark

for i in range(ITERATIONS):

    redis_client.delete(CACHE_KEY)

    miss_time, miss_data = measure_request(
        "MISS"
    )

    hit_time, hit_data = measure_request(
        "HIT"
    )

    assert miss_data == hit_data

    miss_times.append(miss_time)
    hit_times.append(hit_time)

    print(
        f"Test {i + 1:02d}: "
        f"MISS = {miss_time:.4f} ms | "
        f"HIT = {hit_time:.4f} ms"
    )


# Calculate results

miss_avg = statistics.mean(miss_times)
hit_avg = statistics.mean(hit_times)

reduction = (
    (miss_avg - hit_avg) / miss_avg
) * 100

speedup = miss_avg / hit_avg


print("\nFINAL RESULTS")
print("=" * 45)

print("Requests per case:", ITERATIONS)

print(f"Average MISS: {miss_avg:.4f} ms")
print(f"Average HIT: {hit_avg:.4f} ms")

print(
    f"Median MISS: "
    f"{statistics.median(miss_times):.4f} ms"
)

print(
    f"Median HIT: "
    f"{statistics.median(hit_times):.4f} ms"
)

print(f"Latency reduction: {reduction:.2f}%")
print(f"Speedup: {speedup:.2f}x")

print("Response consistency: PASSED")

print("=" * 45)

session.close()