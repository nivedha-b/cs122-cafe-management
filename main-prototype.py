import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter.ttk import *

import database
from models.order import Order
from models.transaction import Transaction
from services.database_service import DatabaseService

#import tkinter as tk
#from tkinter import ttk

# colors
BG = "#ccb19d"
HD = "#694f3d"
accent = "#e3bda3"
white = "#ffffff"
text = "#3d3028"
muted = "#806b5c"
button = "#694f3d"

root = tk.Tk()
root.title("CS 122 Cafe Management")
root.geometry("1000x700")  # width x height
root.configure(bg=BG)

# functions

db_service = DatabaseService()
all_db_items = [item for item in db_service.get_menu_items() if item.availability]

# Older runs of database.py can leave duplicate rows because the original
# MenuItem table did not enforce unique names. Keep one visible card per menu
# item even when an existing database already contains those duplicates.
db_items = []
seen_menu_items = set()
for item in all_db_items:
    item_name = (item.name or "").strip()
    item_category = (item.category or "").strip().upper()
    item_key = (item_name.casefold(), item_category)
    if item_key not in seen_menu_items:
        seen_menu_items.add(item_key)
        db_items.append(item)

# The GUI now uses MenuItem objects directly.
# Cart key: (item ID, temperature). Value: item object and quantity.
cart = {}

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
    """Persist the current order and transaction through the project backend."""
    if not cart:
        messagebox.showinfo("Checkout", "Your order is empty.")
        return

    order = Order()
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
    """Redraw the order panel using the current cart."""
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

# heading
header = tk.Frame(root, bg=HD, height=100)
header.pack(fill=X)

cafe_name = tk.Label(header, text="N Squared Cafe", bg=HD, fg="white", font=("Courier New", 24, "bold"))
cafe_name.pack(pady=20)

# main
main = tk.Frame(root, bg=BG)
main.pack(fill=BOTH, expand=True)

# menu
menu_section = tk.Frame(main, bg=BG)
menu_section.pack(side="left", fill="both", expand=True, padx=(0, 25))

# order bar
order_panel = tk.Frame(
    main,
    bg="#ffffff",
    width=350,
    height=550,
    padx=20,
    pady=20,
    highlightbackground=HD,
    highlightthickness=1
)

order_panel.pack(side="right", padx=(10, 20))
order_panel.pack_propagate(False)

# menu scroll
tk.Label(
    menu_section,
    text="Menu",
    font=("Courier New", 20, "bold"),
    bg=BG,
    fg=HD
).pack(anchor="w", pady=(0, 10))

menu_canvas = tk.Canvas(menu_section, bg=BG, highlightthickness=0)
menu_scrollbar = tk.Scrollbar(menu_section, orient="vertical", command=menu_canvas.yview)
menu_canvas.configure(yscrollcommand=menu_scrollbar.set)

menu_scrollbar.pack(side="right", fill="y")
menu_canvas.pack(side="left", fill="both", expand=True)

card_frame = tk.Frame(menu_canvas, bg=BG)
canvas_window = menu_canvas.create_window((0, 0), window=card_frame, anchor="nw")

def update_scrollregion(event):
    menu_canvas.configure(scrollregion=menu_canvas.bbox("all"))
    menu_canvas.itemconfig(canvas_window, width=menu_canvas.winfo_width())

card_frame.bind("<Configure>", update_scrollregion)
menu_canvas.bind("<Configure>", update_scrollregion)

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
                bg=BUTTON,
                fg=BUTTON_TEXT,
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
                bg=ACCENT,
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
                bg=BUTTON,
                fg=BUTTON_TEXT,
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
            bg=BUTTON,
            fg=BUTTON_TEXT,
            activebackground="#80624e",
            activeforeground="white",
            relief="flat",
            font=("Arial", 9, "bold"),
            pady=5,
            cursor="hand2",
        ).pack(fill="x")


# order heading
tk.Label(
    order_panel,
    text="Your Order",
    font=("Courier New", 20, "bold"),
    bg="#ffffff",
    fg="#000000"
).pack(anchor="w")

count_label = tk.Label(
    order_panel,
    text="0 items",
    font=("Courier New", 10),
    bg="#ffffff",
    fg="#000000"
)
count_label.pack(anchor="w", pady=(3, 15))

# order list label
table_frame = tk.Frame(order_panel, bg="#ffffff")
table_frame.pack(fill="both", expand=True)

# Table headings
heading_frame = tk.Frame(table_frame, bg=accent)
heading_frame.pack(fill="x")

columns = [
    ("ITEM", 110),
    ("QTY", 40),
    ("PRICE", 65),
    ("TOTAL", 70)
]

for title, width in columns:
    tk.Label(
        heading_frame,
        text=title,
        width=width // 8,
        bg=accent,
        fg=HD,
        font=("Arial", 9, "bold"),
        anchor="center"
    ).pack(side="left", padx=2, pady=10)

# ordered items
order_items_frame = tk.Frame(table_frame, bg="#ffffff")
order_items_frame.pack(fill="both", expand=True)


#-------------------------------

root.mainloop()