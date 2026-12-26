# =============================================================
# Week 2, Day 1 SOLUTIONS: Classes and Objects (trainer copy)
# Run: python Solutions.py   (the Task Manager lives in task_manager_oop/)
# =============================================================
import math


# ---------- Exercise 1: Bank account
class BankAccount:
    def __init__(self, owner):
        self.owner = owner
        self.balance = 0
        self.transactions = []  # bonus

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.balance += amount
        self.transactions.append(("deposit", amount))

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount
        self.transactions.append(("withdraw", amount))

    def __str__(self):
        return f"{self.owner}: Rs {self.balance:,}"


# ---------- Exercise 2: Shapes
class Shape:
    def area(self):
        return 0

    def name(self):
        return type(self).__name__


class Rectangle(Shape):
    def __init__(self, w, h):
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h


class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return round(math.pi * self.r ** 2, 2)


class Triangle(Shape):
    def __init__(self, base, height):
        self.base, self.height = base, height

    def area(self):
        return 0.5 * self.base * self.height


# ---------- Homework 1: Library
class Book:
    def __init__(self, title, author):
        self.title, self.author = title, author
        self.lent = False

    def __str__(self):
        return f"{self.title} by {self.author}" + (" (lent)" if self.lent else "")


class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book):
        self.books[book.title] = book

    def lend(self, title):
        book = self.books[title]
        if book.lent:
            raise ValueError(f"{title} is already lent")
        book.lent = True

    def return_book(self, title):
        self.books[title].lent = False


# ---------- Homework 2: Vehicles
class Vehicle:
    def __init__(self, brand, wheels):
        self.brand, self.wheels = brand, wheels

    def describe(self):
        return f"{self.brand}, {self.wheels} wheels"


class Car(Vehicle):
    def __init__(self, brand):
        super().__init__(brand, 4)

    def describe(self):
        return "Car: " + super().describe()


class Bike(Vehicle):
    def __init__(self, brand):
        super().__init__(brand, 2)

    def describe(self):
        return "Bike: " + super().describe()


class Rickshaw(Vehicle):
    def __init__(self, brand):
        super().__init__(brand, 3)

    def describe(self):
        return "Rickshaw: " + super().describe()


if __name__ == "__main__":
    print("== Exercise 1")
    acc = BankAccount("Ali")
    acc.deposit(5000)
    acc.withdraw(1500)
    print(acc)
    try:
        acc.withdraw(10000)
    except ValueError as e:
        print("ValueError:", e)
    print(acc.transactions)

    print("== Exercise 2")
    shapes = [Rectangle(4, 5), Circle(2), Triangle(6, 3)]
    for sh in shapes:
        print(f"{sh.name()}: {sh.area()}")
    print("Sorted:", [s.name() for s in sorted(shapes, key=lambda s: s.area())])

    print("== Homework")
    lib = Library()
    lib.add_book(Book("Atomic Habits", "James Clear"))
    lib.lend("Atomic Habits")
    try:
        lib.lend("Atomic Habits")
    except ValueError as e:
        print("ValueError:", e)
    for v in [Car("Suzuki"), Bike("Honda"), Rickshaw("Sazgar")]:
        print(v.describe())
