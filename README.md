# CS122 Cafe Management

A cafe management application built with Python, Tkinter, and SQLite. The application allows users to create an account, log in, browse the cafe menu, customize and place orders, complete transactions, and view their past orders.

## Setup

1. **Create a virtual environment**

   In the project root, run:

   ```bash
   python3 -m venv .venv
   ```

   or

   ```bash
   python -m venv .venv
   ```

   depending on your Python installation.

2. **Activate the virtual environment**

   On macOS/Linux:

   ```bash
   source .venv/bin/activate
   ```

   On Windows Command Prompt:

   ```cmd
   .venv\Scripts\activate
   ```

   On Windows PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

3. **Install the required dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize the database**

   Run `database.py` to create and initialize the SQLite database:

   ```bash
   python3 database.py
   ```

   or

   ```bash
   python database.py
   ```

5. **Run the application**

   ```bash
   python3 main.py
   ```

   or

   ```bash
   python main.py
   ```

## Features

- User account creation and login
- Secure password hashing
- Menu items loaded from an SQLite database
- Food and drink ordering
- Hot and iced drink options
- Shopping cart with quantity controls and order totals
- Order checkout and transaction tracking
- User-specific past order history
- Detailed views of previous orders, with totals, items, and item quantities

## Technologies

- **Python** — application development
- **Tkinter** — graphical user interface
- **SQLite** — database storage
- **unittest** — model testing