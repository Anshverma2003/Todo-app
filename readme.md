# Todo

Tiny command-line to-do app (Python 3, no dependencies). Tasks are saved in `tasks.json`.

    python todo.py add "Buy milk"
    python todo.py list
    python todo.py done 1

`done <number>` marks the task done; `list` then shows it as `[x]`.
An unknown or invalid number prints a friendly message and does not crash.
