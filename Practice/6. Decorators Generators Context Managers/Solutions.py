# =============================================================
# Week 2, Day 2 SOLUTIONS: Decorators, Generators, Context Managers
# Run: python Solutions.py
# =============================================================
import io
import os
import time
from contextlib import contextmanager, redirect_stdout
from functools import wraps


# ---------- Exercise 1: decorators
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        t = time.perf_counter() - start
        print(f"{func.__name__} {t:.4f}s")
        return result
    return wrapper


def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        parts = [repr(a) for a in args] + [f"{k}={v!r}" for k, v in kwargs.items()]
        print(f"Calling {func.__name__}({', '.join(parts)})")
        return func(*args, **kwargs)
    return wrapper


@timer
@log_call
def slow_sum(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


# ---------- Exercise 2: generators
def fibonacci(limit):
    a, b = 0, 1
    while a <= limit:
        yield a
        a, b = b, a + b


def read_lines(path):
    with open(path) as f:
        for line in f:
            yield line.strip()


def even_numbers():
    n = 0
    while True:
        yield n
        n += 2


# ---------- Exercise 3: context managers
@contextmanager
def stopwatch(label):
    start = time.perf_counter()
    try:
        yield
    finally:
        print(f"{label}: {time.perf_counter() - start:.3f}s")


class TempFile:
    def __init__(self, path):
        self.path = path

    def __enter__(self):
        with open(self.path, "w") as f:
            f.write("temporary\n")
        return self.path

    def __exit__(self, exc_type, exc, tb):
        if os.path.exists(self.path):
            os.remove(self.path)
        return False  # don't hide errors


class IgnoreZeroDivision:  # bonus
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return exc_type is ZeroDivisionError  # True swallows it


# ---------- Homework
current_user = None


def require_login(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if current_user is None:
            print("Access denied")
            return None
        return func(*args, **kwargs)
    return wrapper


@require_login
def view_profile():
    print(f"Profile of {current_user}")


def batches(items, size):
    batch = []
    for item in items:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch


@contextmanager
def indented(spaces=4):
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        yield
    for line in buffer.getvalue().splitlines():
        print(" " * spaces + line)


if __name__ == "__main__":
    print("== Exercise 1")
    print(slow_sum(1_000_000))

    print("== Exercise 2")
    print(list(fibonacci(50)))
    with open("app.log", "w") as f:
        f.write("INFO start\nERROR disk full\nINFO retry\nERROR timeout\nINFO done\n")
    print("ERROR lines:", sum(1 for line in read_lines("app.log") if "ERROR" in line))
    os.remove("app.log")
    gen = even_numbers()
    print([next(gen) for _ in range(5)])

    print("== Exercise 3")
    with stopwatch("sleep"):
        time.sleep(0.2)
    with TempFile("scratch.txt") as path:
        print(os.path.exists(path))
    print(os.path.exists("scratch.txt"))
    with IgnoreZeroDivision():
        1 / 0
    print("Still running after 1 / 0")

    print("== Homework")
    view_profile()
    current_user = "Ali"
    view_profile()
    print(list(batches(range(7), 3)))
    with indented():
        print("inside")
        print("also inside")
