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
        self.assertIsInstance(r["discount"], int)
        self.assertIsInstance(r["total"], int)

    def test_non_member_pays_full_price(self):
        r = checkout([("mug", 1)])
        self.assertEqual(r["discount"], 0)
        self.assertEqual(r["total"], 1695)

    def test_discount_rounds_to_whole_cents(self):
        with mock.patch.dict("shop.checkout.PRICES", {"odd": 1235, "low": 1234}):
            self.assertEqual(checkout([("odd", 1)], member=True)["discount"], 124)
            self.assertEqual(checkout([("low", 1)], member=True)["discount"], 123)


if __name__ == "__main__":
    unittest.main()
