# Todo

A tiny command-line to-do list (Python 3, no dependencies).

## List tasks

    python todo.py list

Output, one task per line, numbered from 1, `[x]` = done, `[ ]` = not done:

    1. [ ] Milk
    2. [x] Bread

With no tasks, a friendly message is shown. Tasks are read from `tasks.json`
in the current folder, e.g. `[{"name": "Milk", "done": false}]`.

## Tests

    python -m unittest
