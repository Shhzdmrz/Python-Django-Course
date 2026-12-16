# =============================================================
# Day 5 Exercises: Errors, Files and Project Studio
# =============================================================

# -------------------------------------------------------------
# Exercise 1: Safe calculator  (20 min)  ->  calculator.py
# -------------------------------------------------------------
# 1. Ask for two numbers and an operator (+ - * /)
# 2. NEVER crash:
#      not a number   -> "Numbers only!" and ask again
#      divide by zero -> "Can't divide by zero"
#      unknown operator -> a helpful message
# 3. Loop until the user types q
# Bonus: one function per operation
#
# TODO: write your code here


# -------------------------------------------------------------
# Project studio: CLI Task Manager  (60 min)  ->  task_manager/
# -------------------------------------------------------------
# Week 1 official output: a working CLI Task Manager with modular code,
# file storage and error handling.
#
# Menu: 1 Add, 2 List, 3 Mark done, 4 Delete, 5 Quit
# - Each task is a dictionary: {"title": "Revise loops", "done": False}
# - Save ALL tasks to tasks.json after every change (json.dump)
# - Load tasks.json when the program starts (empty list if the file is missing)
# - Bad input (letters, wrong task numbers) must never crash the program
# - Put each action in its own function
# Bonus: show [x] for done tasks and [ ] for pending ones
# Before pushing: write a README.md saying what it does and how to run it
#
# TODO: build it in its own folder


# =============================================================
# WEEKEND HOMEWORK
# =============================================================
# H1 Polish the Task Manager: add a priority (high, medium, low)
#    and list high priority tasks first
#
# H2 expenses.py:  add expenses (item, amount) to a CSV file and show
#    the total spent so far
#
# H3 quiz.py:  store 5 questions and answers in a JSON file, ask them,
#    keep score and save the best score
