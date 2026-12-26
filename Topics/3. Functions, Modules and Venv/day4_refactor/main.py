# Day 4 refactor solution: only the menu loop lives here
from records import add_student, view_all, search, top_student, average

students = []
while True:
    choice = input("1 Add 2 View 3 Search 4 Top 5 Quit 6 Average\n> ").strip()
    if choice == "1":
        add_student(students, input("Name: "), int(input("Roll no: ")), int(input("Marks: ")))
    elif choice == "2":
        view_all(students)
    elif choice == "3":
        print(search(students, int(input("Roll no: "))) or "Not found")
    elif choice == "4":
        top = top_student(students)
        print(f"Top: {top['name']} ({top['marks']})" if top else "No students")
    elif choice == "5":
        break
    elif choice == "6":
        print(f"Average: {average(students)}")
