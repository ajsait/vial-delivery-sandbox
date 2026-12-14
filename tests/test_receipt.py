import unittest

from shop.receipt import receipt


class ReceiptTest(unittest.TestCase):
    def test_member_receipt_shows_15_percent(self):
        self.assertIn("Member discount (15%): -1125", receipt([("tee", 3)], member=True))

    def test_member_below_threshold_has_no_discount_line(self):
        self.assertNotIn("Member discount", receipt([("mug", 1)], member=True))

    def test_non_member_has_no_discount_line(self):
        self.assertNotIn("Member discount", receipt([("tee", 3)]))


if __name__ == "__main__":
    unittest.main()
