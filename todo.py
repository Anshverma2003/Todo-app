"""Tiny command-line to-do app. Tasks are stored in tasks.json."""
import json
import os
import sys

DATA_FILE = os.environ.get("TODO_FILE", "tasks.json")


def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, encoding="utf-8") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)


def add_task(name):
    name = name.strip()
    if not 1 <= len(name) <= 100:
        return "Task name must be 1 to 100 characters."
    tasks = load_tasks()
    tasks.append({"name": name, "done": False})
    save_tasks(tasks)
    return f"Added task {len(tasks)}: {name}"


def list_tasks():
    tasks = load_tasks()
    if not tasks:
        return "No tasks yet."
    return "\n".join(
        f"{i}. [{'x' if t['done'] else ' '}] {t['name']}"
        for i, t in enumerate(tasks, 1)
    )


def complete_task(number):
    tasks = load_tasks()
    try:
        n = int(number)
    except (TypeError, ValueError):
        return f"'{number}' is not a task number."
    if not 1 <= n <= len(tasks):
        return f"There is no task number {n}. Use 'list' to see your tasks."
    tasks[n - 1]["done"] = True
    save_tasks(tasks)
    return f"Task {n} marked as done: {tasks[n - 1]['name']}"


def main(argv):
    if len(argv) >= 2 and argv[0] == "add":
        print(add_task(" ".join(argv[1:])))
    elif argv == ["list"]:
        print(list_tasks())
    elif len(argv) == 2 and argv[0] == "done":
        print(complete_task(argv[1]))
    else:
        print("Usage: python todo.py add <name> | list | done <number>")


if __name__ == "__main__":
    main(sys.argv[1:])
