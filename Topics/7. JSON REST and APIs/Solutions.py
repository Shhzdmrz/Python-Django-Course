# =============================================================
# Week 2, Day 3 SOLUTIONS: JSON, REST and APIs (trainer copy)
# Needs internet and:  pip install requests
# Run: python Solutions.py  and pick an exercise
# =============================================================
import csv
import json
from collections import Counter, defaultdict

import requests
from requests.exceptions import ConnectionError, HTTPError, Timeout

BASE = "https://jsonplaceholder.typicode.com"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
CITIES = {
    "multan": (30.2, 71.47),
    "lahore": (31.55, 74.34),
    "karachi": (24.86, 67.01),
    "islamabad": (33.69, 73.05),
}


def get_json(url, **params):
    """GET a URL and return parsed JSON, or None after printing a friendly error."""
    try:
        r = requests.get(url, params=params or None, timeout=10)
        r.raise_for_status()
        return r.json()
    except Timeout:
        print("The server is too slow right now. Try again.")
    except ConnectionError:
        print("Can't connect. Check your internet.")
    except HTTPError as e:
        print(f"Server said: {e}")
    return None


# ---------- Exercise 1
def posts_fetcher():
    try:
        user_id = int(input("User id (1-10): "))
    except ValueError:
        print("Please type a number")
        return
    user = get_json(f"{BASE}/users/{user_id}")
    if user:
        print(f"Posts by {user['name']}")
    posts = get_json(f"{BASE}/posts", userId=user_id)
    if posts is None:
        return
    for i, post in enumerate(posts, 1):
        print(f"{i}. {post['title']}")
    print(f"Total: {len(posts)} posts")


# ---------- Exercise 2
def weather_now():
    city = input("City (Multan, Lahore, Karachi, Islamabad): ").strip().lower() or "multan"
    if city not in CITIES:
        print("Unknown city")
        return
    lat, lon = CITIES[city]
    data = get_json(WEATHER_URL, latitude=lat, longitude=lon,
                    current="temperature_2m,wind_speed_10m")
    if data is None:
        return
    now, units = data["current"], data["current_units"]
    print(f"{city.title()} now: {now['temperature_2m']} {units['temperature_2m']}, "
          f"wind {now['wind_speed_10m']} {units['wind_speed_10m']}")


# ---------- Exercise 3: API Data Fetcher v1
def flatten_user(u):
    return {
        "name": u["name"],
        "email": u["email"],
        "city": u["address"]["city"],
        "company": u["company"]["name"],
    }


def fetcher_v1():
    users = get_json(f"{BASE}/users")
    if users is None:
        return
    clean = [flatten_user(u) for u in users]
    print(f"Fetched {len(clean)} users")
    with open("users.json", "w") as f:
        json.dump(clean, f, indent=2)
    print("Saved users.json")
    with open("users.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["name", "email", "city", "company"])
        w.writeheader()
        w.writerows(clean)
    print("Saved users.csv")


# ---------- Homework 2: Todo stats
def todo_stats():
    todos = get_json(f"{BASE}/todos")
    if todos is None:
        return
    stats = defaultdict(Counter)
    for t in todos:
        stats[t["userId"]]["done" if t["completed"] else "pending"] += 1
    for user_id, c in sorted(stats.items()):
        print(f"User {user_id}: {c['done']} done, {c['pending']} pending")


if __name__ == "__main__":
    runs = {"1": posts_fetcher, "2": weather_now, "3": fetcher_v1, "h2": todo_stats}
    runs.get(input("Run which? (1, 2, 3, h2): ").strip().lower(), lambda: print("Unknown choice"))()
