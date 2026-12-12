import unittest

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
        r = checkout([("mug", 1), ("poster", 2)], member=True)
        for key in ("items", "shipping", "discount", "total"):
            self.assertIs(type(r[key]), int, key)

    def test_free_shipping_threshold_uses_pre_discount_items(self):
        # mug + 4 posters = 5200 items (over the 5000 threshold, ships free);
        # 10% off = 520, so the discounted 4680 would not qualify on its own.
        r = checkout([("mug", 1), ("poster", 4)], member=True)
        self.assertEqual((r["shipping"], r["discount"], r["total"]), (0, 520, 4680))

    def test_non_member_gets_no_discount(self):
        r = checkout([("mug", 1)])
        self.assertEqual((r["discount"], r["total"]), (0, 1695))


if __name__ == "__main__":
    unittest.main()
