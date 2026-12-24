import unittest
from unittest import mock

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class BundleDiscountTest(unittest.TestCase):
    def test_mug_and_tee_get_discount(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_discount_applies_once_per_cart(self):
        result = checkout([("mug", 3), ("tee", 2), ("mug", 1)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["items"], 9800)
        self.assertEqual(result["total"], 9800 + 0 - 300)

    def test_shipping_decided_on_items_before_discount(self):
        # With current prices no bundle cart has items in (5000, 5300], so
        # lower the threshold: items 3700 is above it, 3700 - 300 is not.
        with mock.patch("shop.checkout.FREE_SHIPPING_FROM", 3500):
            result = checkout([("mug", 1), ("tee", 1)])
        self.assertEqual(
            result, {"items": 3700, "shipping": 0, "discount": 300, "total": 3400}
        )

    def test_large_bundle_cart_ships_free(self):
        self.assertEqual(
            checkout([("mug", 2), ("tee", 1), ("poster", 1)]),
            {"items": 5900, "shipping": 0, "discount": 300, "total": 5600},
        )

    def test_cart_may_be_a_one_shot_iterable(self):
        self.assertEqual(
            checkout(iter([("mug", 1), ("tee", 1)])),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_carts_without_bundle_have_zero_discount(self):
        cases = {
            "mugs only": ([("mug", 2)], 2400, 495),
            "tees only": ([("tee", 3)], 7500, 0),
            "tee with zero mugs": ([("tee", 1), ("mug", 0)], 2500, 495),
            "mug with zero tees": ([("mug", 1), ("tee", 0)], 1200, 495),
            "posters only": ([("poster", 1)], 1000, 495),
            "empty": ([], 0, 495),
        }
        for name, (cart, items, shipping) in cases.items():
            with self.subTest(name):
                self.assertEqual(
                    checkout(cart),
                    {"items": items, "shipping": shipping, "discount": 0,
                     "total": items + shipping},
                )


if __name__ == "__main__":
    unittest.main()
