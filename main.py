import sqlite3
import tkinter as tk
from tkinter import messagebox

import database
from models.order import Order
from models.transaction import Transaction
from services.database_service import DatabaseService

# colors
BG = "#ccb19d"
HEADER = "#694f3d"
ACCENT = "#e3bda3"
CARD = "#fffaf6"
TEXT = "#3d3028"
MUTED = "#806b5c"
BUTTON = "#694f3d"
BUTTON_TEXT = "#ffffff"

db_service = DatabaseService()
current_user = None
all_db_items = [item for item in db_service.get_menu_items() if item.availability]

db_items = []
seen_menu_items = set()
for item in all_db_items:
    item_name = (item.name or "").strip()
    item_category = (item.category or "").strip().upper()
    item_key = (item_name.casefold(), item_category)
    if item_key not in seen_menu_items:
        seen_menu_items.add(item_key)
        db_items.append(item)

MENU_ITEMS = [
    {
        "id": item.item_id,
        "name": item.name or "Unnamed Item",
        "price": item.price,
        "category": "DRINKS" if (item.category or "").strip().upper() in {"DRINK", "DRINKS"} else "FOOD",
        "hot_available": bool(item.hot_available),
        "iced_available": bool(item.iced_available),
    }
    for item in db_items
]
items_by_id = {item.item_id: item for item in db_items}

cart = {}

root = tk.Tk()
root.title("CS 122 Cafe Management")
root.geometry("1100x720")
root.minsize(900, 600)
root.configure(bg=BG)

# login
def show_login():
    login_window = tk.Toplevel(root)
    login_window.title("Login")
    login_window.geometry("400x350")
    login_window.configure(bg=BG)

    login_window.transient(root)
    login_window.grab_set()
    login_window.protocol("WM_DELETE_WINDOW", root.destroy)

    tk.Label(
        login_window,
        text="Welcome!",
        bg=BG,
        fg=TEXT,
        font=("Courier New", 20, "bold")
    ).pack(pady=(30, 20))

    tk.Label(
        login_window,
        text="Username",
        bg=BG,
        fg=TEXT
    ).pack()

    username_entry = tk.Entry(
        login_window,
        bg=CARD,
        fg=TEXT,
        insertbackground=TEXT,
        highlightbackground=HEADER,
        highlightcolor=HEADER,
        highlightthickness=1,
        relief="flat"
    )
    username_entry.pack(pady=(5, 15))

    tk.Label(
        login_window,
        text="Password",
        bg=BG,
        fg=TEXT
    ).pack()

    password_entry = tk.Entry(
        login_window,
        show="*",
        bg=CARD,
        fg=TEXT,
        insertbackground=TEXT,
        highlightbackground=HEADER,
        highlightcolor=HEADER,
        highlightthickness=1,
        relief="flat"
    )
    password_entry.pack(pady=(5, 20))

    def login():
        global current_user
    
        username = username_entry.get()
        password = password_entry.get()

        user = db_service.authenticate_user(username, password)

        if user is None:
            messagebox.showerror(
                "Login Failed",
                "Incorrect username or password."
            )
            return

        current_user = user

        user_label.config(text=f"{current_user.name}  ▾")
        login_window.destroy()

    tk.Button(
        login_window,
        text="LOG IN",
        command=login,
        fg=BUTTON,
        activebackground="#80624e",
        activeforeground="white",
        relief="flat",
        font=("Arial", 12, "bold"),
        width=15,
        pady=4,
        cursor="hand2"
    ).pack(pady=10)

    tk.Button(
        login_window,
        text="SIGN UP",
        command=show_signup,
        fg=BUTTON,
        activebackground="#80624e",
        activeforeground="white",
        relief="flat",
        font=("Arial", 12, "bold"),
        width=15,
        pady=4,
        cursor="hand2"
    ).pack(pady=5)

