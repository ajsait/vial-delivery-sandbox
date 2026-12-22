import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_cap_is_priced_at_1800_cents(self):
        self.assertEqual(
            checkout([("cap", 1)]),
            {"items": 1800, "shipping": 495, "total": 2295},
        )

    def test_cap_counts_towards_free_shipping(self):
        result = checkout([("cap", 2), ("tee", 1)])
        self.assertEqual(result["items"], 6100)
        self.assertEqual(result["shipping"], 0)


if __name__ == "__main__":
    unittest.main()
