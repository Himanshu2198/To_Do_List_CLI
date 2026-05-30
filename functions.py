import json
import os


FILENAME = "todos.json"

def load_todos(filepath=FILENAME):
    if os.path.exists(filepath):
        with open(filepath, "r") as f:
            data = json.load(f)
            return data if data is not None else []
    return []

def save_todos(todos, filepath=FILENAME):
    try:
        with open(filepath, "w") as f:
            json.dump(todos, f, indent=2)
    except FileNotFoundError:
        print("No Data file Exists")
        return

def show_todos(todos):
    if not todos:
        print("\n No tasks yet!\n")
        return
    print("\n Your Todos:")
    for i, todo in enumerate(todos, 1):
        status = "Done" if todo["done"] else "Not done yet"
        print(f"  {i}. {status} {todo['task']}")
    print()

def add_todo(todos, task):
    if not task or not task.strip():  # rejects empty strings and whitespace
        print("Task cannot be empty.")
        return
    
    todos.append({"task": task.strip(), "done": False})  # also strips whitespace from valid tasks
    save_todos(todos)
    print(f"Added: '{task}'")

def complete_todo(todos, index):
    if 1 <= index <= len(todos):
        todos[index - 1]["done"] = True
        save_todos(todos)
        print(f"Completed: '{todos[index - 1]['task']}'")
    else:
        print("Invalid task number.")

def delete_todo(todos, index):
    if 1 <= index <= len(todos):
        removed = todos.pop(index - 1)
        save_todos(todos)
        print(f"Deleted: '{removed['task']}'")
    else:
        print("Invalid task number.")