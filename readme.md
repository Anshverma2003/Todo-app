# Todo

Small command-line to-do app (Python 3, no dependencies).

## Run

    python todo.py list
    python todo.py delete <number>

Tasks are kept in `tasks.json` in the current folder. Deleting a number that
does not exist prints a friendly message and changes nothing.

## Test

    python -m unittest
