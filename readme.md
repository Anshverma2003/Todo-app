# Todo

A tiny command-line to-do app (Python 3, no dependencies).
Tasks are stored in `tasks.json` in the current folder, e.g. `[{"name": "Milk", "done": false}]`.

## Add a task

    python todo.py add "Buy milk"

Task names must be 1 to 100 characters (surrounding spaces are ignored).
Empty or too-long names are rejected with a friendly message and nothing is saved.

## List tasks

    python todo.py list

Output, one task per line, numbered from 1, `[x]` = done, `[ ]` = not done:

    1. [ ] Milk
    2. [x] Bread

With no tasks, a friendly message is shown.

## Tests

    python -m unittest
