# =============================================================
# Week 2, Day 1 Exercises: Classes and Objects
# Python Backend Engineering with Django  |  Trainer: Hafiz Shahzad
# =============================================================

# -------------------------------------------------------------
# Exercise 1: Bank account  (20 min)  ->  bank.py
# -------------------------------------------------------------
# class BankAccount:
#   - __init__(self, owner): balance starts at 0
#   - deposit(amount): adds money (reject amounts <= 0)
#   - withdraw(amount): raise ValueError("Insufficient balance") if too low
#   - __str__: "Ali: Rs 3,500"
# Bonus: keep a list of transactions and print them
#
# TODO: write your code here


# -------------------------------------------------------------
# Exercise 2: Shapes and polymorphism  (15 min)  ->  shapes.py
# -------------------------------------------------------------
# Parent class Shape with area() and name()
# Children: Rectangle(w, h), Circle(r), Triangle(base, height)
# Loop over [Rectangle(4, 5), Circle(2), Triangle(6, 3)] and print:
#   Rectangle: 20
#   Circle: 12.57
#   Triangle: 9.0
# Bonus: sort the shapes by area (sorted with key=)
#
# TODO: write your code here


# -------------------------------------------------------------
# Project: Task Manager, OOP edition  (40 min)  ->  task_manager_oop/
# -------------------------------------------------------------
# task.py:     class Task  (title, done, mark_done(), to_dict(), __str__)
# manager.py:  class TaskManager (tasks, filename, add, complete, delete,
#              load and save with JSON; bad input never crashes)
# main.py:     only the menu loop: 1 Add, 2 List, 3 Done, 4 Delete, 5 Quit
# Tasks must still be there after you close and reopen the program.
#
# TODO: build it in the task_manager_oop folder


# =============================================================
# HOMEWORK
# =============================================================
# H1 library.py:  classes Book and Library. add_book, lend(title), return_book(title).
#    Lending a book that is already lent raises ValueError.
# H2 vehicles.py: Vehicle parent with Car, Bike and Rickshaw children,
#    each overriding describe().
# H3 Finish the OOP Task Manager and push it with a README.md
