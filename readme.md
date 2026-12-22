# Todo

A tiny command-line to-do app (Python 3, no dependencies).

## Add a task

    python todo.py add "Buy milk"

Task names must be 1 to 100 characters (surrounding spaces are ignored).
Empty or too-long names are rejected with a friendly message and nothing is saved.
Tasks are stored in `tasks.json` in the current folder.

## Tests

    python -m unittest
