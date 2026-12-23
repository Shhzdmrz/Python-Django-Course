import json
import os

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
    # if ttasks dont have any item then return not tasks available
    if(len(tasks) == 0):
        print("No task available.")
    for i, t in enumerate(tasks, 1):
        print(f"{i}.", f"[{'X' if t['done'] else ' '}]", t['title'])

def add_task(tasks):
    title = input("Task: ").strip()
    if title:
        tasks.append({"title": title, "done": False})
        save_tasks(tasks)

def pick_task(tasks, op):
    task_number = input(f"Task number to {op}: ")
    try:
        n = int(task_number)
        if 1 <= n <= len(tasks):
            return n - 1
        else:
            print("No task found!")
    except ValueError:
        print("Invalid task number")

    return None

def task_done(tasks):
    i = pick_task(tasks, "done")
    if i is not None:
        tasks[i]["done"] = True
        save_tasks(tasks)
    
def delete_task(tasks):
    i = pick_task(tasks, "delete")
    if i is not None:
        print(f"Deleted task: {tasks[i]["title"]}")
        tasks.pop(i)
        save_tasks(tasks)

def task_manager():
    tasks = load_tasks()
    menu_item: int = 0
    while(menu_item != 5):
        print("1. Add, 2. List, 3. Done, 4. Delete, 5. Quit")
        user_selection = input("> ")
        try:
            menu_item = int(user_selection)
            if menu_item == 1:
                add_task(tasks)
            elif menu_item == 2:
                list_tasks(tasks)
            elif menu_item == 3:
                task_done(tasks)
            elif menu_item == 4:
                delete_task(tasks)
            elif menu_item != 5:
                print("<-- Wrong selection -->")
        except ValueError:
            print("<-- Please enter valid number as mentioned below. -->")
        except Exception as e:
            print("An error occcured!", e)

task_manager()
