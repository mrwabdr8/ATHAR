import time
import requests

from getpass import getpass

from backend.database.connections import redis_client


BASE_URL = "http://127.0.0.1:8001"

session = requests.Session()

results = []
skipped = []


# ==========================================
# Test runner
# ==========================================

def test(name, method, path, expected=200,
         validator=None, **kwargs):

    start = time.perf_counter()

    try:

        response = session.request(
            method,
            BASE_URL + path,
            timeout=120,
            **kwargs
        )

        expected_codes = (
            expected
            if isinstance(expected, tuple)
            else (expected,)
        )

        passed = (
            response.status_code in expected_codes
        )

        if passed and validator:

            passed = bool(validator(response))

        elapsed = (
            time.perf_counter() - start
        ) * 1000

        results.append({
            "name": name,
            "passed": passed,
            "status": response.status_code,
            "time": elapsed
        })

        label = "PASS" if passed else "FAIL"

        print(
            f"[{label}] {name} | "
            f"{response.status_code} | "
            f"{elapsed:.2f} ms"
        )

        return response if passed else None

    except Exception as error:

        results.append({
            "name": name,
            "passed": False,
            "status": "ERROR",
            "time": 0
        })

        print(
            f"[FAIL] {name}: "
            f"{type(error).__name__}"
        )

        return None


# ==========================================
# 1. System Health
# ==========================================

print("\n=== SYSTEM HEALTH ===")

test("Backend Health", "GET", "/health")

test(
    "Database Health Endpoint",
    "GET",
    "/health/databases"
)

test("Swagger Schema", "GET", "/openapi.json")

test("Website", "GET", "/app")


# ==========================================
# 2. Heritage Data
# ==========================================

print("\n=== HERITAGE DATA ===")

test("All Cities", "GET", "/cities")

test("All Heritage Sites", "GET", "/sites")

test(
    "Sites in Jerusalem",
    "GET",
    "/sites",
    params={"city_id": "C005"}
)

test(
    "Hebron Old City",
    "GET",
    "/sites/S001"
)

test(
    "Dome of the Rock",
    "GET",
    "/sites/S010"
)

test(
    "Invalid Site",
    "GET",
    "/sites/S999999",
    expected=404
)


# ==========================================
# 3. Tourism Services
# ==========================================

print("\n=== TOURISM SERVICES ===")

test("All Providers", "GET", "/providers")

test("All Guides", "GET", "/guides")

test("All Guesthouses", "GET", "/guesthouses")

test("All Tours", "GET", "/tours")

test(
    "Tour Details",
    "GET",
    "/tours/T003"
)

test(
    "Guide Details",
    "GET",
    "/providers/G001"
)

test(
    "Guesthouse Availability",
    "GET",
    "/guesthouses/H001/availability"
)


# ==========================================
# 4. Integrated API
# ==========================================

print("\n=== DATABASE INTEGRATION ===")

redis_client.delete(
    "api:v1:site:S001:details"
)

required_fields = {
    "site",
    "city",
    "nearby_sites",
    "guides",
    "statistics",
    "similar_sites",
    "data_sources"
}

test(
    "Integrated Site Details",
    "GET",
    "/sites/S001/details",
    validator=lambda r: required_fields.issubset(
        r.json().keys()
    )
)


# ==========================================
# 5. Redis Cache
# ==========================================

print("\n=== REDIS CACHE ===")

redis_client.delete("api:v1:cities")

miss = test(
    "Cache MISS",
    "GET",
    "/cities",
    validator=lambda r:
        r.headers.get("X-Cache") == "MISS"
)

hit = test(
    "Cache HIT",
    "GET",
    "/cities",
    validator=lambda r:
        r.headers.get("X-Cache") == "HIT"
)

same_data = (
    miss is not None
    and hit is not None
    and miss.json() == hit.json()
)

results.append({
    "name": "Cache Response Consistency",
    "passed": same_data,
    "status": "CHECK",
    "time": 0
})

print(
    "[PASS] Cache Response Consistency"
    if same_data
    else "[FAIL] Cache Response Consistency"
)


# ==========================================
# 6. Unauthorized Access
# ==========================================

print("\n=== UNAUTHORIZED ACCESS ===")

test(
    "Protected User Profile",
    "GET",
    "/auth/me",
    expected=(401, 403)
)

