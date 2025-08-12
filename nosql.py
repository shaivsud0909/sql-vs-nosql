
from pymongo import MongoClient

def init_nosql():
    client = MongoClient("mongodb+srv://shaivsud:Pe%40kyblinder5911@cluster0.opfw5zs.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")
    db = client["bookstore"]
    return db

def add_book_nosql(db, title, author, price, stock):
    db.books.insert_one({
        "title": title,
        "author": author,
        "price": price,
        "stock": stock
    })
