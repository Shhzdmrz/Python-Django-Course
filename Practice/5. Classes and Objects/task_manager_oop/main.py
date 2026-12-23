# Week 1 Task Manager, rebuilt with classes (Week 2 Day 1 project)
from manager import TaskManager


def main():
    tm = TaskManager()
    while True:
        choice = input("1 Add  2 List  3 Done  4 Delete  5 Quit\n> ").strip()
        try:
            if choice == "1":
                tm.add(input("Task: "))
            elif choice == "2":
                print(tm)
            elif choice == "3":
                tm.complete(int(input("Task number: ")))
            elif choice == "4":
                print("Deleted:", tm.delete(int(input("Task number: "))).title)
            elif choice == "5":
                break
            else:
                print("Choose 1 to 5")
        except ValueError as e:
            print("Invalid input:", e)
        except IndexError as e:
            print(e)


if __name__ == "__main__":
    main()
