# =============================================================
# Week 2, Day 5: Project Studio
# Python Backend Engineering with Django  |  Trainer: Hafiz Shahzad
# Build TWO small projects. Work in steps: get each step working,
# print the result, and only then move to the next step.
# =============================================================

# -------------------------------------------------------------
# Project 1: API Data Fetcher   (folder: api_fetcher)
# -------------------------------------------------------------
# Step 1  step1_simple.py
#   - get https://jsonplaceholder.typicode.com/users with requests
#   - print the status code and how many users came back
#   - print the FIRST user's name and city (city is inside "address")
#   - make one clean row per user: name, email, city, company
#   - save the rows to data/users.json and data/users.csv
#
# Step 2  step2_safe.py
#   - copy step 1, then add try / except so the script prints a
#     friendly message when: there's no internet, the API is too slow,
#     or the API answers with an error like 404
#   - test it: turn off your WiFi and run it
#
# Step 3  step3_excel.py
#   - read data/users.csv with pandas
#   - add a helper column "email_domain" (the part after @)
#   - add a helper column "ending" (biz, net, org ...)
#   - count users per ending
#   - save both tables to data/users_report.xlsx (two sheets)
#
# Final  main.py
#   - put each step into its own function
#   - add options with argparse:  --limit  --out  --excel
#   - add README.md, requirements.txt and .gitignore

# -------------------------------------------------------------
# Project 2: File Organizer   (folder: file_organizer)
# -------------------------------------------------------------
# First run make_mess.py to create a test folder. Never test on your real Downloads!
#
# Step 1  step1_plan.py
#   - go through every file in Downloads_test
#   - find its ending (.jpg, .pdf ...) and make it lowercase
#   - print where it SHOULD go: Images, Documents, Code or Other
#
# Step 2  step2_move.py
#   - really move each file into its folder (make the folder first)
#   - if the name is taken, use cv_1.pdf, cv_2.pdf ...
#   - write every move into organizer.log
#   - print a summary: how many files per folder
#
# Final  organizer.py
#   - put each step into its own function
#   - dry run by default, move only with --apply
#   - add README.md and .gitignore (ignore Downloads_test and the log)

# -------------------------------------------------------------
# Marking (100 points per project)
# -------------------------------------------------------------
#   Works when a classmate follows your README ...... 30
#   Each step done and printed ....................... 20
#   Friendly error messages .......................... 15
#   Correct output files ............................. 15
#   README ........................................... 10
#   Git: a commit after every step ................... 10
#
# Demo: 2 minutes. What problem it solves -> run it live -> one thing you learned.
