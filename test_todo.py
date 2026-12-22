import tempfile
import unittest
from pathlib import Path

import todo


class AddTaskTest(unittest.TestCase):
    def setUp(self):
        self.path = Path(tempfile.mkdtemp()) / "tasks.json"

    def test_valid_name_added(self):
        ok, _ = todo.add_task("Buy milk", self.path)
        self.assertTrue(ok)
        self.assertEqual(todo.load_tasks(self.path), [{"name": "Buy milk", "done": False}])

    def test_boundaries(self):
        self.assertTrue(todo.add_task("a", self.path)[0])
        self.assertTrue(todo.add_task("a" * 100, self.path)[0])
        self.assertFalse(todo.add_task("a" * 101, self.path)[0])

    def test_empty_rejected(self):
        for name in ("", "   "):
            ok, msg = todo.add_task(name, self.path)
            self.assertFalse(ok)
            self.assertIn("empty", msg)
        self.assertEqual(todo.load_tasks(self.path), [])

    def test_too_long_rejected(self):
        ok, msg = todo.add_task("a" * 101, self.path)
        self.assertFalse(ok)
        self.assertIn("too long", msg)


if __name__ == "__main__":
    unittest.main()
