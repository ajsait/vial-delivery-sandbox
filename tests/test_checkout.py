import unittest
from unittest import mock

from shop.checkout import checkout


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

    def test_discount_applies_once_per_cart(self):
        result = checkout([("mug", 2), ("tee", 3), ("mug", 1)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], result["items"] + result["shipping"] - 300)

    def test_items_is_subtotal_before_discount(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 2)]),
            {"items": 6200, "shipping": 0, "discount": 300, "total": 5900},
        )

    def test_shipping_decided_on_items_before_discount(self):
        # items 5100 is over the free-shipping line; items - discount (4800) is not.
        with mock.patch.dict("shop.checkout.PRICES", {"mug": 2600, "tee": 2500}):
            result = checkout([("mug", 1), ("tee", 1)])
        self.assertEqual(result["items"], 5100)
        self.assertEqual(result["shipping"], 0)
        self.assertEqual(result["total"], 4800)

    def test_bundle_detected_when_cart_is_an_iterator(self):
        self.assertEqual(checkout(iter([("mug", 1), ("tee", 1)]))["total"], 3895)

    def test_zero_quantity_line_does_not_trigger_bundle(self):
        self.assertEqual(checkout([("mug", 1), ("tee", 0)])["discount"], 0)
        self.assertEqual(checkout([("mug", 0), ("tee", 1)])["discount"], 0)

    def test_carts_without_bundle_are_unchanged(self):
        cases = {
            (): {"items": 0, "shipping": 495, "discount": 0, "total": 495},
            (("mug", 2),): {"items": 2400, "shipping": 495, "discount": 0, "total": 2895},
            (("tee", 3),): {"items": 7500, "shipping": 0, "discount": 0, "total": 7500},
            (("poster", 1), ("tee", 1)): {"items": 3500, "shipping": 495, "discount": 0, "total": 3995},
        }
        for cart, expected in cases.items():
            with self.subTest(cart=cart):
                self.assertEqual(checkout(list(cart)), expected)


if __name__ == "__main__":
    unittest.main()
