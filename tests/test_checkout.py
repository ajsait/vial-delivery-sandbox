import unittest
from unittest import mock

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class MemberTest(unittest.TestCase):
    def test_member_discount(self):
        self.assertEqual(checkout([("tee", 3)], member=True)["discount"], 1125)
        self.assertEqual(checkout([("tee", 3)], member=True)["total"], 6375)
        self.assertEqual(checkout([("tee", 3)])["discount"], 0)

    def test_discount_applies_at_threshold(self):
        self.assertEqual(checkout([("poster", 2)], member=True)["discount"], 300)

    def test_member_below_threshold_pays_full_price(self):
        member = checkout([("mug", 1)], member=True)
        self.assertEqual(member["discount"], 0)
        self.assertEqual(member["total"], checkout([("mug", 1)])["total"])

    def test_discount_rounds_down_to_the_cent(self):
        with mock.patch.dict("shop.checkout.PRICES", {"odd": 2001, "near": 2004}):
            self.assertEqual(checkout([("odd", 1)], member=True)["discount"], 300)
            self.assertEqual(checkout([("near", 1)], member=True)["discount"], 300)

    def test_member_just_below_threshold_pays_full_price(self):
        with mock.patch.dict("shop.checkout.PRICES", {"odd": 1999}):
            member = checkout([("odd", 1)], member=True)
            self.assertEqual(member["discount"], 0)
            self.assertEqual(member["total"], checkout([("odd", 1)])["total"])


if __name__ == "__main__":
    unittest.main()
