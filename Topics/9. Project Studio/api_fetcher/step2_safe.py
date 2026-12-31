# =============================================================
# API Data Fetcher, STEP 2: same script, but it survives problems
# No internet? API too slow? Wrong address? We print a friendly
# message instead of a scary red error.
# Run:  python step2_safe.py
# =============================================================
import csv
import json
import os

import requests

base = "https://jsonplaceholder.typicode.com"
url = base + "/users"

# ---------- 1. Ask the API, but be ready for trouble ----------
try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()          # 404 or 500? jump to except
except requests.exceptions.ConnectionError:
    print("No internet connection. Check your WiFi and try again.")
    exit()
except requests.exceptions.Timeout:
    print("The API took too long to answer. Try again later.")
    exit()
except requests.exceptions.HTTPError:
    print("The API said no. Status code:", response.status_code)
    exit()

users = response.json()
print("Users received:", len(users))

# ---------- 2. Clean rows ----------
rows = []

for user in users:
    address = user["address"]
    company = user["company"]

    row = {}
    row["name"] = user["name"]
    row["email"] = user["email"]
    row["city"] = address["city"]
    row["company"] = company["name"]

    rows.append(row)

# ---------- 3. Save JSON and CSV ----------
os.makedirs("data", exist_ok=True)

json_file = open("data/users.json", "w")
json.dump(rows, json_file, indent=2)
json_file.close()
print("Saved data/users.json")

csv_file = open("data/users.csv", "w", newline="")
columns = ["name", "email", "city", "company"]
writer = csv.DictWriter(csv_file, columns)
writer.writeheader()

for row in rows:
    writer.writerow(row)

csv_file.close()
print("Saved data/users.csv")
