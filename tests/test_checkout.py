import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_non_member_response_unchanged(self):
        self.assertEqual(
            checkout([("mug", 1)]), {"items": 1200, "shipping": 495, "total": 1695}
        )


class MemberTest(unittest.TestCase):
    def test_member_discount_excludes_shipping(self):
        r = checkout([("mug", 1)], member=True)
        self.assertEqual(r, {"items": 1200, "shipping": 495, "discount": 120, "total": 1575})

    def test_member_amounts_are_integer_cents(self):
        r = checkout([("tee", 3), ("poster", 1)], member=True)
        for key in ("items", "shipping", "discount", "total"):
            self.assertIs(type(r[key]), int, key)
        self.assertEqual(r["discount"], 850)
        self.assertEqual(r["total"], 7650)


if __name__ == "__main__":
    unittest.main()