def show_signup():
    signup_window = tk.Toplevel(root)
    signup_window.title("Create Account")
    signup_window.geometry("400x450")
    signup_window.configure(bg=BG)

    signup_window.transient(root)
    signup_window.grab_set()

    tk.Label(
        signup_window,
        text="Create Account",
        bg=BG,
        fg=TEXT,
        font=("Courier New", 20, "bold")
    ).pack(pady=(30,20))

    tk.Label(
        signup_window,
        text="Name",
        bg=BG,
        fg=TEXT
    ).pack()

    name_entry = tk.Entry(
        signup_window,
        bg=CARD,
        fg=TEXT,
        insertbackground=TEXT,
        highlightbackground=HEADER,
        highlightcolor=HEADER,
        highlightthickness=1,
        relief="flat"
    )
    name_entry.pack(pady=(5, 15))

    tk.Label(
        signup_window,
        text="Username",
        bg=BG,
        fg=TEXT
    ).pack()

    username_entry = tk.Entry(
        signup_window,
        bg=CARD,
        fg=TEXT,
        insertbackground=TEXT,
        highlightbackground=HEADER,
        highlightcolor=HEADER,
        highlightthickness=1,
        relief="flat"
    )
    username_entry.pack(pady=(5, 15))

    tk.Label(
        signup_window,
        text="Password",
        bg=BG,
        fg=TEXT
    ).pack()

    password_entry = tk.Entry(
        signup_window,
        show="*",
        bg=CARD,
        fg=TEXT,
        insertbackground=TEXT,
        highlightbackground=HEADER,
        highlightcolor=HEADER,
        highlightthickness=1,
        relief="flat"
    )
    password_entry.pack(pady=(5, 15))

    tk.Label(
        signup_window,
        text="Confirm Password",
        bg=BG,
        fg=TEXT
    ).pack()

    confirm_password_entry = tk.Entry(
        signup_window,
        show="*",
        bg=CARD,
        fg=TEXT,
        insertbackground=TEXT,
        highlightbackground=HEADER,
        highlightcolor=HEADER,
        highlightthickness=1,
        relief="flat"
    )
    confirm_password_entry.pack(pady=(5, 20))

    def create_account():
        name = name_entry.get().strip()
        username = username_entry.get().strip()
        password = password_entry.get()
        confirm_password = confirm_password_entry.get()

        # Check for empty fields
        if not name or not username or not password or not confirm_password:
            messagebox.showerror(
                "Sign Up Error",
                "Please fill in all fields."
            )
            return

        # Check that passwords match
        if password != confirm_password:
            messagebox.showerror(
                "Sign Up Error",
                "Passwords do not match."
            )
            return

        # Create user
        try:
            user = db_service.create_user(name, username, password)

        except sqlite3.IntegrityError:
            messagebox.showerror(
                "Sign Up Error",
                "That username is already taken."
            )
            return

        messagebox.showinfo(
            "Account Created",
            "Your account was created successfully!"
        )

        signup_window.destroy()

    tk.Button(
        signup_window,
        text="CREATE ACCOUNT",
        command=create_account,
        fg=BUTTON,
        activebackground="#80624e",
        activeforeground="white",
        relief="flat",
        font=("Arial", 12, "bold"),
        width=15,
        pady=4,
        cursor="hand2"
    ).pack(pady=10)

# logout
def logout():
    global current_user

    current_user = None
    user_label.config(text="")

    clear_order()

    show_login()

# functions
def money(amount):
    return f"${amount:.2f}"

def add_to_order(item, temperature=None):
    """Add one item to the in-memory order."""
    key = (item["name"], temperature)
    if key not in cart:
        cart[key] = {
            "item_id": item["id"],
            "name": item["name"],
            "price": item["price"],
            "temperature": temperature,
            "quantity": 0,
        }
    cart[key]["quantity"] += 1
    refresh_order()

def change_quantity(key, amount):
    """Increase or decrease an item's quantity."""
    if key not in cart:
        return

    cart[key]["quantity"] += amount
    if cart[key]["quantity"] <= 0:
        del cart[key]

    refresh_order()

def clear_order():
    cart.clear()
    refresh_order()

