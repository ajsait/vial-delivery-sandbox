import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


if __name__ == "__main__":
    unittest.main()


class BulkTest(unittest.TestCase):
    def test_bulk_discount(self):
        self.assertEqual(checkout([("mug", 4)])["bulk_discount"], 480)

    def test_bulk_discount_starts_at_exactly_three(self):
        priced = checkout([("mug", 3)])
        self.assertEqual(priced["bulk_discount"], 360)
        self.assertEqual(priced["total"], 3735)

    def test_two_of_an_item_get_no_bulk_discount(self):
        self.assertEqual(checkout([("mug", 2)])["bulk_discount"], 0)

    def test_iterator_cart_is_priced_like_a_list(self):
        cart = [("mug", 3), ("tee", 1)]
        self.assertEqual(checkout(iter(cart)), checkout(cart))
