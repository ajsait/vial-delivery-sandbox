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

    def test_bulk_discount_applies_to_a_one_shot_iterator(self):
        self.assertEqual(checkout(iter([("mug", 3)])), checkout([("mug", 3)]))

    def test_each_line_is_priced_as_it_is_yielded(self):
        def cart():
            row = ["mug", 3]
            yield row
            row[1] = 2
            yield row

        priced = checkout(cart())
        self.assertEqual(priced["bulk_discount"], 360)
        self.assertEqual(priced["total"], 5640)

    def test_two_of_an_item_get_no_bulk_discount(self):
        self.assertEqual(checkout([("mug", 2)])["bulk_discount"], 0)