def checkout():
    if not cart:
        messagebox.showinfo("Checkout", "Your order is empty.")
        return

    order = Order(current_user)
    for entry in cart.values():
        order.add_item(
            items_by_id[entry["item_id"]],
            entry["quantity"],
            entry["temperature"],
        )

    try:
        db_service.save_order(order)
        db_service.save_transaction(Transaction(order))
    except Exception as error:
        messagebox.showerror("Checkout Error", f"Could not complete the order:\n{error}")
        return

    messagebox.showinfo(
        "Checkout Complete",
        f"Order #{order.order_id} completed.\nTotal: {money(order.total)}",
    )
    clear_order()

def refresh_order():
    for widget in order_items_frame.winfo_children():
        widget.destroy()

    item_count = sum(entry["quantity"] for entry in cart.values())
    count_label.config(text=f"{item_count} item" + ("" if item_count == 1 else "s"))

    total = 0.0

    if not cart:
        tk.Label(
            order_items_frame,
            text="Your order is empty",
            bg="white",
            fg=MUTED,
            font=("Arial", 11),
        ).pack(pady=25)
    else:
        for key, entry in cart.items():
            line_total = entry["price"] * entry["quantity"]
            total += line_total

            row = tk.Frame(order_items_frame, bg="white")
            row.pack(fill="x", pady=7)

            description = entry["name"]
            if entry["temperature"]:
                description += f" ({entry['temperature'].title()})"

            left = tk.Frame(row, bg="white")
            left.pack(side="left", fill="x", expand=True)

            tk.Label(
                left, text=description, bg="white", fg=TEXT,
                font=("Arial", 10, "bold"), anchor="w",
            ).pack(anchor="w")

            tk.Label(
                left, text=f"{money(entry['price'])} each",
                bg="white", fg=MUTED, font=("Arial", 9), anchor="w",
            ).pack(anchor="w")

            tk.Label(
                row, text=money(line_total), bg="white", fg=TEXT,
                font=("Arial", 10, "bold"), width=8, anchor="e",
            ).pack(side="right", padx=(8, 0))

            controls = tk.Frame(row, bg="white")
            controls.pack(side="right")

            make_quantity_button(
                controls, "−",
                lambda k=key: change_quantity(k, -1)
            ).pack(side="left", padx=2)

            tk.Label(
                controls,
                text=str(entry["quantity"]),
                width=2,
                bg="white",
                fg=TEXT,
                font=("Arial", 10)
            ).pack(side="left")

            make_quantity_button(
                controls, "+",
                lambda k=key: change_quantity(k, 1)
            ).pack(side="left", padx=2)

    total_label.config(text=money(total))


def make_quantity_button(parent, text, command):
    button_frame = tk.Frame(
        parent,
        bg="#b8a99e",
        bd=1,
        relief="solid"
    )

    button_label = tk.Label(
        button_frame,
        text=text,
        bg="white",
        fg=TEXT,
        font=("Arial", 10, "bold"),
        width=2,
        padx=2,
        pady=2
    )
    button_label.pack()

    button_frame.bind("<Button-1>", lambda event: command())
    button_label.bind("<Button-1>", lambda event: command())

    return button_frame

def show_user_menu(event):
    user_menu.post(
        user_label.winfo_rootx(),
        user_label.winfo_rooty() + user_label.winfo_height()
    )

