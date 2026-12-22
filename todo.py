"""Tiny command-line to-do list. Currently supports: list."""
import json
import sys
from pathlib import Path

TASKS_FILE = Path("tasks.json")
EMPTY_MESSAGE = "No tasks yet. Enjoy your free time!"


def load_tasks(path=TASKS_FILE):
    """Return a list of {"name": str, "done": bool}; empty if no file."""
    path = Path(path)
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def format_tasks(tasks):
    """Numbered lines (from 1) with [x] for done and [ ] for not done."""
    if not tasks:
        return EMPTY_MESSAGE
    return "\n".join(
        f"{i}. [{'x' if t.get('done') else ' '}] {t['name']}"
        for i, t in enumerate(tasks, start=1)
    )


def main(argv):
    if argv[1:2] == ["list"]:
        print(format_tasks(load_tasks()))
        return 0
    print("Usage: python todo.py list")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
