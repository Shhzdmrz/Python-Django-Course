# Day 5 SOLUTIONS: Errors and Files
import csv
import json
import os


# ---------- Exercise 1: Safe calculator
def ask_number(prompt):
    while True:
        value = input(prompt).strip()
        if value.lower() == "q":
            return None
        try:
            return float(value)
        except ValueError:
            print("Numbers only!")


def calculate(a, b, op):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return a / b  # may raise ZeroDivisionError
    raise ValueError(f"Unknown operator: {op}")


def ex1_safe_calculator():
    while True:
        a = ask_number("First: ")
        if a is None:
            break
        b = ask_number("Second: ")
        if b is None:
            break
        op = input("Operator: ").strip()
        try:
            print(f"Result: {calculate(a, b, op)}")
        except ZeroDivisionError:
            print("Can't divide by zero")
        except ValueError as e:
            print(e)


# ---------- Exercise 2: CLI Task Manager
TASKS_FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE) as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("tasks.json is damaged, starting empty")
        return []


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def list_tasks(tasks):
    if not tasks:
        print("No tasks yet")
    for i, t in enumerate(tasks, 1):
        mark = "x" if t["done"] else " "
        print(f"{i}. [{mark}] {t['title']}")


def pick_task(tasks):
    try:
        n = int(input("Task number: "))
        if 1 <= n <= len(tasks):
            return n - 1
    except ValueError:
        pass
    print("Invalid task number")
    return None


def ex2_task_manager():
    tasks = load_tasks()
    while True:
        choice = input("1 Add  2 List  3 Done  4 Delete  5 Quit\n> ").strip()
        if choice == "1":
            title = input("Task: ").strip()
            if title:
                tasks.append({"title": title, "done": False})
                save_tasks(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            i = pick_task(tasks)
            if i is not None:
                tasks[i]["done"] = True
                save_tasks(tasks)
        elif choice == "4":
            i = pick_task(tasks)
            if i is not None:
                print(f"Deleted: {tasks.pop(i)['title']}")
                save_tasks(tasks)
        elif choice == "5":
            break
        else:
            print("Choose 1 to 5")


# ---------- Homework 2: Expense tracker (CSV)
def hw2_expenses():
    file = "expenses.csv"
    new_file = not os.path.exists(file)
    with open(file, "a", newline="") as f:
        w = csv.DictWriter(f, ["item", "amount"])
        if new_file:
            w.writeheader()
        while True:
            item = input("Item (or done): ").strip()
            if item.lower() == "done":
                break
            try:
                w.writerow({"item": item, "amount": float(input("Amount: "))})
            except ValueError:
                print("Amount must be a number")
    with open(file) as f:
        total = sum(float(r["amount"]) for r in csv.DictReader(f))
    print(f"Total spent: Rs {total:,.0f}")


if __name__ == "__main__":
    runs = {"1": ex1_safe_calculator, "2": ex2_task_manager, "h2": hw2_expenses}
    runs.get(input("Run which? (1, 2, h2): ").strip().lower(), lambda: print("Unknown choice"))()
