# Todo

A tiny command-line to-do app (Python 3, no dependencies).

## Add a task

    python todo.py add "Buy milk"

Task names must be 1 to 100 characters (surrounding spaces are ignored).
Empty or too-long names are rejected with a friendly message and nothing is saved.
Tasks are stored in `tasks.json` in the current folder.

## List and delete tasks

    python todo.py list
    python todo.py delete 2

`delete` takes the task number shown by `list`. The task is marked deleted
(soft delete) and saved; it stays in `tasks.json` but no longer appears in
the list. Numbers are always positions among the tasks still shown.

## Tests

    python -m unittest
