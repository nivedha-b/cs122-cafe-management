import sqlite3

# Connect to the database (it will be created if it doesn't exist)
connection = sqlite3.connect("cafe_database.db")
connection.execute("PRAGMA foreign_keys = 1")

# Create a cursor object to execute SQL commands
c = connection.cursor()

# Create tables
SQL_create_menuitem = """CREATE TABLE IF NOT EXISTS MenuItem (
    item_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price REAL NOT NULL,
    category TEXT NOT NULL
        CHECK (category IN ('DRINK', 'FOOD')),
    hot_available INTEGER NOT NULL DEFAULT 1
        CHECK (hot_available IN (0, 1)),
    iced_available INTEGER NOT NULL DEFAULT 1
        CHECK (iced_available IN (0, 1)),
    availability INTEGER NOT NULL DEFAULT 1
        CHECK (availability IN (0, 1))
)"""

SQL_create_orders = """CREATE TABLE IF NOT EXISTS Orders (
    order_id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    total REAL NOT NULL DEFAULT 0,
    status TEXT NOT NULL,
    order_date TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES Users(user_id),
    CHECK (status IN ('PENDING', 'COMPLETED'))
)"""

SQL_create_orderitem = """CREATE TABLE IF NOT EXISTS OrderItem (
    order_item_id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    item_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    temperature TEXT,
    FOREIGN KEY (order_id) REFERENCES Orders(order_id),
    FOREIGN KEY (item_id) REFERENCES MenuItem(item_id),
    CHECK (temperature IS NULL OR temperature IN ('HOT', 'ICED'))
)"""

SQL_create_transactions = """CREATE TABLE IF NOT EXISTS Transactions (
    transaction_id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL UNIQUE,
    date_time TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    amount REAL NOT NULL CHECK (amount >= 0),
    FOREIGN KEY (order_id) REFERENCES Orders(order_id)
)"""

SQL_create_users = """CREATE TABLE IF NOT EXISTS Users (
    user_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    username TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    salt TEXT NOT NULL
)"""

c.execute(SQL_create_menuitem)
c.execute(SQL_create_orders)
c.execute(SQL_create_orderitem)
c.execute(SQL_create_transactions)
c.execute(SQL_create_users)

# Add menu items

c.execute("""INSERT OR IGNORE INTO MenuItem (name, price, category, hot_available, iced_available, availability)
            VALUES ('Americano', 4.50, 'DRINK', 1, 1, 1),
            ('Latte', 5.50, 'DRINK', 1, 1, 1),
            ('Cappuccino', 5, 'DRINK', 1, 1, 1),
            ('Matcha Latte', 6, 'DRINK', 1, 1, 1),
            ('Mocha', 5.50, 'DRINK', 1, 1, 1),
            ('Affogato', 6, 'DRINK', 0, 0, 1),
            ('Cold Brew', 5.50, 'DRINK', 0, 1, 1),
            ('Chai', 5.50, 'DRINK', 0, 1, 1),
            ('Croissant', 4, 'FOOD', 0, 0, 1),
            ('Muffin', 3.50, 'FOOD', 0, 0, 1),
            ('Avocado Toast', 7, 'FOOD', 0, 0, 1),
            ('Bagel', 4, 'FOOD', 0, 0, 1)""")


# Save (commit) the changes and close the connection
connection.commit()
connection.close()

print("Database and table created successfully!")