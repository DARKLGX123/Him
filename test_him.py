import tempfile
import unittest
from pathlib import Path

import him


class HimTaskTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.path = Path(self.temp_dir.name) / "tasks.json"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_list_complete_and_remove(self):
        first = him.add_task("Read chapter 4", self.path)
        second = him.add_task("Practice questions", self.path)

        self.assertEqual(first["id"], 1)
        self.assertEqual(second["id"], 2)
        self.assertEqual(len(him.load_tasks(self.path)), 2)

        completed = him.complete_task(1, self.path)
        self.assertTrue(completed["done"])

        removed = him.remove_task(2, self.path)
        self.assertEqual(removed["title"], "Practice questions")
        self.assertEqual(len(him.load_tasks(self.path)), 1)

    def test_empty_title_is_rejected(self):
        with self.assertRaises(ValueError):
            him.add_task("   ", self.path)


if __name__ == "__main__":
    unittest.main()
