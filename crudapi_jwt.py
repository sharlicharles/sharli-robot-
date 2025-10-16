from flask import Flask, request, render_template, redirect, url_for, make_response
from jose import jwt, JWTError
import datetime

app = Flask(__name__)

# In-memory "database"
books = []

# Secret key for JWT
SECRET_KEY = "mysecretkey"
ALGORITHM = "HS256"

# Dummy user
USER = {"username": "admin", "password": "password"}


# ---------------- LOGIN ----------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username == USER['username'] and password == USER['password']:
            # Create JWT token
            payload = {
                "sub": username,
                "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)
            }
            token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

            # Store JWT in cookie
            resp = make_response(redirect(url_for('home')))
            resp.set_cookie("jwt", token)
            return resp
        else:
            return "Invalid username or password", 401

    return render_template('login.html')


# ---------------- AUTH CHECK ----------------
def check_jwt():
    token = request.cookies.get("jwt")
    if not token:
        return None
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload["sub"]
    except JWTError:
        return None


# ---------------- BOOK CRUD ----------------
@app.route('/')
def home():
    user = check_jwt()
    if not user:
        return redirect(url_for('login'))
    return render_template('index.html', books=books)


@app.route('/add', methods=['POST'])
def add_book():
    user = check_jwt()
    if not user:
        return redirect(url_for('login'))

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


@app.route('/edit/<int:book_id>', methods=['POST'])
def edit_book(book_id):
    user = check_jwt()
    if not user:
        return redirect(url_for('login'))

    books[book_id]['title'] = request.form['title']
    books[book_id]['author'] = request.form['author']
    books[book_id]['year'] = request.form['year']
    books[book_id]['genre'] = request.form['genre']
    return redirect(url_for('home'))


@app.route('/delete/<int:book_id>')
def delete_book(book_id):
    user = check_jwt()
    if not user:
        return redirect(url_for('login'))

    books.pop(book_id)
    return redirect(url_for('home'))


@app.route('/logout')
def logout():
    resp = make_response(redirect(url_for('login')))
    resp.delete_cookie("jwt")
    return resp


if __name__ == '__main__':
    app.run(debug=True)
