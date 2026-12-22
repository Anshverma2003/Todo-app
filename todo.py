"""Tiny command-line to-do app (delete-a-task feature, with minimal storage)."""
import json
import sys

TASKS_FILE = "tasks.json"


def load_tasks(path=TASKS_FILE):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_tasks(tasks, path=TASKS_FILE):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(tasks, f)


def delete_task(tasks, number):
    """Remove the task with the 1-based `number`.

    Returns (removed_task, message). removed_task is None if the number is invalid.
    """
    try:
        n = int(number)
    except (TypeError, ValueError):
        return None, "Please enter a task number, like: delete 2"
    if n < 1 or n > len(tasks):
        return None, f"There is no task number {n}. Use 'list' to see the numbers."
    task = tasks.pop(n - 1)
    return task, f"Deleted task {n}: {task['name']}"


def main(argv):
    tasks = load_tasks()
    if len(argv) >= 1 and argv[0] == "list":
        for i, t in enumerate(tasks, 1):
            print(f"{i}. [{'x' if t.get('done') else ' '}] {t['name']}")
        return 0
    if len(argv) == 2 and argv[0] == "delete":
        removed, message = delete_task(tasks, argv[1])
        if removed is not None:
            save_tasks(tasks)
        print(message)
        return 0 if removed is not None else 1
    print("Usage: python todo.py list | delete <number>")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
