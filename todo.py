"""Tiny command-line to-do app. Currently supports: add a task."""
import json
import sys
from pathlib import Path

TASKS_FILE = Path("tasks.json")
MAX_NAME_LENGTH = 100


def validate_name(name):
    """Return an error message if the name is invalid, otherwise None."""
    name = name.strip()
    if not name:
        return "Task name cannot be empty. Please type a name."
    if len(name) > MAX_NAME_LENGTH:
        return f"Task name is too long ({len(name)} characters). Maximum is {MAX_NAME_LENGTH}."
    return None


def load_tasks(path=TASKS_FILE):
    if not path.exists():
        return []
    tasks = json.loads(path.read_text(encoding="utf-8"))
    for task in tasks:
        # Files saved before soft delete existed have no marker: not deleted.
        task["deleted"] = bool(task.get("deleted", False))
    return tasks


def save_tasks(tasks, path=TASKS_FILE):
    path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def add_task(name, path=TASKS_FILE):
    """Add a task. Returns (ok, message)."""
    error = validate_name(name)
    if error:
        return False, error
    tasks = load_tasks(path)
    tasks.append({"name": name.strip(), "done": False, "deleted": False})
    save_tasks(tasks, path)
    return True, f"Added task {len(visible_tasks(tasks))}: {name.strip()}"


def visible_tasks(tasks):
    """Tasks the user sees, in order. Numbers shown are positions in this list."""
    return [t for t in tasks if not t["deleted"]]


def list_tasks(path=TASKS_FILE):
    return [f"{i}. {t['name']}" for i, t in enumerate(visible_tasks(load_tasks(path)), 1)]


def delete_task(number, path=TASKS_FILE):
    """Soft-delete the task with the given number from the visible list.
    Returns (ok, message)."""
    tasks = load_tasks(path)
    visible = visible_tasks(tasks)
    try:
        number = int(str(number).strip())
    except ValueError:
        return False, "Please give the task number as a whole number."
    if not visible:
        return False, "There are no tasks to delete."
    if not 1 <= number <= len(visible):
        return False, f"No task number {number}. Choose 1 to {len(visible)}."
    task = visible[number - 1]
    task["deleted"] = True  # same dict object as in tasks; the record stays in the file
    save_tasks(tasks, path)
    return True, f"Deleted task {number}: {task['name']}"


def main(argv):
    if len(argv) >= 2 and argv[1] == "add":
        ok, message = add_task(" ".join(argv[2:]))
        print(message)
        return 0 if ok else 1
    if len(argv) >= 2 and argv[1] == "list":
        print("\n".join(list_tasks()) or "No tasks.")
        return 0
    if len(argv) == 3 and argv[1] == "delete":
        ok, message = delete_task(argv[2])
        print(message)
        return 0 if ok else 1
    print('Usage: python todo.py add "task name" | list | delete NUMBER')
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
