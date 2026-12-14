import unittest
from unittest.mock import patch

from shop.checkout import PRICES, checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class MemberTest(unittest.TestCase):
    def test_member_discount(self):
        result = checkout([("tee", 3)], member=True)
        self.assertEqual(result["discount"], 1125)
        self.assertEqual(result["total"], 6375)

    def test_non_member_pays_full_price(self):
        result = checkout([("tee", 3)])
        self.assertEqual(result["discount"], 0)
        self.assertEqual(result["total"], 7500)

    def test_member_discount_at_minimum_subtotal(self):
        result = checkout([("poster", 2)], member=True)
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["shipping"], 495)
        self.assertEqual(result["total"], 2195)

    def test_member_pays_full_price_below_minimum_subtotal(self):
        with patch.dict(PRICES, {"poster": 1999}):
            result = checkout([("poster", 1)], member=True)
        self.assertEqual(result["discount"], 0)
        self.assertEqual(result["total"], 2494)

    def test_member_discount_rounds_down(self):
        with patch.dict(PRICES, {"poster": 2005}):
            result = checkout([("poster", 1)], member=True)
        self.assertEqual(result["discount"], 300)


if __name__ == "__main__":
    unittest.main()
