import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_non_member_response_is_unchanged(self):
        self.assertEqual(
            checkout([("mug", 1)]),
            {"items": 1200, "shipping": 495, "total": 1695},
        )


class MemberTest(unittest.TestCase):
    def test_member_discount_excludes_shipping(self):
        # mug 1200 -> 10% = 120 off items; shipping 495 is not discounted.
        r = checkout([("mug", 1)], member=True)
        self.assertEqual(r["discount"], 120)
        self.assertEqual(r["shipping"], 495)
        self.assertEqual(r["total"], 1575)

    def test_member_amounts_are_integer_cents(self):
        # 3 mugs = 3600; 10% = 360 (a float multiply gives 360.00000000000006).
        r = checkout([("mug", 3)], member=True)
        self.assertEqual(r["discount"], 360)
        self.assertEqual(r["total"], 3600 + 495 - 360)
        for key in ("items", "shipping", "discount", "total"):
            self.assertIs(type(r[key]), int, key)

    def test_member_discount_with_free_shipping(self):
        # tee + 3 mugs = 6100 > 5000 ships free; 10% = 610.
        r = checkout([("tee", 1), ("mug", 3)], member=True)
        self.assertEqual(r["shipping"], 0)
        self.assertEqual(r["discount"], 610)
        self.assertEqual(r["total"], 5490)


if __name__ == "__main__":
    unittest.main()
