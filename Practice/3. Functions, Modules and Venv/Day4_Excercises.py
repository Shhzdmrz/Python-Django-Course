# =============================================================
# Day 4 Exercises: Functions, Modules and Virtual Environments
# Python Backend Engineering with Django  |  Trainer: Hafiz Shahzad
# =============================================================

# -------------------------------------------------------------
# Exercise 1: Utility functions  (15 min)  ->  utils_practice.py
# -------------------------------------------------------------
# Write these functions. Each must RETURN its answer (not print it):
#   is_even(n)                    -> True or False
#   c_to_f(c)                     -> c * 9/5 + 32
#   discount(price, percent=10)   -> price after the discount
# Then call each one and print the results:
#   is_even(7) -> False, c_to_f(45) -> 113.0,
#   discount(2000) -> 1800.0, discount(2000, 25) -> 1500.0
# Bonus: add type hints to all three
#
# TODO: write your code here


# -------------------------------------------------------------
# Exercise 2: Password strength checker  (15 min)  ->  password.py
# -------------------------------------------------------------
# check_password(pw) returns "Weak", "Medium" or "Strong"
#   Weak:   shorter than 8 characters
#   Strong: 8+ characters with at least one digit AND one uppercase letter
#   Medium: anything else
# Hint: ch.isdigit() and ch.isupper()
# Bonus: also require a special character like ! or @ for Strong
#
# TODO: write your code here


# -------------------------------------------------------------
# Exercise 3: Refactor project  (30 min)  ->  records.py + main.py
# -------------------------------------------------------------
# Take your Day 3 student records program and split it up:
#   records.py: add_student, view_all, search, top_student
#   main.py:    only the menu loop, importing from records.py
# The program must work exactly as before.
# Bonus: average(students) that returns the class average
#
# TODO: write your code in records.py and main.py


# -------------------------------------------------------------
# Exercise 4: GitHub profile card  (15 min)  ->  github_card.py
# -------------------------------------------------------------
# 1. In a new folder:  python -m venv venv  then activate it
# 2. pip install requests
# 3. Ask for a GitHub username and call:
#       https://api.github.com/users/<username>
# 4. Print name, public_repos and followers
# 5. If status_code is 404, print "User not found"
# 6. pip freeze > requirements.txt, and create .gitignore containing:  venv/
#
# TODO: write your code here


# =============================================================
# HOMEWORK
# =============================================================
# H1 converters.py + main.py:  km_to_miles, kg_to_lbs, c_to_f in a module,
#    imported and used from main.py
#
# H2 otp.py:  make_otp(length=6) returns a random numeric code as a string
#
# H3 repos.py:  print the names of all public repos for a GitHub username
#    (https://api.github.com/users/<username>/repos returns a list of dicts)
