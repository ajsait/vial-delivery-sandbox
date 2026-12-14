import unittest
from unittest.mock import patch

from shop.checkout import PRICES
from shop.receipt import receipt


class ReceiptTest(unittest.TestCase):
    def test_member_receipt(self):
        self.assertIn("Member discount (15%): -1125", receipt([("tee", 3)], member=True))

    def test_member_receipt_below_discount_threshold(self):
        with patch.dict(PRICES, {"test-item": 1999}):
            result = receipt([("test-item", 1)], member=True)
        self.assertNotIn("Member discount", result)
        self.assertIn("Total: 2494", result)
