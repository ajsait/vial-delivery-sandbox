import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_cart_at_exactly_5000_cents_ships_free(self):
        # Bug report: free shipping applies from 5000 cents inclusive.
        result = checkout([("tee", 2)])  # 2 x 2500 = 5000
        self.assertEqual(result["items"], 5000)
        self.assertEqual(result["shipping"], 0)
        self.assertEqual(result["total"], 5000)

    def test_cart_just_below_5000_cents_pays_shipping(self):
        result = checkout([("tee", 1), ("mug", 2)])  # 2500 + 2400 = 4900
        self.assertEqual(result["shipping"], 495)
        self.assertEqual(result["total"], 5395)


if __name__ == "__main__":
    unittest.main()


class CoAuthorTest(unittest.TestCase):
    def test_tee_price(self):
        self.assertEqual(checkout([("tee", 1)])["items"], 2600)
