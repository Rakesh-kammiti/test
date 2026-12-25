import unittest
from cart import *

class CartTests(unittest.TestCase):
    def test_total(self):
        self.assertEqual(calculate_total([{'price': 100, 'quantity': 3}]), 300)

    def test_discount(self):
        self.assertEqual(apply_discount(1000, 10), 900)

    def test_empty_average(self):
        self.assertEqual(average_price([]), 0)

    def test_negative_quantity(self):
        cart = []
        self.assertFalse(add_product(cart, 'Pen', 10, -2))
        self.assertEqual(cart, [])

    def test_wrong_password(self):
        self.assertFalse(authenticate('demo', 'wrong', {'demo': 'sample-only'}))

    def test_missing_product(self):
        self.assertFalse(remove_product([], 'Pen'))

    def test_valid_login(self):
        self.assertTrue(authenticate('demo', 'sample-only', {'demo': 'sample-only'}))

    def test_valid_product(self):
        cart = []
        self.assertTrue(add_product(cart, 'Pen', 10, 2))
        self.assertEqual(len(cart), 1)

if __name__ == '__main__':
    unittest.main()
