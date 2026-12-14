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
        result = checkout([("mug", 3), ("tee", 2), ("mug", 1)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], result["items"] + result["shipping"] - 300)

    def test_shipping_is_decided_on_items_before_discount(self):
        with mock.patch.dict("shop.checkout.PRICES", {"poster": 1500}):
            result = checkout([("mug", 1), ("tee", 1), ("poster", 1)])
        self.assertEqual(
            result, {"items": 5200, "shipping": 0, "discount": 300, "total": 4900}
        )

    def test_cart_may_be_a_one_shot_iterator(self):
        result = checkout(line for line in [("mug", 1), ("tee", 1)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 3895)

    def test_zero_quantity_line_does_not_qualify(self):
        for cart in ([("mug", 1), ("tee", 0)], [("mug", 0), ("tee", 2)]):
            with self.subTest(cart=cart):
                self.assertEqual(checkout(cart)["discount"], 0)

    def test_carts_without_bundle_are_unchanged(self):
        cases = {
            (("mug", 1),): {"items": 1200, "shipping": 495, "total": 1695},
            (("tee", 3),): {"items": 7500, "shipping": 0, "total": 7500},
            (("poster", 2),): {"items": 2000, "shipping": 495, "total": 2495},
            (("poster", 2), ("mug", 2)): {"items": 4400, "shipping": 495, "total": 4895},
            (): {"items": 0, "shipping": 495, "total": 495},
        }
        for cart, expected in cases.items():
            with self.subTest(cart=cart):
                self.assertEqual(checkout(list(cart)), {**expected, "discount": 0})


if __name__ == "__main__":
    unittest.main()
