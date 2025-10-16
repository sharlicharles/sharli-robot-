from flask import Flask, request, render_template, redirect, url_for
app = Flask(__name__)

# In-memory "database"
books = []

@app.route('/')
def home():
    return render_template('index.html', books=books)

# CREATE - Add a book
@app.route('/add', methods=['POST'])
def add_book():
    title = request.form['title']
    author = request.form['author']
    year = request.form['year']
    genre = request.form['genre']
    books.append({
        "id": len(books),
        "title": title,
        "author": author,
        "year": year,
        "genre": genre
    })
    return redirect(url_for('home'))

# UPDATE - Edit a book
@app.route('/edit/<int:book_id>', methods=['POST'])
def edit_book(book_id):
    books[book_id]['title'] = request.form['title']
    books[book_id]['author'] = request.form['author']
    books[book_id]['year'] = request.form['year']
    books[book_id]['genre'] = request.form['genre']
    return redirect(url_for('home'))

# DELETE - Remove a book
@app.route('/delete/<int:book_id>')
def delete_book(book_id):
    books.pop(book_id)
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True) 