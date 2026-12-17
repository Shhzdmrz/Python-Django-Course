# Menu: Add, List, Done, Delete, Quit
# Each task is a dict: title, done {title: "some value", done: True/False }
# Save to tasks.json after every change 
# Load it at start, empty if missing
# One function per action, never crash
import os
import json

TASKS_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(TASKS_FILE):#is file exit
        return []
    #load data
    with open(TASKS_FILE) as f:
        data = json.load(f)
        if len(data) == 0:
            return []
        else:
            return data

def save_task(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def pick_task(tasks, op):
    task_number = input(f"Task number to {op}: ")
    try:
        num = int(task_number)
        if 1 <= num <= len(tasks):
            return num -1
        else:
            print("Task not available.")
    except ValueError:
        print("Task nummber is not valid.")

    return None

def add_task(tasks):
    task = input("Task: ")
    tasks.append({"title": task, "done": False})
    save_task(tasks)

def tasks_list(tasks):
    #first check whether there is an item
    if len(tasks) == 0:
        print("no available tasks")
    #then print available items
    for index, task in enumerate(tasks, 1):
        print(f"{index}. ", f"[{'X' if task["done"] else " "}] ", task["title"])

def task_done(tasks):
    task_index = pick_task(tasks, 'done')
    if task_index is not None:
        tasks[task_index]["done"] = True
        save_task(tasks)
        print("Your task is marked as done.")

def task_delete(tasks):
    task_index = pick_task(tasks, 'delete')
    if task_index is not None:
        print(f"Deleted: task with title: {tasks[task_index]["title"]}")
        tasks.pop(task_index)
        save_task(tasks)

tasks = load_tasks()
while(True):
    print("1. Add, 2. List, 3. Done, 4. Delete, 5. Quit")
    menu_key = input("> ")
    try:
        menu = int(menu_key)
        if menu == 5:
            break
        elif menu == 1:
            add_task(tasks)
        elif menu == 2:
            tasks_list(tasks)
        elif menu == 3:
            task_done(tasks)
        elif menu == 4:
            task_delete(tasks)
        else:
            print("<== Wrong menu value ==>")
    except ValueError:
        print("<== Please enter a valid number. ==>")
