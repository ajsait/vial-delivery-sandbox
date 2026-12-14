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
        priced = checkout([("tee", 3)], member=True)
        self.assertEqual(priced["discount"], 1125)
        self.assertEqual(priced["total"], 6375)

    def test_non_member_pays_full_price_for_qualifying_cart(self):
        priced = checkout([("tee", 3)])
        self.assertEqual(priced["discount"], 0)
        self.assertEqual(priced["total"], 7500)

    def test_shipping_does_not_count_toward_member_minimum(self):
        with patch.dict(PRICES, {"test-product": 1999}):
            priced = checkout([("test-product", 1)], member=True)
        self.assertEqual(priced["discount"], 0)
        self.assertEqual(priced["total"], 2494)

    def test_member_discount_applies_at_minimum_to_products_only(self):
        priced = checkout([("poster", 2)], member=True)
        self.assertEqual(priced["discount"], 300)
        self.assertEqual(priced["shipping"], 495)
        self.assertEqual(priced["total"], 2195)

    def test_member_discount_rounds_down(self):
        with patch.dict(PRICES, {"test-product": 2010}):
            priced = checkout([("test-product", 1)], member=True)
        self.assertEqual(priced["discount"], 301)


if __name__ == "__main__":
    unittest.main()
