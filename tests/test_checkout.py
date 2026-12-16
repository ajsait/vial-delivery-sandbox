import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_mug_and_tee_get_bundle_discount(self):
        cart = iter([("mug", 1), ("tee", 1)])
        self.assertEqual(
            checkout(cart),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_multiple_bundles_get_one_discount(self):
        cart = [("mug", 2), ("tee", 2)]
        self.assertEqual(
            checkout(cart),
            {"items": 7400, "shipping": 0, "discount": 300, "total": 7100},
        )

    def test_carts_without_a_bundle(self):
        cases = [
            ([], 0, 495),
            ([("mug", 1)], 1200, 1695),
            ([("tee", 1)], 2500, 2995),
            ([("mug", 1), ("tee", 0)], 1200, 1695),
            ([("tee", 1), ("mug", 0)], 2500, 2995),
            ([("mug", 1), ("mug", -1), ("tee", 1)], 2500, 2995),
        ]
        for cart, items, total in cases:
            with self.subTest(cart=cart):
                self.assertEqual(
                    checkout(cart),
                    {"items": items, "shipping": 495, "discount": 0, "total": total},
                )

    def test_shipping_uses_subtotal_before_discount(self):
        cart = [("mug", 3), ("tee", 1), ("poster", -1)]
        self.assertEqual(
            checkout(cart),
            {"items": 5100, "shipping": 0, "discount": 300, "total": 4800},
        )

    def test_subtotal_at_free_shipping_threshold_pays_shipping(self):
        cart = [("tee", 2)]
        self.assertEqual(
            checkout(cart),
            {"items": 5000, "shipping": 495, "discount": 0, "total": 5495},
        )


if __name__ == "__main__":
    unittest.main()
