import unittest
from models.menu_item import MenuItem
from models.order_item import OrderItem

class TestOrderItem(unittest.TestCase):
    
    def test_calculate_subtotal(self):
        latte = MenuItem(1, "Latte", 5.50, "Coffee with milk", "DRINKS", 1, 1, 1)
        latte_order = OrderItem(latte, 4, "ICED")
        self.assertEqual(latte_order.calculate_subtotal(), 22.00)

    def test_set_quantity(self):
        latte = MenuItem(1, "Latte", 5.50, "Coffee with milk", "DRINKS", 1, 1, 1)
        latte_order = OrderItem(latte, 4, "ICED")

        latte_order.set_quantity(2)
        self.assertEqual(latte_order.quantity, 2)

    def test_set_temperature(self):
        latte = MenuItem(1, "Latte", 5.50, "Coffee with milk", "DRINKS", 1, 1, 1)
        latte_order = OrderItem(latte, 4, "ICED")

        latte_order.set_temperature("HOT")
        self.assertEqual(latte_order.temperature, "HOT")
    

if __name__ == "__main__":
    unittest.main()