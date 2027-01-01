
import sqlite3
from datetime import datetime

DB_NAME = "student_expense_tracker/data/expense_tracker.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        amount REAL NOT NULL,
        category TEXT,
        transaction_type TEXT,
        date TEXT
    )
    """)

    connection.commit()
    connection.close()

def add_transaction(title, amount, category, transaction_type):
    connection = get_connection()
    cursor = connection.cursor()

    date = datetime.now().strftime("%Y-%m-%d")

    cursor.execute("""
    INSERT INTO transactions
    (title, amount, category, transaction_type, date)
    VALUES (?, ?, ?, ?, ?)
    """, (title, amount, category, transaction_type, date))

    connection.commit()
    connection.close()

    return "Transaction added successfully!"

def view_transactions():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM transactions")
    result = cursor.fetchall()

    connection.close()
    return result


def delete_transaction(transaction_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM transactions WHERE id = ?",
        (transaction_id,)
    )

    connection.commit()
    deleted = cursor.rowcount
    connection.close()

    if deleted > 0:
        return "Transaction deleted successfully!"
    return "Transaction ID not found!"


def update_transaction(transaction_id, new_amount):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE transactions SET amount = ? WHERE id = ?",
        (new_amount, transaction_id)
    )

    connection.commit()
    updated = cursor.rowcount
    connection.close()

    if updated > 0:
        return "Transaction updated successfully!"
    return "Transaction ID not found!"
