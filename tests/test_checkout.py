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
        self.assertEqual(checkout([("tee", 3)])["discount"], 0)

    def test_member_qualifies_at_minimum_product_subtotal(self):
        result = checkout([("poster", 2)], member=True)
        self.assertEqual(
            result, {"items": 2000, "shipping": 495, "discount": 300, "total": 2195}
        )

    def test_shipping_does_not_help_member_reach_minimum(self):
        with patch.dict(PRICES, {"poster": 1999}):
            result = checkout([("poster", 1)], member=True)
        self.assertEqual(
            result, {"items": 1999, "shipping": 495, "discount": 0, "total": 2494}
        )

    def test_member_discount_rounds_down(self):
        with patch.dict(PRICES, {"poster": 2019}):
            result = checkout([("poster", 1)], member=True)
        self.assertEqual(result["discount"], 302)


if __name__ == "__main__":
    unittest.main()
