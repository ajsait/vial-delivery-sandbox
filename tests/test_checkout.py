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
        self.assertEqual(result["total"], result["items"] + result["shipping"] - 300)

    def test_bundle_over_threshold_ships_free(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1), ("poster", 2)]),
            {"items": 5700, "shipping": 0, "discount": 300, "total": 5400},
        )

    def test_shipping_decided_on_pre_discount_items(self):
        # No real cart lands in (5000, 5300], so move the threshold: items 3700
        # is above it, items - discount (3400) is not; shipping must stay free.
        with mock.patch("shop.checkout.FREE_SHIPPING_FROM", 3500):
            result = checkout([("mug", 1), ("tee", 1)])
        self.assertEqual(
            result,
            {"items": 3700, "shipping": 0, "discount": 300, "total": 3400},
        )

    def test_no_discount_without_both_skus(self):
        for cart in (
            [("mug", 2)],
            [("tee", 1)],
            [("poster", 1)],
            [("mug", 1), ("poster", 1)],
            [],
        ):
            with self.subTest(cart=cart):
                result = checkout(cart)
                self.assertEqual(result["discount"], 0)
                self.assertEqual(result["total"], result["items"] + result["shipping"])

    def test_zero_quantity_line_does_not_count(self):
        for cart in ([("mug", 1), ("tee", 0)], [("mug", 0), ("tee", 1)]):
            with self.subTest(cart=cart):
                self.assertEqual(checkout(cart)["discount"], 0)

    def test_one_shot_iterable_cart_gets_discount(self):
        self.assertEqual(
            checkout(iter([("mug", 1), ("tee", 1)])),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_reused_mutable_pair_priced_as_yielded(self):
        def lines():
            line = ["mug", 1]
            yield line
            line[0] = "tee"
            yield line

        self.assertEqual(
            checkout(lines()),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_non_bundle_cart_unchanged(self):
        self.assertEqual(
            checkout([("mug", 1)]),
            {"items": 1200, "shipping": 495, "discount": 0, "total": 1695},
        )


if __name__ == "__main__":
    unittest.main()
