"""
Simple script to create a test SQLite database for testing the schema tool
"""

import sqlite3
import os

def create_test_database():
    # Ensure sample_dbs directory exists
    os.makedirs("sample_dbs", exist_ok=True)

    # Create test database
    conn = sqlite3.connect('sample_dbs/test.db')
    cursor = conn.cursor()

    # Create test tables with relationships
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT UNIQUE,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        description TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        price REAL,
        category_id INTEGER,
        FOREIGN KEY (category_id) REFERENCES categories(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY,
        user_id INTEGER,
        total REAL,
        status TEXT DEFAULT 'pending',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS order_items (
        id INTEGER PRIMARY KEY,
        order_id INTEGER,
        product_id INTEGER,
        quantity INTEGER,
        price REAL,
        FOREIGN KEY (order_id) REFERENCES orders(id),
        FOREIGN KEY (product_id) REFERENCES products(id)
    )
    """)

    # Insert some sample data
    cursor.execute("INSERT OR IGNORE INTO users (name, email) VALUES ('John Doe', 'john@example.com')")
    cursor.execute("INSERT OR IGNORE INTO users (name, email) VALUES ('Jane Smith', 'jane@example.com')")

    cursor.execute("INSERT OR IGNORE INTO categories (name, description) VALUES ('Electronics', 'Electronic devices')")
    cursor.execute("INSERT OR IGNORE INTO categories (name, description) VALUES ('Books', 'Physical and digital books')")

    cursor.execute("INSERT OR IGNORE INTO products (name, price, category_id) VALUES ('Laptop', 999.99, 1)")
    cursor.execute("INSERT OR IGNORE INTO products (name, price, category_id) VALUES ('Python Book', 29.99, 2)")

    conn.commit()
    conn.close()

    print("Test database created successfully at: sample_dbs/test.db")
    print("You can now test the tool with: python main.py sample_dbs/test.db")

if __name__ == "__main__":
    create_test_database()