def show_past_orders():
    if current_user is None:
        return

    orders = db_service.get_user_orders(current_user.user_id)

    orders_window = tk.Toplevel(root)
    orders_window.title("Past Orders")
    orders_window.geometry("500x450")
    orders_window.configure(bg=BG)

    tk.Label(
        orders_window,
        text="Past Orders",
        bg=BG,
        fg=TEXT,
        font=("Courier New", 20, "bold")
    ).pack(pady=(25, 15))

    if not orders:
        tk.Label(
            orders_window,
            text="You haven't placed any orders yet.",
            bg=BG,
            fg=MUTED,
            font=("Arial", 11)
        ).pack(pady=30)
        return

    orders_canvas = tk.Canvas(
        orders_window,
        bg=BG,
        highlightthickness=0
    )

    orders_scrollbar = tk.Scrollbar(
        orders_window,
        orient="vertical",
        command=orders_canvas.yview
    )

    orders_canvas.configure(
        yscrollcommand=orders_scrollbar.set
    )

    orders_scrollbar.pack(side="right", fill="y")
    orders_canvas.pack(side="left", fill="both", expand=True)

    orders_frame = tk.Frame(orders_canvas, bg=BG)

    canvas_window = orders_canvas.create_window(
        (0, 0),
        window=orders_frame,
        anchor="nw"
    )

    def update_orders_scroll(event=None):
        orders_canvas.configure(
            scrollregion=orders_canvas.bbox("all")
        )

        orders_canvas.itemconfigure(
            canvas_window,
            width=orders_canvas.winfo_width()
        )

    orders_frame.bind(
        "<Configure>",
        update_orders_scroll
    )

    orders_canvas.bind(
        "<Configure>",
        update_orders_scroll
    )

    for order in orders:
        order_id, total, status, order_date = order

        tk.Button(
            orders_frame,
            text=f"Order #{order_id}  •  {money(total)}  •  {status}\n{order_date}",
            command=lambda oid=order_id, t=total, s=status, d=order_date:
                show_order_details(oid, t, s, d),
            bg=CARD,
            fg=TEXT,
            activebackground=ACCENT,
            relief="flat",
            font={"Arial", 10},
            anchor="center",
            padx=15,
            pady=10,
            cursor="hand2"
        ).pack(fill="x", padx=30, pady=5)

def show_order_details(order_id, total, status, order_date):
    order_items = db_service.get_order_items_by_order(order_id)

    details_window = tk.Toplevel(root)
    details_window.title(f"Order #{order_id}")
    details_window.geometry("400x400")
    details_window.configure(bg=BG)

    tk.Label(
        details_window,
        text=f"Order #{order_id}",
        bg=BG,
        fg=TEXT,
        font=("Courier New", 18, "bold")
    ).pack(pady=(25, 5))

    tk.Label(
        details_window,
        text=f"{order_date} • {status}",
        bg=BG,
        fg=MUTED,
        font={"Arial", 10}
    ).pack(pady=(0, 20))

    # Display each item
    for name, quantity, temperature in order_items:
        description = name

        if temperature:
            description += f" ({temperature.title()})"

        tk.Label(
            details_window,
            text=f"{description} x {quantity}",
            bg=CARD,
            fg=TEXT,
            font=("Arial", 11),
            anchor="w",
            padx=15,
            pady=8
        ).pack(fill="x", padx=30, pady=3)

    tk.Label(
        details_window,
        text=f"Total: {money(total)}",
        bg=BG,
        fg=HEADER,
        font=("Arial", 13, "bold")
    ).pack(pady=20)

# header
header = tk.Frame(root, bg=HEADER, height=85)
header.pack(fill="x")
header.pack_propagate(False)

cafe_name = tk.Label(header, text="N Squared Cafe", bg=HEADER, fg="white", font=("Courier New", 24, "bold"))
cafe_name.pack(pady=20)

# logged-in user name
user_label = tk.Label(
    header,
    text="",
    bg=HEADER,
    fg="white",
    font=("Arial", 12, "bold"),
    cursor="hand2"
)

user_label.place(
    relx=0.97,
    rely=0.5,
    anchor="e"
)

user_menu = tk.Menu(root, tearoff=0)
user_menu.add_separator()
user_menu.add_command(label="Past Orders", command=show_past_orders)
user_menu.add_command(label="Log Out", command=logout)

user_label.bind("<Button-1>", show_user_menu)

# main content
main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True, padx=18, pady=18)

menu_section = tk.Frame(main, bg=BG)
menu_section.pack(side="left", fill="both", expand=True, padx=(0, 18))

order_panel = tk.Frame(
    main,
    bg="white",
    width=370,
    padx=18,
    pady=18,
    highlightbackground=HEADER,
    highlightthickness=1,
)
order_panel.pack(side="right", fill="y")
order_panel.pack_propagate(False)


