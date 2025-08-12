# main.py
from sql import init_sql, add_book_sql
from nosql import init_nosql, add_book_nosql

print("Choose database type: 1. SQL  2. NoSQL")
choice = input("Enter choice: ")

# Take book details from user
title = input("Enter book title: ")
author = input("Enter author name: ")
price = float(input("Enter price: "))
stock = int(input("Enter stock quantity: "))

if choice == "1":
    conn = init_sql()
    add_book_sql(conn, title, author, price, stock)
    print(f"{title} added in SQL database!")

elif choice == "2":
    db = init_nosql()
    add_book_nosql(db, title, author, price, stock)
    print(f"{title} added in NoSQL database!")

else:
    print("Invalid choice! Please enter 1 or 2.")
