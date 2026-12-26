# Day 4 SOLUTIONS: Functions, Modules and Virtual Environments (trainer copy)
# Exercise 4 and homework 3 need:  pip install requests  (inside your venv)
import random
from datetime import date


# Exercise 1
def is_even(n: int) -> bool:
    return n % 2 == 0


def c_to_f(c: float) -> float:
    return c * 9 / 5 + 32


def discount(price: float, percent: float = 10) -> float:
    return price * (1 - percent / 100)


# Exercise 2
def check_password(pw: str) -> str:
    if len(pw) < 8:
        return "Weak"
    has_digit = any(ch.isdigit() for ch in pw)
    has_upper = any(ch.isupper() for ch in pw)
    if has_digit and has_upper:
        return "Strong"
    return "Medium"



# Homework 1: put these three in converters.py
def km_to_miles(km):
    return km * 0.621371


def kg_to_lbs(kg):
    return kg * 2.20462


# Homework 2
def make_otp(length=6):
    return "".join(str(random.randint(0, 9)) for _ in range(length))


# Extra practice
def age_on(birth_year):
    return date.today().year - birth_year


# Exercise 4: GitHub profile card (needs requests installed in the venv)
def github_profile(username):
    import requests
    r = requests.get("https://api.github.com/users/" + username, timeout=10)
    if r.status_code == 404:
        print("User not found")
        return
    data = r.json()
    print(f"Name: {data.get('name') or username}")
    print(f"Public repos: {data.get('public_repos')}")
    print(f"Followers: {data.get('followers')}")


# Homework 3: Repo lister
def list_repos(username):
    import requests
    r = requests.get(f"https://api.github.com/users/{username}/repos", timeout=10)
    if r.status_code == 404:
        print("User not found")
        return
    for repo in r.json():
        print(repo["name"])


if __name__ == "__main__":
    print(is_even(7), c_to_f(45), discount(2000), discount(2000, 25))
    print(check_password("abc"), check_password("pakistan"), check_password("Pakistan2026"))
    print(round(km_to_miles(10), 2), round(kg_to_lbs(70), 1), make_otp(), age_on(2004))
    if input("Try the GitHub card? (y/n): ").strip().lower() == "y":
        github_profile(input("Username: ").strip())
