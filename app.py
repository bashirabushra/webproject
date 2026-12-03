import sqlite3 
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Helper function to get database connection
def get_db_connection():
    conn = sqlite3.connect('library.db')
    conn.row_factory = sqlite3.Row
    return conn

# Home Route - Fetch and display all books from Database
@app.route('/')
def home():
    conn = get_db_connection()
    books = conn.execute('SELECT * FROM books').fetchall()
    conn.close()
    return render_template('index.html', books=books)

# Admin Route
@app.route('/admin')
def admin():
    return render_template('admin.html')

# Add Book Route (from Admin)
@app.route('/add_book', methods=['POST'])
def add_book():
    title = request.form['title']
    author = request.form['author']
    category = request.form['category']

    conn = get_db_connection()
    conn.execute('INSERT INTO books (title, author, category) VALUES (?, ?, ?)',
                 (title, author, category))
    conn.commit()
    conn.close()
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
