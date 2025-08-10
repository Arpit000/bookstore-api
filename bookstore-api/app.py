from flask import Flask, jsonify, request

app = Flask(__name__)

books = [
    {"id": 1, "title": "The Pragmatic Programmer", "author": "Andy Hunt, Dave Thomas", "price": 499, "stock": 15}
]
@app.route("/")
def home():
    return {"message": "Welcome to the Bookstore API! Use /books to get started."}

@app.route("/books", methods=["GET"])
@app.route("/books/<int:book_id>", methods=["GET"])
def get_books(book_id=None):
    if book_id:
        book = next((b for b in books if b["id"] == book_id), None)
        return jsonify(book) if book else ("Not Found", 404)
    return jsonify(books)

@app.route("/books", methods=["POST"])
def add_book():
    new_book = request.get_json()
    new_book["id"] = len(books) + 1
    books.append(new_book)
    return jsonify(new_book), 201

@app.route("/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    book = next((b for b in books if b["id"] == book_id), None)
    if not book:
        return ("Not Found", 404)
    updated_data = request.get_json()
    book.update(updated_data)
    return jsonify(book)

@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    global books
    books = [b for b in books if b["id"] != book_id]
    return "", 204

if __name__ == "__main__":
    app.run(debug=True)
