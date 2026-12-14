import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_bundle_discount_with_paid_shipping(self):
        cart = iter([("mug", 1), ("tee", 1)])

        self.assertEqual(
            checkout(cart),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_bundle_discount_applies_once_with_free_shipping(self):
        cart = [("tee", 2), ("mug", 2), ("tee", 1), ("mug", 1)]

        self.assertEqual(
            checkout(cart),
            {"items": 11100, "shipping": 0, "discount": 300, "total": 10800},
        )

    def test_free_shipping_uses_subtotal_before_discount(self):
        cart = [("mug", 3), ("tee", 1), ("poster", -1)]

        self.assertEqual(
            checkout(cart),
            {"items": 5100, "shipping": 0, "discount": 300, "total": 4800},
        )

    def test_carts_without_a_qualifying_bundle(self):
        cases = [
            ([], 0),
            ([("tee", 2)], 5000),
            ([("mug", 1), ("poster", 1)], 2200),
            ([("mug", 0), ("tee", 1)], 2500),
            ([("mug", 2), ("tee", -1)], -100),
        ]
        for cart, items in cases:
            with self.subTest(cart=cart):
                self.assertEqual(
                    checkout(cart),
                    {
                        "items": items,
                        "shipping": 495,
                        "discount": 0,
                        "total": items + 495,
                    },
                )


if __name__ == "__main__":
    unittest.main()