# menu scrollable area
tk.Label(
    menu_section,
    text="OUR MENU",
    bg=BG,
    fg=TEXT,
    font=("Courier New", 19, "bold"),
).pack(anchor="w", pady=(0, 10))

menu_canvas = tk.Canvas(menu_section, bg=BG, highlightthickness=0)
menu_scrollbar = tk.Scrollbar(menu_section, orient="vertical", command=menu_canvas.yview)
menu_canvas.configure(yscrollcommand=menu_scrollbar.set)

menu_scrollbar.pack(side="right", fill="y")
menu_canvas.pack(side="left", fill="both", expand=True)

cards_frame = tk.Frame(menu_canvas, bg=BG)
canvas_window = menu_canvas.create_window((0, 0), window=cards_frame, anchor="nw")

def update_scroll_region(event=None):
    menu_canvas.configure(scrollregion=menu_canvas.bbox("all"))
    menu_canvas.itemconfigure(canvas_window, width=menu_canvas.winfo_width())

cards_frame.bind("<Configure>", update_scroll_region)
menu_canvas.bind("<Configure>", update_scroll_region)

def add_menu_card(parent, item, row, column):
    """Create one clickable-looking menu card."""
    card = tk.Frame(
        parent,
        bg=CARD,
        padx=12,
        pady=12,
        highlightbackground="#b99b84",
        highlightthickness=1,
    )
    card.grid(row=row, column=column, sticky="nsew", padx=7, pady=7)

    tk.Label(
        card,
        text=item["name"],
        bg=CARD,
        fg=TEXT,
        font=("Arial", 12, "bold"),
        wraplength=190,
        justify="left",
    ).pack(anchor="w")

    tk.Label(
        card,
        text=money(item["price"]),
        bg=CARD,
        fg=HEADER,
        font=("Arial", 15, "bold"),
    ).pack(anchor="w", pady=(5, 9))

    if item["category"] == "DRINKS":
        options = tk.Frame(card, bg=CARD)
        options.pack(fill="x")

        if item["hot_available"]:
            tk.Button(
                options,
                text="HOT  +",
                command=lambda i=item: add_to_order(i, "HOT"),
                fg=TEXT,
                activebackground="#80624e",
                activeforeground="white",
                relief="flat",
                font=("Arial", 9, "bold"),
                padx=7,
                pady=5,
                cursor="hand2",
            ).pack(side="left", expand=True, fill="x", padx=(0, 3))

        if item["iced_available"]:
            tk.Button(
                options,
                text="ICED  +",
                command=lambda i=item: add_to_order(i, "ICED"),
                fg=TEXT,
                activebackground="#d3a98d",
                relief="flat",
                font=("Arial", 9, "bold"),
                padx=7,
                pady=5,
                cursor="hand2",
            ).pack(side="left", expand=True, fill="x", padx=(3, 0))

        if not item["hot_available"] and not item["iced_available"]:
            tk.Button(
                card,
                text="ADD TO ORDER  +",
                command=lambda i=item: add_to_order(i),
                fg=TEXT,
                activebackground="#80624e",
                activeforeground="white",
                relief="flat",
                font=("Arial", 9, "bold"),
                pady=5,
                cursor="hand2",
            ).pack(fill="x")
    else:
        tk.Button(
            card,
            text="ADD TO ORDER  +",
            command=lambda i=item: add_to_order(i),
            fg=TEXT,
            activebackground="#80624e",
            activeforeground="white",
            relief="flat",
            font=("Arial", 9, "bold"),
            pady=5,
            cursor="hand2",
        ).pack(fill="x")

# cards
for column in range(2):
    cards_frame.grid_columnconfigure(column, weight=1, uniform="cards")

drink_items = [item for item in MENU_ITEMS if item["category"] == "DRINKS"]
food_items = [item for item in MENU_ITEMS if item["category"] == "FOOD"]

tk.Label(
    cards_frame, text="DRINKS", bg=BG, fg=HEADER,
    font=("Arial", 12, "bold"),
).grid(row=0, column=0, columnspan=2, sticky="w", padx=7, pady=(4, 0))