test(
    "Protected Bookings",
    "GET",
    "/bookings/me",
    expected=(401, 403)
)

test(
    "Protected Analytics",
    "GET",
    "/analytics/summary",
    expected=(401, 403)
)

test(
    "Invalid Login",
    "POST",
    "/auth/login",
    expected=(400, 401),
    data={
        "username": "invalid@example.com",
        "password": "incorrect-password"
    }
)


# ==========================================
# 7. Visitor Authentication
# ==========================================

print("\n=== VISITOR TESTS ===")

visitor_email = input(
    "Visitor email (Enter to skip): "
).strip()

if visitor_email:

    visitor_password = getpass(
        "Visitor password: "
    )

    login = test(
        "Visitor Login",
        "POST",
        "/auth/login",
        data={
            "username": visitor_email,
            "password": visitor_password
        },
        validator=lambda r:
            bool(r.json().get("access_token"))
    )

    if login is not None:

        token = login.json()["access_token"]

        headers = {
            "Authorization": f"Bearer {token}"
        }

        test(
            "Visitor Identity",
            "GET",
            "/auth/me",
            headers=headers,
            validator=lambda r:
                r.json().get("role") == "visitor"
        )

        test(
            "Visitor Profile",
            "GET",
            "/auth/profile",
            headers=headers
        )

        test(
            "Visitor Bookings",
            "GET",
            "/bookings/me",
            headers=headers
        )

        test(
            "Visitor Recommendations",
            "GET",
            "/recommendations",
            headers=headers
        )

        test(
            "Visitor Analytics Forbidden",
            "GET",
            "/analytics/summary",
            expected=403,
            headers=headers
        )

        test(
            "Visitor Management Forbidden",
            "GET",
            "/bookings/manage",
            expected=403,
            headers=headers
        )

        logout = test(
            "Visitor Logout",
            "POST",
            "/auth/logout",
            expected=(200, 204),
            headers=headers
        )

        if logout is not None:

            test(
                "Revoked Token Rejected",
                "GET",
                "/auth/me",
                expected=401,
                headers=headers
            )

        else:
            skipped.append("Revoked token test")

    else:
        skipped.append("Visitor authenticated tests")

else:
    skipped.append("Visitor tests")


# ==========================================
# 8. Administrator Tests
# ==========================================

print("\n=== ADMIN TESTS ===")

admin_email = input(
    "Admin email (Enter to skip): "
).strip()

if admin_email:

    admin_password = getpass(
        "Admin password: "
    )

    login = test(
        "Admin Login",
        "POST",
        "/auth/login",
        data={
            "username": admin_email,
            "password": admin_password
        },
        validator=lambda r:
            bool(r.json().get("access_token"))
    )

    if login is not None:

        token = login.json()["access_token"]

        headers = {
            "Authorization": f"Bearer {token}"
        }

        test(
            "Admin Identity",
            "GET",
            "/auth/me",
            headers=headers,
            validator=lambda r:
                r.json().get("role") == "admin"
        )

        test(
            "Tourism Analytics",
            "GET",
            "/analytics/summary",
            headers=headers
        )

        test(
            "Peak Seasons Analytics",
            "GET",
            "/analytics/peaks",
            headers=headers
        )

        test(
            "Manage Bookings",
            "GET",
            "/bookings/manage",
            headers=headers
        )

        test(
            "Admin Logout",
            "POST",
            "/auth/logout",
            expected=(200, 204),
            headers=headers
        )

    else:
        skipped.append("Admin authenticated tests")

else:
    skipped.append("Admin tests")


# ==========================================
# 9. Final Report
# ==========================================

total = len(results)

passed = sum(
    item["passed"]
    for item in results
)

failed = total - passed

success_rate = (
    passed / total * 100
    if total else 0
)

print("\n" + "=" * 50)

print("ATHAR AUTOMATED API TEST REPORT")

print("=" * 50)

print("Total Tests:", total)
print("Passed:", passed)
print("Failed:", failed)
print("Skipped Groups:", len(skipped))

print(f"Success Rate: {success_rate:.2f}%")

if failed:

    print("\nFAILED TESTS")

    for item in results:

        if not item["passed"]:

            print(
                "-",
                item["name"],
                "|",
                item["status"]
            )

if skipped:

    print("\nSKIPPED")

    for item in skipped:
        print("-", item)

print("=" * 50)

session.close()