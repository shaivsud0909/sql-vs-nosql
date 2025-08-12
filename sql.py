
import sqlite3
#SQLite is a lightweight, serverless SQL database.
#It stores the entire database in a single file on your disk.

def init_sql():
    conn = sqlite3.connect("books.db")
    cur = conn.cursor()     #cursor is to send SQL commands
    cur.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        price REAL,
        stock INTEGER
    )
    """)
    conn.commit()
    return conn

def add_book_sql(conn, title, author, price, stock):
    cur = conn.cursor()
    query = f"INSERT INTO books (title, author, price, stock) VALUES ('{title}', '{author}', {price}, {stock})"
    cur.execute(query)
    conn.commit()