for index, item in enumerate(drink_items):
    add_menu_card(cards_frame, item, 1 + index // 2, index % 2)

food_heading_row = 1 + (len(drink_items) + 1) // 2

tk.Label(
    cards_frame, text="FOOD", bg=BG, fg=HEADER,
    font=("Arial", 12, "bold"),
).grid(row=food_heading_row, column=0, columnspan=2, sticky="w", padx=7, pady=(14, 0))

for index, item in enumerate(food_items):
    add_menu_card(
        cards_frame,
        item,
        food_heading_row + 1 + index // 2,
        index % 2,
    )

# order panel
tk.Label(
    order_panel,
    text="Your Order",
    font=("Courier New", 20, "bold"),
    bg="white",
    fg=TEXT,
).pack(anchor="w")

count_label = tk.Label(
    order_panel,
    text="0 items",
    font=("Arial", 10),
    bg="white",
    fg=MUTED,
)
count_label.pack(anchor="w", pady=(3, 12))

heading_frame = tk.Frame(order_panel, bg=ACCENT)
heading_frame.pack(fill="x", pady=(0, 5))

tk.Label(
    heading_frame,
    text="ITEM",
    bg=ACCENT,
    fg=HEADER,
    font=("Arial", 9, "bold"),
    anchor="w",
).pack(side="left", padx=8, pady=8)

tk.Label(
    heading_frame,
    text="QTY / TOTAL",
    bg=ACCENT,
    fg=HEADER,
    font=("Arial", 9, "bold"),
).pack(side="right", padx=8, pady=8)

bottom = tk.Frame(order_panel, bg="white")
bottom.pack(
    fill="x",
    side="bottom",
    pady=(10, 0)
)

tk.Frame(
    bottom,
    bg="#e5d6ca",
    height=1
).pack(
    fill="x",
    pady=(0, 10)
)

total_row = tk.Frame(bottom, bg="white")
total_row.pack(fill="x")

tk.Label(
    total_row,
    text="TOTAL",
    bg="white",
    fg=TEXT,
    font=("Arial", 13, "bold"),
).pack(side="left")

total_label = tk.Label(
    total_row,
    text="$0.00",
    bg="white",
    fg=HEADER,
    font=("Arial", 16, "bold"),
)
total_label.pack(side="right")


order_scroll_area = tk.Frame(
    order_panel,
    bg="white"
)
order_scroll_area.pack(
    fill="both",
    expand=True
)

order_canvas = tk.Canvas(
    order_scroll_area,
    bg="white",
    highlightthickness=0
)

order_scrollbar = tk.Scrollbar(
    order_scroll_area,
    orient="vertical",
    command=order_canvas.yview
)

order_items_frame = tk.Frame(
    order_canvas,
    bg="white"
)

order_window = order_canvas.create_window(
    (0, 0),
    window=order_items_frame,
    anchor="nw"
)

order_canvas.configure(
    yscrollcommand=order_scrollbar.set
)

order_scrollbar.pack(
    side="right",
    fill="y"
)

order_canvas.pack(
    side="left",
    fill="both",
    expand=True
)

def update_order_scroll(event=None):
    order_canvas.configure(
        scrollregion=order_canvas.bbox("all")
    )

    order_canvas.itemconfigure(
        order_window,
        width=order_canvas.winfo_width()
    )


order_items_frame.bind(
    "<Configure>",
    update_order_scroll
)

order_canvas.bind(
    "<Configure>",
    update_order_scroll
)

# checkout button
tk.Button(
    bottom,
    text="CHECKOUT",
    command=checkout,
    fg=BUTTON,
    activebackground="#80624e",
    activeforeground="white",
    relief="flat",
    font=("Arial", 10, "bold"),
    pady=9,
    cursor="hand2",
).pack(fill="x", pady=(14, 6))

# clear button
tk.Button(
    bottom,
    text="CLEAR ORDER",
    command=clear_order,
    fg=BUTTON,
    activebackground="#d3a98d",
    relief="flat",
    font=("Arial", 10, "bold"),
    pady=9,
    cursor="hand2",
).pack(fill="x")

refresh_order()
show_login()
root.mainloop()
