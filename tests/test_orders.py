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
        with open(self.path, encoding="utf-8") as orders:
            return orders.read()

    def test_saves_order_as_one_json_line(self):
        order = checkout([("mug", 1)])
        save_order(order, self.path)
        content = self.read()
        self.assertEqual(content.count("\n"), 1)
        self.assertTrue(content.endswith("\n"))
        self.assertEqual(json.loads(content), order)

    def test_appends_after_existing_orders(self):
        first, second = checkout([("mug", 1)]), checkout([("tee", 3)])
        save_order(first, self.path)
        before = self.read()
        save_order(second, self.path)
        after = self.read()
        self.assertTrue(after.startswith(before))
        self.assertEqual([json.loads(line) for line in after.splitlines()], [first, second])


if __name__ == "__main__":
    unittest.main()
