# =============================================================
# Week 2, Day 2 Exercises: Decorators, Generators, Context Managers
# Python Backend Engineering with Django  |  Trainer: Hafiz Shahzad
# =============================================================

# -------------------------------------------------------------
# Exercise 1: Timer and logger decorators  (20 min)  ->  decorators.py
# -------------------------------------------------------------
# @timer     prints how long the function took: "slow_sum 0.0412s"
# @log_call  prints "Calling slow_sum(1000000)" before running it
# slow_sum(n) adds 1..n with a for loop and RETURNS the total
# Use functools.wraps in both decorators.
# Bonus: stack both decorators on slow_sum
#
# TODO: write your code here


# -------------------------------------------------------------
# Exercise 2: Generators  (15 min)  ->  generators.py
# -------------------------------------------------------------
# fibonacci(limit): yield 0, 1, 1, 2, 3, 5 ... while the number <= limit
#   list(fibonacci(50)) -> [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
# read_lines(path): yield each line of a file with strip()
# Use read_lines to count how many lines in app.log contain "ERROR"
# Bonus: even_numbers() yields 0, 2, 4 ... forever. Print the first 5.
#
# TODO: write your code here


# -------------------------------------------------------------
# Exercise 3: Your own context managers  (15 min)  ->  contexts.py
# -------------------------------------------------------------
# stopwatch(label) with @contextmanager prints "label: 1.001s"
# class TempFile:
#   __enter__ creates the file and returns its path
#   __exit__ deletes it
# Prove os.path.exists(path) is True inside the block, False after
# Bonus: a context manager that swallows ZeroDivisionError
#
# TODO: write your code here


# =============================================================
# HOMEWORK
# =============================================================
# H1 @require_login: only run the function if the global current_user is set,
#    otherwise print "Access denied"
# H2 batches(items, size): yield lists of `size` items
#    list(batches(range(7), 3)) -> [[0, 1, 2], [3, 4, 5], [6]]
# H3 indented(): context manager that indents every print inside it by 4 spaces
#    (hint: contextlib.redirect_stdout)
