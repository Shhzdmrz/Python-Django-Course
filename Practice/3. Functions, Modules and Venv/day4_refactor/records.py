# Day 4 refactor solution: all record functions live here


def add_student(students, name, roll_no, marks):
    students.append({"name": name, "roll_no": roll_no, "marks": marks})


def view_all(students):
    for st in students:
        print(f"{st['roll_no']:<5}{st['name']:<6}{st['marks']}")


def search(students, roll_no):
    for st in students:
        if st["roll_no"] == roll_no:
            return st
    return None


def top_student(students):
    if not students:
        return None
    return max(students, key=lambda s: s["marks"])


def average(students):  # bonus
    if not students:
        return 0
    return sum(s["marks"] for s in students) / len(students)
