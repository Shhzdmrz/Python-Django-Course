# =============================================================
# API Data Fetcher, FINAL: the same steps, now wrapped in functions
# Each function does ONE job from step1 / step2 / step3.
#
# Run:
#   python main.py                  -> 10 users, JSON + CSV
#   python main.py --limit 5        -> only 5 users
#   python main.py --excel          -> also make the Excel report
#   python main.py --help           -> show all options
# =============================================================
import argparse
import csv
import json
import os

import pandas as pd
import requests

BASE = "https://jsonplaceholder.typicode.com"
URL = BASE + "/users"


def fetch_users(url):
    """Ask the API for users. Returns a list, or None if something went wrong."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.exceptions.ConnectionError:
        print("No internet connection. Check your WiFi and try again.")
        return None
    except requests.exceptions.Timeout:
        print("The API took too long to answer. Try again later.")
        return None
    except requests.exceptions.HTTPError:
        print("The API said no. Status code:", response.status_code)
        return None

    users = response.json()
    return users


def make_rows(users, limit):
    """Turn nested user data into flat rows. Keep only the first `limit` users."""
    rows = []

    for user in users:
        if len(rows) == limit:
            break

        address = user["address"]
        company = user["company"]

        row = {}
        row["name"] = user["name"]
        row["email"] = user["email"]
        row["city"] = address["city"]
        row["company"] = company["name"]

        rows.append(row)

    return rows


def save_json(rows, file_path):
    json_file = open(file_path, "w")
    json.dump(rows, json_file, indent=2)
    json_file.close()
    print("Saved", file_path)


def save_csv(rows, file_path):
    csv_file = open(file_path, "w", newline="")
    columns = ["name", "email", "city", "company"]
    writer = csv.DictWriter(csv_file, columns)
    writer.writeheader()

    for row in rows:
        writer.writerow(row)

    csv_file.close()
    print("Saved", file_path)


def make_excel_report(csv_path, excel_path):
    df = pd.read_csv(csv_path)

    email_parts = df["email"].str.split("@")
    df["email_domain"] = email_parts.str[1]

    domain_parts = df["email_domain"].str.split(".")
    df["ending"] = domain_parts.str[1]

    users_per_ending = df["ending"].value_counts()

    excel_file = pd.ExcelWriter(excel_path)
    df.to_excel(excel_file, sheet_name="users", index=False)
    users_per_ending.to_excel(excel_file, sheet_name="by_ending")
    excel_file.close()
    print("Saved", excel_path)


def main():
    # ---------- read the options typed after "python main.py" ----------
    parser = argparse.ArgumentParser(description="Fetch users from an API and save them")
    parser.add_argument("--limit", type=int, default=10, help="how many users to keep")
    parser.add_argument("--out", default="data", help="folder to save files in")
    parser.add_argument("--excel", action="store_true", help="also make an Excel report")
    options = parser.parse_args()

    # ---------- the steps, in order ----------
    users = fetch_users(URL)
    if users is None:
        return

    rows = make_rows(users, options.limit)
    print("Clean rows made:", len(rows))

    os.makedirs(options.out, exist_ok=True)

    json_path = os.path.join(options.out, "users.json")
    csv_path = os.path.join(options.out, "users.csv")
    excel_path = os.path.join(options.out, "users_report.xlsx")

    save_json(rows, json_path)
    save_csv(rows, csv_path)

    if options.excel:
        make_excel_report(csv_path, excel_path)


if __name__ == "__main__":
    main()
