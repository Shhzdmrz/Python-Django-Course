# =============================================================
# Week 2, Day 3 Exercises: JSON, REST and APIs
# Python Backend Engineering with Django  |  Trainer: Hafiz Shahzad
# Setup (inside your venv):  pip install requests
# =============================================================

# -------------------------------------------------------------
# Exercise 1: Posts fetcher  (15 min)  ->  posts.py
# -------------------------------------------------------------
# API: https://jsonplaceholder.typicode.com  (free, fake, no key)
# 1. Ask for a user id (1 to 10). Handle non-numbers with try/except.
# 2. GET /posts with params={"userId": id} and timeout=10
# 3. Print each title, numbered, then "Total: 10 posts"
# Bonus: GET /users/<id> first and print "Posts by <name>"
#
# TODO: write your code here


# -------------------------------------------------------------
# Exercise 2: Weather right now  (15 min)  ->  weather.py
# -------------------------------------------------------------
# API: https://api.open-meteo.com/v1/forecast  (free, no key)
# params: latitude=30.2, longitude=71.47,
#         current="temperature_2m,wind_speed_10m"
# Print: "Multan now: 18.4 °C, wind 6.1 km/h"
# (look inside r.json()["current"] and r.json()["current_units"])
# Handle Timeout and ConnectionError.
# Bonus: a dict of cities -> (lat, lon) and ask which city
#   Lahore 31.55, 74.34 | Karachi 24.86, 67.01 | Islamabad 33.69, 73.05
#
# TODO: write your code here


# -------------------------------------------------------------
# Exercise 3: API Data Fetcher v1  (25 min)  ->  fetcher_v1.py
# -------------------------------------------------------------
# 1. GET https://jsonplaceholder.typicode.com/users
# 2. For each user keep: name, email, city (address -> city),
#    company (company -> name)
# 3. Save the clean list to users.json (json.dump, indent=2)
#    and users.csv (csv.DictWriter)
# 4. Print "Fetched 10 users", "Saved users.json", "Saved users.csv"
# 5. Any network error: print a friendly message, never crash
#
# TODO: write your code here


# =============================================================
# HOMEWORK
# =============================================================
# H1 Currency checker: find a free exchange-rate API, read its docs,
#    print today's USD to PKR rate
# H2 Todo stats: from /todos on jsonplaceholder, count completed vs pending per user
# H3 Docs checklist: write the 6-point checklist (base URL, endpoints,
#    parameters, auth, rate limits, example response) for any public API in a README
