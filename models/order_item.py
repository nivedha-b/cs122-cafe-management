from models.menu_item import MenuItem

class OrderItem:

    def __init__(self, item, quantity, temperature=None):
        self.item = item
        self.quantity = quantity
        self.temperature = temperature

    def calculate_subtotal(self):
        return self.item.price * self.quantity

    def set_quantity(self, quantity):
        self.quantity = quantity

    def set_temperature(self, temperature):
        self.temperature = temperature
    