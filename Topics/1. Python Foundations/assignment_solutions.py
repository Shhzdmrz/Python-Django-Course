# =============================================================
# Day 1 SOLUTIONS 
# =============================================================


def exercise_1():
    # 7 Dec 2026
    print("My name is Ali")
    print("I live in Multan")
    print("I want to become a backend engineer")


def exercise_2():
    name = input("Name: ")
    age = int(input("Age: "))
    city = input("City: ")
    subject = input("Favourite subject: ")

    print("===== PROFILE =====")
    print(f"{name}, {age}, from {city}")
    print(f"Loves: {subject}")
    # Bonus
    print(f"Born around: {2026 - age}")


def exercise_3():
    bill = float(input("Bill amount: "))
    friends = int(input("Friends: "))

    service = bill * 10 / 100
    total = bill + service
    share = total / friends

    print(f"Service charge: Rs {service}")
    print(f"Total: Rs {total}")
    print(f"Each pays: Rs {share}")
    # Bonus
    print(f"Rounded: Rs {round(share)}")


def exercise_4():
    english = int(input("English: "))
    maths = int(input("Maths: "))
    computer = int(input("Computer: "))

    if english < 0 or english > 100 or maths < 0 or maths > 100 or computer < 0 or computer > 100:
        print("Invalid marks")
    else:
        total = english + maths + computer
        percentage = total * 100 / 300

        if percentage >= 80:
            grade = "A"
        elif percentage >= 60:
            grade = "B"
        elif percentage >= 40:
            grade = "C"
        else:
            grade = "Fail"

        print(f"Total: {total} / 300")
        print(f"Percentage: {percentage}%")
        print(f"Grade: {grade}")

        # Bonus
        if english >= 90 or maths >= 90 or computer >= 90:
            print("Excellent!")


def homework_1():
    number = int(input("Enter a number: "))
    if number % 2 == 0:
        print(f"{number} is even")
    else:
        print(f"{number} is odd")


def homework_2():
    units = int(input("Units used: "))
    if units <= 100:
        bill = units * 10
    else:
        bill = 100 * 10 + (units - 100) * 15
    print(f"Total bill: Rs {bill}")


def homework_3():
    full_name = input("Full name: ")
    year = input("Birth year: ")
    username = full_name.strip().lower().replace(" ", "") + year
    print(f"Username: {username}")


if __name__ == "__main__":
    choice = input("Run which? (1-4 for exercises, h1-h3 for homework): ").strip().lower()
    runs = {
        "1": exercise_1, "2": exercise_2, "3": exercise_3, "4": exercise_4,
        "h1": homework_1, "h2": homework_2, "h3": homework_3,
    }
    runs.get(choice, lambda: print("Unknown choice"))()