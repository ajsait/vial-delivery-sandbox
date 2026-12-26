import json
import os
import tempfile
import unittest

from shop.checkout import checkout
from shop.orders import save_order


class SaveOrderTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = os.path.join(folder.name, "orders.jsonl")

    def read(self):
        with open(self.path, encoding="utf-8") as f:
            return f.read()

    def test_writes_order_as_one_json_line(self):
        order = checkout([("mug", 1)])
        save_order(order, self.path)
        text = self.read()
        self.assertTrue(text.endswith("\n"))
        self.assertEqual(text.count("\n"), 1)
        self.assertEqual(json.loads(text), order)

    def test_appends_after_existing_orders(self):
        first, second = checkout([("mug", 1)]), checkout([("tee", 3)])
        save_order(first, self.path)
        before = self.read()
        save_order(second, self.path)
        after = self.read()
        self.assertTrue(after.startswith(before))
        self.assertEqual([json.loads(l) for l in after.splitlines()], [first, second])

    def test_starts_a_new_line_after_an_unterminated_one(self):
        first, second = checkout([("mug", 1)]), checkout([("tee", 3)])
        with open(self.path, "w", encoding="utf-8") as f:
            f.write(json.dumps(first))
        save_order(second, self.path)
        lines = self.read().splitlines()
        self.assertEqual(lines, [json.dumps(first), json.dumps(second)])


if __name__ == "__main__":
    unittest.main()
