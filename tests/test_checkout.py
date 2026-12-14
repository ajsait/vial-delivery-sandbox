import unittest
from unittest import mock

from shop.checkout import PRICES, checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class MemberTest(unittest.TestCase):
    def test_member_gets_15_percent_off_products(self):
        r = checkout([("tee", 3)], member=True)
        self.assertEqual((r["discount"], r["total"]), (1125, 6375))

    def test_member_discount_applies_at_threshold(self):
        r = checkout([("poster", 2)], member=True)
        self.assertEqual((r["discount"], r["total"]), (300, 2195))

    def test_member_below_threshold_pays_full_price(self):
        r = checkout([("mug", 1)], member=True)
        self.assertEqual((r["discount"], r["total"]), (0, 1695))

    def test_member_discount_rounds_down_to_the_cent(self):
        with mock.patch.dict(PRICES, {"odd": 2201}):
            self.assertEqual(checkout([("odd", 1)], member=True)["discount"], 330)

    def test_member_discount_floors_rather_than_rounds(self):
        with mock.patch.dict(PRICES, {"odd": 2204}):
            self.assertEqual(checkout([("odd", 1)], member=True)["discount"], 330)

    def test_threshold_counts_products_not_shipping(self):
        with mock.patch.dict(PRICES, {"odd": 1999}):
            self.assertEqual(checkout([("odd", 1)], member=True)["discount"], 0)

    def test_non_member_gets_no_discount(self):
        self.assertEqual(checkout([("tee", 3)])["discount"], 0)


if __name__ == "__main__":
    unittest.main()
