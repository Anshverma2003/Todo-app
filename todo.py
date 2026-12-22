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
    return True, f"Added task {len(tasks)}: {name.strip()}"


def main(argv):
    if len(argv) >= 2 and argv[1] == "add":
        ok, message = add_task(" ".join(argv[2:]))
        print(message)
        return 0 if ok else 1
    print('Usage: python todo.py add "task name"')
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
