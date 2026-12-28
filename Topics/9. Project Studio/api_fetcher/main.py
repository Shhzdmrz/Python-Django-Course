"""API Data Fetcher: fetch users from JSONPlaceholder and save clean data.

Usage:
    python main.py                 # 10 users -> data/users.json + data/users.csv
    python main.py --limit 5 --excel
    python main.py --help
"""
import argparse
import sys

from client import APIClient, ConnectionError, HTTPError, Timeout
from storage import save_csv, save_json

BASE_URL = "https://jsonplaceholder.typicode.com"


def flatten_user(u):
    return {
        "name": u["name"],
        "email": u["email"],
        "city": u["address"]["city"],
        "company": u["company"]["name"],
    }


def parse_args(argv=None):
    p = argparse.ArgumentParser(description="Fetch users from an API and save clean data")
    p.add_argument("--limit", type=int, default=10, help="how many users to keep")
    p.add_argument("--out", default="data", help="output folder")
    p.add_argument("--excel", action="store_true", help="also write an Excel summary")
    return p.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    client = APIClient(BASE_URL)
    try:
        users = client.get("/users")
    except (ConnectionError, Timeout):
        print("Can't reach the API. Check your internet and try again.")
        return 1
    except HTTPError as e:
        print(f"The API returned an error: {e}")
        return 1

    rows = [flatten_user(u) for u in users[: args.limit]]
    print(f"Fetched {len(rows)} users")
    print(f"Saved {save_json(rows, f'{args.out}/users.json')}")
    print(f"Saved {save_csv(rows, f'{args.out}/users.csv')}")
    if args.excel:
        from report import excel_summary
        print(f"Saved {excel_summary(rows, f'{args.out}/users_summary.xlsx')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
