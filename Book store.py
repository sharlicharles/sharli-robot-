# file: mongo_connect.py
from pymongo import MongoClient

# For local MongoDB (default port)
client = MongoClient("mongodb://localhost:27017/")

# For MongoDB Atlas (cloud)
# client = MongoClient("mongodb+srv://<username>:<password>@cluster0.mongodb.net/?retryWrites=true&w=majority")

# Choose a database
db = client["bookstore"]

# Choose (or create) a collection
books = db["books"]

print("Connected to MongoDB successfully!")

# Example: insert one document
# book_doc = {
#     "isbn": "9780143127550",
#     "title": "The Example Book",
#     "author": "Jane Doe",
#     "price": 499.0
# }

book_doc=[
    {
        "isbn": "9780143127550",
    "title": "The Example Book",
    "author": "Jane Doe",
    "price": 499.0

    },
    {
        "isbn": "9780143127551",
    "title": "The Example Book",
    "author": "Jane Doe",
    "price": 499.0

    }
]

insert_result = books.insert_many(book_doc)
print(f"Inserted book with ID: {insert_result.inserted_ids}")

# Example: find one
# found = books.find()
for x in books.find():
  print(x)

# Example: update
books.update_one({"isbn": "9780143127550"}, {"$set": {"price": 599.0}})
print("Updated price!")

# Example: delete
# books.delete_one({"isbn": "9780143127550"})
# print("Deleted the book!")

client.close()