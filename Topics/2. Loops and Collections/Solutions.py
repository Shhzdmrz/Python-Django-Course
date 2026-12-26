# Day 3 SOLUTIONS: Loops and Collections
# Run: python day3_solutions.py  and pick an exercise
import random
from collections import Counter


def ex1_guessing_game():
    secret = random.randint(1, 50)
    attempts = 0
    while True:
        guess = int(input("Guess: "))
        attempts += 1
        if guess > secret:
            print("Too high")
        elif guess < secret:
            print("Too low")
        else:
            print(f"Correct! {attempts} attempts")
            break
        if attempts == 7:  # bonus
            print(f"Out of attempts. It was {secret}")
            break


def ex2_shopping_cart():
    cart = []
    while True:
        item = input("Item: ").strip().lower()
        if item == "done":
            break
        if item in cart:  # bonus
            print("Already in cart!")
            continue
        cart.append(item)
    for i, item in enumerate(cart, 1):
        print(f"{i}. {item}")
    print(f"Total items: {len(cart)}")


def ex3_student_records():
    students = []
    while True:
        choice = input("1 Add 2 View 3 Search 4 Top 5 Quit 6 Average\n> ").strip()
        if choice == "1":
            students.append({
                "name": input("Name: ").strip(),
                "roll_no": int(input("Roll no: ")),
                "marks": int(input("Marks: ")),
            })
        elif choice == "2":
            for st in students:
                print(f"{st['roll_no']:<5}{st['name']:<6}{st['marks']}")
        elif choice == "3":
            roll = int(input("Roll no: "))
            found = [st for st in students if st["roll_no"] == roll]
            print(found[0] if found else "Not found")
        elif choice == "4":
            if students:
                top = max(students, key=lambda s: s["marks"])
                print(f"Top: {top['name']} ({top['marks']})")
        elif choice == "5":
            break
        elif choice == "6" and students:  # bonus
            print(sum(s["marks"] for s in students) / len(students))


def hw1_fizzbuzz():
    for n in range(1, 51):
        if n % 15 == 0:
            print("FizzBuzz")
        elif n % 3 == 0:
            print("Fizz")
        elif n % 5 == 0:
            print("Buzz")
        else:
            print(n)


def hw2_word_counter():
    words = input("Sentence: ").lower().split()
    counts = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1
    for w, c in counts.items():
        print(f"{w}: {c}")
    top = max(counts, key=counts.get)  # bonus
    print(f"Most common: {top}")
    # The shortcut, once they've done it by hand:
    # print(Counter(words).most_common(1))


def hw3_phonebook():
    phonebook = {}
    while True:
        choice = input("1 Add  2 Search  3 Show  4 Quit  5 Delete\n> ").strip()
        if choice == "1":
            name = input("Name: ").strip()
            phonebook[name] = input("Number: ").strip()
        elif choice == "2":
            name = input("Name: ").strip()
            print(phonebook.get(name, "Not found"))
        elif choice == "3":
            for name, number in phonebook.items():
                print(f"{name}: {number}")
        elif choice == "4":
            break
        elif choice == "5":  # bonus
            name = input("Name: ").strip()
            if phonebook.pop(name, None) is None:
                print("Not found")
            else:
                print("Deleted")


if __name__ == "__main__":
    runs = {"1": ex1_guessing_game, "2": ex2_shopping_cart, "3": ex3_student_records,
            "h1": hw1_fizzbuzz, "h2": hw2_word_counter, "h3": hw3_phonebook}
    runs.get(input("Run which? (1-3, h1-h3): ").strip().lower(), lambda: print("Unknown choice"))()
