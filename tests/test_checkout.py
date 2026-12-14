import unittest
from unittest import mock

from shop import checkout as checkout_module
from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class BundleDiscountTest(unittest.TestCase):
    def test_mug_and_tee_get_300_off(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_discount_applies_once_per_cart(self):
        self.assertEqual(checkout([("mug", 2), ("tee", 3)])["discount"], 300)
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1), ("mug", 1)])["discount"], 300
        )

    def test_zero_quantity_does_not_count(self):
        self.assertEqual(checkout([("mug", 1), ("tee", 0)])["discount"], 0)
        self.assertEqual(checkout([("mug", 0), ("tee", 1)])["discount"], 0)

    def test_shipping_decided_on_items_before_discount(self):
        result = checkout([("mug", 1), ("tee", 1), ("poster", 2)])
        self.assertEqual(
            result, {"items": 5700, "shipping": 0, "discount": 300, "total": 5400}
        )

    def test_discount_does_not_remove_free_shipping(self):
        # Current prices cannot put a bundle cart in (5000, 5300], so patch one.
        with mock.patch.dict(checkout_module.PRICES, {"poster": 1400}):
            result = checkout([("mug", 1), ("tee", 1), ("poster", 1)])
        self.assertEqual(
            result, {"items": 5100, "shipping": 0, "discount": 300, "total": 4800}
        )

    def test_bundle_below_free_shipping_still_pays_shipping(self):
        result = checkout([("mug", 1), ("tee", 1), ("poster", 1)])
        self.assertEqual(
            result, {"items": 4700, "shipping": 495, "discount": 300, "total": 4895}
        )

    def test_one_shot_iterable_cart_gets_discount(self):
        result = checkout(iter([("mug", 1), ("tee", 1)]))
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 3895)

    def test_carts_without_bundle_get_zero_discount(self):
        self.assertEqual(
            checkout([("mug", 1)]),
            {"items": 1200, "shipping": 495, "discount": 0, "total": 1695},
        )
        self.assertEqual(
            checkout([("tee", 3)]),
            {"items": 7500, "shipping": 0, "discount": 0, "total": 7500},
        )
        self.assertEqual(
            checkout([("poster", 2)]),
            {"items": 2000, "shipping": 495, "discount": 0, "total": 2495},
        )


if __name__ == "__main__":
    unittest.main()
