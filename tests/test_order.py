import unittest

from models.order import Order
from models.menu_item import MenuItem

class TestOrder(unittest.TestCase):

    def setUp(self):
            self.latte = MenuItem(1, "Latte", 5.50, None, "Drink", 1, 1, 1)

            self.croissant = MenuItem(2, "Croissant", 4.00, None, "Food", 0, 0, 1)

            self.order = Order()

    def test_new_order(self):
        self.assertIsNone(self.order.order_id)
        self.assertEqual(len(self.order.items), 0)
        self.assertEqual(self.order.total, 0)
        self.assertEqual(self.order.status, "PENDING")

    def test_add_item(self):
        self.order.add_item(self.latte, 4, "ICED")

        self.assertEqual(len(self.order.items), 1)
        self.assertEqual(self.order.total, 22.00)
        self.assertEqual(self.order.items[0].item, self.latte)
        self.assertEqual(self.order.items[0].quantity, 4)
        self.assertEqual(self.order.items[0].temperature, "ICED")

    def test_new_order_total(self):
        self.assertEqual(self.order.total, 0)

    def test_remove_item(self):
        self.order.add_item(self.latte, 1, "ICED")
        order_item = self.order.items[0]
        self.order.remove_item(order_item)

        self.assertEqual(len(self.order.items), 0)

    def test_set_status(self):
        self.order.set_status("COMPLETED")
        self.assertEqual(self.order.status, "COMPLETED")


    if __name__ == "__main__":
        unittest.main()