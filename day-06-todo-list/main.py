import json
import os

# Save the file next to main.py, wherever you run it from
FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "todos.json")

def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=2)

def show_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return
    for number, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        print(f"{number}. [{mark}] {task['title']}")

def get_task_index(tasks):
    try:
        number = int(input("Task number: "))
    except ValueError:
        print("Please enter a number.")
        return None
    if 1 <= number <= len(tasks):
        return number - 1
    print("No task with that number.")
    return None

tasks = load_tasks()

while True:
    print("\n1) Show  2) Add  3) Complete  4) Delete  5) Quit")
    choice = input("Choose: ").strip()

    if choice == "1":
        show_tasks(tasks)

    elif choice == "2":
        title = input("New task: ").strip()
        if title:
            tasks.append({"title": title, "done": False})
            save_tasks(tasks)
            print("Added!")
        else:
            print("Task can't be empty.")

    elif choice == "3":
        show_tasks(tasks)
        index = get_task_index(tasks)
        if index is not None:
            tasks[index]["done"] = True
            save_tasks(tasks)
            print("Marked as done!")

    elif choice == "4":
        show_tasks(tasks)
        index = get_task_index(tasks)
        if index is not None:
            removed = tasks.pop(index)
            save_tasks(tasks)
            print(f"Deleted '{removed['title']}'.")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Please choose 1-5.")