# =============================================================
# Week 2, Day 5: Project Studio
# Python Backend Engineering with Django  |  Trainer: Hafiz Shahzad
# Official Week 2 output: API Data Fetcher + File Automation Script
# =============================================================

# -------------------------------------------------------------
# Project 1: API Data Fetcher  ->  api_fetcher/
# -------------------------------------------------------------
# Must:
#   - fetch data from a public API (jsonplaceholder /users, or open-meteo)
#   - flatten nested JSON into clean rows
#   - save JSON and CSV (and an Excel summary with pandas for full marks)
#   - survive timeouts, no internet and 4xx/5xx errors
#   - take options with argparse:  --limit  --out  --excel
#   - use at least one class (APIClient) and one decorator (@retry or @timer)
#   - README.md, requirements.txt, .gitignore
#
# Suggested files: main.py, client.py, storage.py, report.py

# -------------------------------------------------------------
# Project 2: File Automation Script  ->  file_organizer/
# -------------------------------------------------------------
# Must:
#   - sort a folder's files into Images / Documents / Code / Other
#   - DRY RUN by default, move only with --apply
#   - never overwrite: cv.pdf exists? save as cv_1.pdf
#   - log every move to organizer.log (logging module)
#   - print a summary at the end
#   - README.md and .gitignore (ignore the test folder and logs)
#
# Suggested files: organizer.py (class Organizer), categories.py, make_mess.py

# -------------------------------------------------------------
# Marking (100 points per project)
# -------------------------------------------------------------
#   Works from a fresh clone using the README ... 30
#   Structure: classes, functions, files ......... 20
#   Error handling ............................... 15
#   Correct output ............................... 15
#   README ....................................... 10
#   Git history: several meaningful commits ...... 10
#
# Demo: 2 minutes. Problem -> live run -> one lesson -> next step.
