import sqlite3

from models.menu_item import MenuItem

class DatabaseService:

    def __init__(self, db_name="cafe_database.db"):
        self.db_name = db_name

    def connect(self):
        connection = sqlite3.connect(self.db_name)
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    def get_menu_items(self):
        connection = self.connect()
        c = connection.cursor()

        c.execute("""
            SELECT * 
            FROM MenuItem
        """)

        rows = c.fetchall()

        menu_items = []

        for row in rows:
            item = MenuItem(
                row[0],
                row[1],
                row[2],
                row[3],
                row[4],
                row[5],
                row[6]
            )

            menu_items.append(item)

        connection.close()

        return menu_items

    def save_order(self, order):
        connection = self.connect()
        c = connection.cursor()

        c.execute("""
            INSERT INTO Orders (total, status)
            VALUES (?, ?)
        """,
            (order.total, order.status)
        )

        order.order_id = c.lastrowid

        for order_item in order.items:
            c.execute("""
                INSERT INTO OrderItem
                    (order_id, item_id, quantity, temperature)
                VALUES (?, ?, ?, ?)
                """, 
                (
                    order.order_id,
                    order_item.item.item_id,
                    order_item.quantity,
                    order_item.temperature
                )
            )

        connection.commit()
        connection.close()

    def save_transaction(self, transaction):
        connection = self.connect()
        c = connection.cursor()

        c.execute("""
            INSERT INTO Transactions (order_id, amount)
            VALUES (?, ?)
        """, (transaction.order.order_id, transaction.amount)
        )

        transaction.transaction_id = c.lastrowid

        c.execute("""
            UPDATE Orders
            SET status = 'COMPLETED'
            WHERE order_id = ?
        """, (transaction.order.order_id,))

        transaction.order.set_status("COMPLETED")

        connection.commit()
        connection.close()
    