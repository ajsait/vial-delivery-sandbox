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

    def test_member_amounts_are_integer_cents(self):
        r = checkout([("mug", 1)], member=True)
        for key in ("items", "shipping", "discount", "total"):
            self.assertIs(type(r[key]), int, key)

    def test_member_discount_rounds_to_whole_cents(self):
        with mock.patch.dict("shop.checkout.PRICES", {"odd": 1234, "half": 1235}):
            self.assertEqual(checkout([("odd", 1)], member=True)["discount"], 123)
            self.assertEqual(checkout([("half", 1)], member=True)["discount"], 124)
            self.assertEqual(checkout([("odd", 1)], member=True)["total"], 1234 + 495 - 123)

    def test_non_member_result_is_unchanged(self):
        self.assertEqual(checkout([("mug", 1)]), {"items": 1200, "shipping": 495, "total": 1695})

    def test_free_shipping_uses_undiscounted_items(self):
        r = checkout([("mug", 1), ("poster", 4)], member=True)
        self.assertEqual(r, {"items": 5200, "shipping": 0, "discount": 520, "total": 4680})


if __name__ == "__main__":
    unittest.main()
