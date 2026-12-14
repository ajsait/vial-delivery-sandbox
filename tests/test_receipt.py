import unittest

from shop.receipt import receipt


class ReceiptTest(unittest.TestCase):
    def test_member_receipt(self):
        lines = receipt([("tee", 3)], member=True).splitlines()
        self.assertIn("Member discount (15%): -1125", lines)
        self.assertIn("Total: 6375", lines)

    def test_member_receipt_below_minimum_reports_full_price(self):
        lines = receipt([("mug", 1)], member=True).splitlines()
        self.assertIn("Member discount (15%): -0", lines)
        self.assertIn("Total: 1695", lines)
