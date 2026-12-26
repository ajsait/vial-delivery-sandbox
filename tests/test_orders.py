import json
import tempfile
import unittest
from pathlib import Path

from shop.checkout import checkout
from shop.orders import save_order


class SaveOrderTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "orders.jsonl"

    def test_writes_order_as_one_json_line(self):
        order = checkout([("mug", 1)])
        save_order(order, self.path)
        text = self.path.read_text(encoding="utf-8")
        self.assertEqual(text.count("\n"), 1)
        self.assertTrue(text.endswith("\n"))
        self.assertEqual(json.loads(text), order)

    def test_appends_after_earlier_orders(self):
        orders = [checkout([("mug", 1)]), checkout([("tee", 3)])]
        save_order(orders[0], self.path)
        first = self.path.read_text(encoding="utf-8")
        save_order(orders[1], self.path)
        text = self.path.read_text(encoding="utf-8")
        self.assertTrue(text.startswith(first))
        self.assertEqual([json.loads(line) for line in text.splitlines()], orders)

    def test_starts_a_new_line_after_an_unfinished_one(self):
        order = checkout([("tee", 3)])
        for earlier in (json.dumps(checkout([("mug", 1)])), '{"items": 12'):
            with self.subTest(earlier=earlier):
                self.path.write_text(earlier, encoding="utf-8")
                save_order(order, self.path)
                lines = self.path.read_text(encoding="utf-8").splitlines()
                self.assertEqual(lines[0], earlier)
                self.assertEqual([json.loads(line) for line in lines[1:]], [order])


if __name__ == "__main__":
    unittest.main()
