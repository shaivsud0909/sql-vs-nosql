SQL
Database Type	Relational (SQL)
Library Used	sqlite3
Storage Location	Local file books.db
Setup in Code	Creates a books table with columns: id, title, author, price, stock.
Schema	Fixed — all books must have the same fields.
Data Format	Stored as rows and columns.
Insertion	Uses an SQL query like:
sql INSERT INTO books (title, author, price, stock) VALUES (...)
Advantages in Project	Simple local setup, no internet needed, strong ACID compliance.
Limitations in Project	Less flexible for adding new fields; not ideal for very large or distributed systems.



NO-SQL
Library Used	pymongo
Storage Location	MongoDB Atlas cloud cluster
Setup in Code	Connects to a remote database, uses books collection (auto-created).
Schema	Flexible — documents can have different fields.
Data Format	Stored as JSON-like documents.
Insertion	Uses insert_one() with a Python dictionary:
python db.books.insert_one({"title": ..., "author": ..., "price": ..., "stock": ...})
Advantages in Project	Easy to scale, flexible schema, cloud-based access from anywhere.
Limitations in Project	Requires internet connection, eventual consistency instead of strict ACID guarantees.
