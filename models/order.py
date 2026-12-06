from models.order_item import OrderItem

class Order:

    def __init__(self, user):
        self.order_id = None
        self.user = user
        self.items = []
        self.total = 0
        self.status = "PENDING"

    def add_item(self, item, quantity, temperature=None):
        order_item = OrderItem(item, quantity, temperature)
        self.items.append(order_item)
        self.calculate_total()

    def remove_item(self, order_item):
        self.items.remove(order_item)
        self.calculate_total()

    def calculate_total(self):
        total = 0
        for item in self.items:
            total += item.calculate_subtotal()

        self.total = total

    def set_status(self, status):
        self.status = status

    
