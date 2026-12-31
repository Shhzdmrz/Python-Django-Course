# =============================================================
# API Data Fetcher, STEP 1: a plain script, top to bottom
# Run:  python step1_simple.py
# Read it like a recipe: each block does one small job.
# =============================================================
import csv
import json
import os

import requests

# ---------- 1. Ask the API for the users ----------
base = "https://jsonplaceholder.typicode.com"
url = base + "/users"
response = requests.get(url, timeout=10)
print("Status code:", response.status_code)

# ---------- 2. Turn the reply (text) into Python data ----------
users = response.json()
print("Users received:", len(users))

# ---------- 3. Look at ONE user first ----------
first_user = users[0]
print("First user name:", first_user["name"])

address = first_user["address"]          # address is a box inside the user
city = address["city"]
print("First user city:", city)

# ---------- 4. Make one clean row for every user ----------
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

print("Clean rows made:", len(rows))
print("First row:", rows[0])

# ---------- 5. Make sure the data folder exists ----------
os.makedirs("data", exist_ok=True)

# ---------- 6. Save as JSON ----------
json_file = open("data/users.json", "w")
json.dump(rows, json_file, indent=2)
json_file.close()
print("Saved data/users.json")

# ---------- 7. Save as CSV (opens in Excel) ----------
csv_file = open("data/users.csv", "w", newline="")
columns = ["name", "email", "city", "company"]
writer = csv.DictWriter(csv_file, columns)
writer.writeheader()

for row in rows:
    writer.writerow(row)

csv_file.close()
print("Saved data/users.csv")
