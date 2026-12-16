import unittest
from unittest import mock

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class MemberTest(unittest.TestCase):
    def test_member_discount_excludes_shipping(self):
        r = checkout([("mug", 1)], member=True)
        self.assertEqual(r["discount"], 120)
        self.assertEqual(r["total"], 1575)

    def test_amounts_are_integer_cents(self):
        r = checkout([("mug", 1)], member=True)
        self.assertIs(type(r["discount"]), int)
        self.assertIs(type(r["total"]), int)

    def test_discount_rounds_half_up_to_the_cent(self):
        with mock.patch.dict("shop.checkout.PRICES", {"odd": 1295, "low": 1294}):
            self.assertEqual(checkout([("odd", 1)], member=True)["discount"], 130)
            self.assertEqual(checkout([("low", 1)], member=True)["discount"], 129)

    def test_non_member_gets_no_discount(self):
        r = checkout([("mug", 1)])
        self.assertEqual(r["discount"], 0)
        self.assertEqual(r["total"], 1695)


if __name__ == "__main__":
    unittest.main()
