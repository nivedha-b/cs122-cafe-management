import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter.ttk import *

#import tkinter as tk
#from tkinter import ttk

# colors
BG = "#ccb19d"
HD = "#694f3d"
accent = "#e3bda3"

root = tk.Tk()
root.title("CS 122 Cafe Management")
root.geometry("1000x700")  # width x height
root.configure(bg=BG)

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