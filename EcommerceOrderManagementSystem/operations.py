
import sqlite3

def connect_db():
    conn = sqlite3.connect("ecommerce.db")
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


# 1. Add Customer
def add_customer():
    conn = connect_db()
    cursor = conn.cursor()

    name = input("Enter customer name: ")
    email = input("Enter email: ")
    phone = input("Enter phone: ")
    address = input("Enter address: ")

    try:
        cursor.execute("""
        INSERT INTO customers (customer_name, email, phone, address)
        VALUES (?, ?, ?, ?)
        """, (name, email, phone, address))

        conn.commit()
        print("Customer added successfully!")

    except sqlite3.IntegrityError as e:
        print("Error:", e)

    finally:
        conn.close()


# 2. View Customers
def view_customers():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM customers")
    records = cursor.fetchall()

    for row in records:
        print(row)

    conn.close()


# 3. Update Customer
def update_customer():
    conn = connect_db()
    cursor = conn.cursor()

    customer_id = int(input("Enter customer ID: "))
    name = input("Enter new name: ")
    email = input("Enter new email: ")
    phone = input("Enter new phone: ")
    address = input("Enter new address: ")

    cursor.execute("""
    UPDATE customers
    SET customer_name=?, email=?, phone=?, address=?
    WHERE customer_id=?
    """, (name, email, phone, address, customer_id))

    conn.commit()

    if cursor.rowcount > 0:
        print("Customer updated successfully!")
    else:
        print("Customer not found!")

    conn.close()


# 4. Delete Customer
def delete_customer():
    conn = connect_db()
    cursor = conn.cursor()

    customer_id = int(input("Enter customer ID: "))

    cursor.execute(
        "DELETE FROM customers WHERE customer_id=?",
        (customer_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Customer deleted successfully!")
    else:
        print("Customer not found!")

    conn.close()


# 5. Add Product
def add_product():
    conn = connect_db()
    cursor = conn.cursor()

    name = input("Enter product name: ")
    price = float(input("Enter product price: "))
    stock = int(input("Enter stock quantity: "))

    cursor.execute("""
    INSERT INTO products (product_name, price, stock)
    VALUES (?, ?, ?)
    """, (name, price, stock))

    conn.commit()
    print("Product added successfully!")

    conn.close()


# 6. View Products
def view_products():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")
    records = cursor.fetchall()

    for row in records:
        print(row)

    conn.close()


# 7. Add Order
def add_order():
    conn = connect_db()
    cursor = conn.cursor()

    customer_id = int(input("Enter customer ID: "))
    order_date = input("Enter order date (YYYY-MM-DD): ")
    total_amount = float(input("Enter total amount: "))
    status = input("Enter order status: ")

    cursor.execute("""
    INSERT INTO orders (customer_id, order_date, total_amount, status)
    VALUES (?, ?, ?, ?)
    """, (customer_id, order_date, total_amount, status))

    conn.commit()
    print("Order added successfully!")

    conn.close()


# 8. View Orders
def view_orders():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM orders")
    records = cursor.fetchall()

    for row in records:
        print(row)

    conn.close()


# 9. Add Order Item
def add_order_item():
    conn = connect_db()
    cursor = conn.cursor()

    order_id = int(input("Enter order ID: "))
    product_id = int(input("Enter product ID: "))
    quantity = int(input("Enter quantity: "))

    cursor.execute(
        "SELECT price FROM products WHERE product_id=?",
        (product_id,)
    )
    product = cursor.fetchone()

    if product is None:
        print("Product not found!")
        conn.close()
        return

    subtotal = product[0] * quantity

    cursor.execute("""
    INSERT INTO order_items (order_id, product_id, quantity, subtotal)
    VALUES (?, ?, ?, ?)
    """, (order_id, product_id, quantity, subtotal))

    conn.commit()
    print("Order item added successfully!")

    conn.close()


# 10. View Order Items
def view_order_items():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM order_items")
    records = cursor.fetchall()

    for row in records:
        print(row)

    conn.close()


# 11. Add Payment
def add_payment():
    conn = connect_db()
    cursor = conn.cursor()

    order_id = int(input("Enter order ID: "))
    payment_date = input("Enter payment date (YYYY-MM-DD): ")
    payment_method = input("Enter payment method: ")
    amount = float(input("Enter payment amount: "))
    payment_status = input("Enter payment status: ")

    cursor.execute("""
    INSERT INTO payments
    (order_id, payment_date, payment_method, amount, payment_status)
    VALUES (?, ?, ?, ?, ?)
    """, (order_id, payment_date, payment_method, amount, payment_status))

    conn.commit()
    print("Payment added successfully!")

    conn.close()


# 12. View Payments
def view_payments():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM payments")
    records = cursor.fetchall()

    for row in records:
        print(row)

    conn.close()
