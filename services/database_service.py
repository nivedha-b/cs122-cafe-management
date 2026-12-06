import sqlite3
import hashlib
import os

from models.menu_item import MenuItem
from models.user import User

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
            INSERT INTO Orders (user_id, total, status)
            VALUES (?, ?, ?)
        """,
            (order.user.user_id, order.total, order.status)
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
        print(f"Order saved with order_id {order.order_id}, user_id {order.user.user_id}")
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
        """, (transaction.order.order_id,)
        )

        transaction.order.set_status("COMPLETED")

        connection.commit()
        print(f"Transaction saved with transaction_id {transaction.transaction_id}")
        connection.close()
    
    def create_user(self, name, username, password):
        connection = self.connect()
        c = connection.cursor()

        salt = os.urandom(16)

        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            salt,
            100000
        )

        c.execute("""
            INSERT INTO Users (name, username, password_hash, salt)
            VALUES (?, ?, ?, ?)
        """, (name, username, password_hash.hex(), salt.hex())
        )

        user_id = c.lastrowid

        connection.commit()
        connection.close()

        print(f"New user created with user_id {user_id}")
        return User(user_id, name, username)

    def authenticate_user(self, username, password):
        connection = self.connect()
        c = connection.cursor()

        c.execute("""
            SELECT *
            FROM Users
            WHERE username = ?
        """, (username,))

        row = c.fetchone()

        connection.close()

        # No account with that username
        if row is None:
            return None

        stored_hash = row[3]
        stored_salt = bytes.fromhex(row[4])

        entered_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            stored_salt,
            100000
        ).hex()

        if entered_hash == stored_hash:
            return User(row[0], row[1], row[2])
          
        return None

    def get_user_orders(self, user_id):
        connection = self.connect()
        c = connection.cursor()

        c.execute("""
            SELECT order_id, total, status, order_date
            FROM Orders
            WHERE user_id = ?
            ORDER BY order_date DESC
        """, (user_id,))

        orders = c.fetchall()

        connection.close()

        return orders

    def get_order_items_by_order(self, order_id):
        connection = self.connect()
        c = connection.cursor()

        c.execute("""
            SELECT M.name, O.quantity, O.temperature
            FROM OrderItem O INNER JOIN MenuItem M
            ON O.item_id = M.item_id
            WHERE O.order_id = ?
        """, (order_id,))

        order_items = c.fetchall()
        for item in order_items:
            print(f"Retrieved {item[0]} x {item[1]} from order_id {order_id}")

        connection.close()

        return order_items
