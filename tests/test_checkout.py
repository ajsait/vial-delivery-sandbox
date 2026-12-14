import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_bundle_discount_is_applied_once(self):
        cases = [
            ([("mug", 1), ("tee", 1)], 3700, 495, 3895),
            ([("mug", 1), ("tee", 2)], 6200, 0, 5900),
            ([("tee", 2), ("mug", 2), ("mug", 1)], 8600, 0, 8300),
        ]
        for cart, items, shipping, total in cases:
            with self.subTest(cart=cart):
                self.assertEqual(
                    checkout(iter(cart)),
                    {"items": items, "shipping": shipping, "discount": 300, "total": total},
                )

    def test_cart_without_bundle_has_zero_discount(self):
        cases = [
            ([], 0),
            ([("tee", 1), ("poster", 1)], 3500),
            ([("mug", 1), ("poster", 1)], 2200),
            ([("mug", 0), ("tee", 1)], 2500),
            ([("mug", 1), ("tee", 0)], 1200),
        ]
        for cart, items in cases:
            with self.subTest(cart=cart):
                self.assertEqual(
                    checkout(cart),
                    {"items": items, "shipping": 495, "discount": 0, "total": items + 495},
                )

    def test_shipping_threshold_uses_items_before_discount(self):
        self.assertEqual(
            checkout([("tee", 2)]),
            {"items": 5000, "shipping": 495, "discount": 0, "total": 5495},
        )
        # The existing cart format accepts signed quantities. This cart's
        # subtotal crosses the free-shipping threshold when discounted.
        self.assertEqual(
            checkout([("mug", 3), ("tee", 1), ("poster", -1)]),
            {"items": 5100, "shipping": 0, "discount": 300, "total": 4800},
        )


if __name__ == "__main__":
    unittest.main()
