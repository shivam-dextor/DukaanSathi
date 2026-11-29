import sqlite3

def get_db_connection():
    conn = sqlite3.connect("dukaansathi.db")
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():

    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            quantity INTEGER NOT NULL
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            udhaar REAL DEFAULT 0
        )
    """)

    conn.commit()
    conn.close()

    print("Database tables created successfully!")

def add_product(name, price, quantity):
    conn = get_db_connection()

    conn.execute(
        "INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)",
        (name, price, quantity)
    )

    conn.commit()
    conn.close()


def get_products():
    conn = get_db_connection()

    products = conn.execute(
        "SELECT * FROM products"
    ).fetchall()

    conn.close()

    return products

def get_total_products():
    conn = get_db_connection()

    total = conn.execute(
        "SELECT COUNT(*) FROM products"
    ).fetchone()[0]

    conn.close()
    return total

def delete_product(product_id):
    conn = get_db_connection()

    conn.execute(
        "DELETE FROM products WHERE id = ?",
        (product_id,)
    )

    conn.commit()
    conn.close()

def update_product(product_id, name, price, quantity):
    conn = get_db_connection()

    conn.execute(
        """UPDATE products
           SET name = ?, price = ?, quantity = ?
           WHERE id = ?""",
        (name, price, quantity, product_id)
    )

    conn.commit()
    conn.close()

def get_product_by_id(product_id):
    conn = get_db_connection()

    product = conn.execute(
        "SELECT * FROM products WHERE id = ?",
        (product_id,)
    ).fetchone()

    conn.close()
    return product 

def add_sale(amount):
    conn = get_db_connection()

    conn.execute(
        "INSERT INTO sales (amount) VALUES (?)",
        (amount,)
    )

    conn.commit()
    conn.close()     

def get_total_sales():
    conn = get_db_connection()

    total = conn.execute(
        "SELECT COALESCE(SUM(amount), 0) FROM sales"
    ).fetchone()[0]

    conn.close()
    return total

def get_sales():
    conn = get_db_connection()

    sales = conn.execute(
        "SELECT * FROM sales ORDER BY date DESC"
    ).fetchall()

    conn.close()
    return sales

def add_customer(name):
    conn = get_db_connection()

    conn.execute(
        "INSERT INTO customers (name, udhaar) VALUES (?, ?)",
        (name, 0)
    )

    conn.commit()
    conn.close()

def get_customers():
    conn = get_db_connection()

    customers = conn.execute(
        "SELECT * FROM customers ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return customers

def add_udhaar(customer_id, amount):
    conn = get_db_connection()

    conn.execute(
        "UPDATE customers SET udhaar = udhaar + ? WHERE id = ?",
        (amount, customer_id)
    )

    conn.commit()
    conn.close()

def get_total_udhaar():
    conn = get_db_connection()

    total = conn.execute(
        "SELECT COALESCE(SUM(udhaar), 0) FROM customers"
    ).fetchone()[0]

    conn.close()

    return total  

def pay_udhaar(customer_id, amount):
    conn = get_db_connection()

    result = conn.execute(
        """UPDATE customers
           SET udhaar = udhaar - ?
           WHERE id = ? AND udhaar >= ?""",
        (amount, customer_id, amount)
    )

    conn.commit()
    conn.close()

    return result.rowcount  