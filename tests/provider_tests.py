import requests

from getpass import getpass
from backend.database.connections import mongo_db

BASE = "http://127.0.0.1:8001"
results = []


def test(name, method, path, expected=200, **kwargs):

    response = requests.request(
        method,
        BASE + path,
        timeout=60,
        **kwargs
    )

    passed = response.status_code == expected

    results.append(passed)

    print(
        f"[{'PASS' if passed else 'FAIL'}] "
        f"{name} | {response.status_code}"
    )

    return response


accounts = [
    ("omar@example.com", "guide", "G001", "G002"),
    ("mona@example.com", "guesthouse_provider", "H001", "G001")
]


for email, role, own_id, other_id in accounts:

    print(f"\n=== {role.upper()} TESTS ===")

    password = getpass(f"Password for {email}: ")

    login = test(
        "Login",
        "POST",
        "/auth/login",
        data={
            "username": email,
            "password": password
        }
    )

    if login.status_code != 200:
        print("Remaining account tests skipped")
        continue

    token = login.json()["access_token"]

    headers = {
        "Authorization": f"Bearer {token}"
    }

    # View managed bookings

    test(
        "View own bookings",
        "GET",
        "/bookings/manage",
        headers=headers
    )

    # Update own profile using existing description

    provider = mongo_db.providers.find_one(
        {"_id": own_id}
    )

    test(
        "Update own profile",
        "PATCH",
        f"/providers/{own_id}",
        headers=headers,
        json={
            "description_en": provider["description_en"]
        }
    )

    # Attempt to update another provider

    other = mongo_db.providers.find_one(
        {"_id": other_id}
    )

    test(
        "Other provider update forbidden",
        "PATCH",
        f"/providers/{other_id}",
        expected=403,
        headers=headers,
        json={
            "description_en": other["description_en"]
        }
    )

    # Administrator permissions

    test(
        "Admin analytics forbidden",
        "GET",
        "/analytics/summary",
        expected=403,
        headers=headers
    )

    # Logout

    test(
        "Logout",
        "POST",
        "/auth/logout",
        headers=headers
    )


print("\n" + "=" * 45)
print("ATHAR PROVIDER TEST REPORT")
print("=" * 45)

print("Expected tests:", 12)
print("Executed:", len(results))
print("Passed:", sum(results))
print("Failed:", len(results) - sum(results))
print("Skipped:", 12 - len(results))

print("=" * 45)