import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_cart_of_exactly_threshold_ships_free(self):
        # tee x2 = 5000 cents, the free-shipping threshold itself.
        self.assertEqual(checkout([("tee", 2)]), {"items": 5000, "shipping": 0, "total": 5000})

    def test_cart_just_below_threshold_pays_shipping(self):
        # tee + mug + poster = 4700 cents.
        self.assertEqual(checkout([("tee", 1), ("mug", 1), ("poster", 1)])["shipping"], 495)


if __name__ == "__main__":
    unittest.main()
