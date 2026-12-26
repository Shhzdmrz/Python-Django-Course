# =============================================================
# Day 3 Exercises: Loops and Collections
# Python Backend Engineering with Django  |  Trainer: Hafiz Shahzad
# Save each exercise as its own file in your python-course folder.
# =============================================================

# -------------------------------------------------------------
# Exercise 1: Number guessing game  (15 min)  ->  guess.py
# -------------------------------------------------------------
# 1. import random, then secret = random.randint(1, 50)
# 2. Keep asking the user to guess until they get it right
# 3. Print "Too high" or "Too low" after each guess
# 4. At the end print how many attempts it took
# Bonus: give up after 7 attempts and reveal the number
#
# TODO: write your code here


# -------------------------------------------------------------
# Exercise 2: Shopping cart  (15 min)  ->  cart.py
# -------------------------------------------------------------
# 1. Keep asking for item names until the user types done
# 2. Store each item in a list
# 3. Print the cart as a numbered list (use enumerate)
# 4. Print how many items are in the cart
# Bonus: if the item is already in the cart, print "Already in cart!"
#
# TODO: write your code here


# -------------------------------------------------------------
# Exercise 3: Student records project  (25 min)  ->  records.py
# -------------------------------------------------------------
# Store students as a LIST of DICTIONARIES:
#   {"name": "Ali", "roll_no": 101, "marks": 78}
# Menu (loop until Quit):
#   1 Add       ask name, roll no, marks and append a dictionary
#   2 View all  print every student as a neat table
#   3 Search    by roll no, print the student or "Not found"
#   4 Top       print the student with the highest marks
#   5 Quit
# Bonus: 6 Class average
# KEEP THIS FILE: on Day 4 you will refactor it into functions.
#
# TODO: write your code here


# =============================================================
# HOMEWORK: push to GitHub before the next class
# =============================================================
# H1 fizzbuzz.py:  Print 1 to 50. Multiples of 3 print Fizz, of 5 print Buzz,
#    of both print FizzBuzz, otherwise the number.
#
# H2 word_counter.py:  Ask for a sentence. Count how many times each word
#    appears using a dictionary.  ("To be or not to be" -> to: 2, be: 2, ...)
#
# H3 phonebook.py:  Menu: 1 Add, 2 Search, 3 Show all, 4 Quit.
#    Store contacts in a dictionary {name: number}.
