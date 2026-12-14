import unittest
from unittest import mock

from shop.checkout import PRICES, checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class BundleDiscountTest(unittest.TestCase):
    def test_mug_and_tee_get_bundle_discount(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_single_pass_cart_gets_bundle_discount(self):
        self.assertEqual(
            checkout(iter([("mug", 1), ("tee", 1)])),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_discount_applies_once_per_cart(self):
        result = checkout([("mug", 2), ("tee", 3), ("mug", 1)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["items"], 3 * 1200 + 3 * 2500)
        self.assertEqual(result["total"], result["items"] + result["shipping"] - 300)

    def test_carts_without_bundle_are_unchanged(self):
        cases = {
            "mugs only": ([("mug", 2)], 2400, 495),
            "tees only": ([("tee", 3)], 7500, 0),
            "posters only": ([("poster", 1)], 1000, 495),
            "zero-quantity tee": ([("mug", 1), ("tee", 0)], 1200, 495),
            "zero-quantity mug": ([("mug", 0), ("tee", 1)], 2500, 495),
            "empty": ([], 0, 495),
        }
        for name, (cart, items, shipping) in cases.items():
            with self.subTest(name):
                self.assertEqual(
                    checkout(cart),
                    {"items": items, "shipping": shipping, "discount": 0,
                     "total": items + shipping},
                )

    def test_bundle_over_threshold_ships_free(self):
        self.assertEqual(
            checkout([("tee", 1), ("mug", 1), ("poster", 2)]),
            {"items": 5700, "shipping": 0, "discount": 300, "total": 5400},
        )

    def test_shipping_is_decided_on_items_before_discount(self):
        # With current prices no bundle cart lands in (5000, 5300], so raise
        # the mug price: items 5100 > 5000 ships free though items - 300 = 4800.
        with mock.patch.dict(PRICES, {"mug": 1300}):
            result = checkout([("mug", 2), ("tee", 1)])
        self.assertEqual(
            result, {"items": 5100, "shipping": 0, "discount": 300, "total": 4800}
        )


if __name__ == "__main__":
    unittest.main()
