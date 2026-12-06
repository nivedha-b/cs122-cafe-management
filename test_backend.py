from services.database_service import DatabaseService
from models.order import Order
from models.transaction import Transaction
from models.user import User

db = DatabaseService()
user = User(1, "Nivedha", "nivedha123")

# 1. Get menu
items = db.get_menu_items()

# 2. Create order
order = Order(user)

# Use actual items from database
latte = items[1]
croissant = items[8]

order.add_item(latte, 2, "ICED")
order.add_item(croissant, 1)

# 3. Save order
db.save_order(order)

print("Order ID:", order.order_id)
print("Order total:", order.total)
print("Order status:", order.status)

# 4. Create transaction
transaction = Transaction(order)

# 5. Save transaction / complete order
db.save_transaction(transaction)

print("Transaction ID:", transaction.transaction_id)
print("Order status:", order.status)

orders = db.get_user_orders(2)

for order in orders:
    print(order)