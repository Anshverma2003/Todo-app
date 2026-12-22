import unittest

from todo import EMPTY_MESSAGE, format_tasks


class FormatTasksTest(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(format_tasks([]), EMPTY_MESSAGE)

    def test_numbers_and_marks(self):
        tasks = [{"name": "Milk", "done": False}, {"name": "Bread", "done": True}]
        self.assertEqual(format_tasks(tasks), "1. [ ] Milk\n2. [x] Bread")


if __name__ == "__main__":
    unittest.main()
