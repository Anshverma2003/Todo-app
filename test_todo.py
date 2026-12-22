import unittest

from todo import delete_task


def sample():
    return [{"name": "a", "done": False}, {"name": "b", "done": True}]


class DeleteTaskTests(unittest.TestCase):
    def test_removes_chosen_task(self):
        tasks = sample()
        removed, _ = delete_task(tasks, "1")
        self.assertEqual(removed["name"], "a")
        self.assertEqual([t["name"] for t in tasks], ["b"])

    def test_missing_number_is_friendly(self):
        for bad in ("0", "3", "-1", "abc", "", None):
            tasks = sample()
            removed, msg = delete_task(tasks, bad)
            self.assertIsNone(removed)
            self.assertTrue(msg)
            self.assertEqual(len(tasks), 2)


if __name__ == "__main__":
    unittest.main()
