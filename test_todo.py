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
        self.assertEqual(todo.load_tasks(self.path), [{"name": "Buy milk", "done": False, "deleted": False}])

    def test_old_file_without_deleted_loads_as_not_deleted(self):
        self.path.write_text('[{"name": "Old", "done": true}]', encoding="utf-8")
        self.assertEqual(todo.load_tasks(self.path),
                         [{"name": "Old", "done": True, "deleted": False}])

    def test_deleted_marker_persists(self):
        todo.add_task("Gone", self.path)
        tasks = todo.load_tasks(self.path)
        tasks[0]["deleted"] = True
        todo.save_tasks(tasks, self.path)
        self.assertTrue(todo.load_tasks(self.path)[0]["deleted"])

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
