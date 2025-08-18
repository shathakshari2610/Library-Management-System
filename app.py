from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)

# ---------------- Home Page ----------------
@app.route('/')
def home():
    return render_template('index.html')

# ---------------- Add Member ----------------
@app.route('/add_member', methods=['GET', 'POST'])
def add_member():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']

        conn = sqlite3.connect('library.db')
        cur = conn.cursor()
        cur.execute("INSERT INTO Members (name, email) VALUES (?, ?)", (name, email))
        conn.commit()
        conn.close()
        return redirect('/')
    return render_template('add_member.html')

# ---------------- Add Book ----------------
@app.route('/add_book', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        qty = request.form['quantity']

        conn = sqlite3.connect('library.db')
        cur = conn.cursor()
        cur.execute("INSERT INTO Books (title, author, quantity) VALUES (?, ?, ?)", (title, author, qty))
        conn.commit()
        conn.close()
        return redirect('/')
    return render_template('add_book.html')

# ---------------- Borrow Book ----------------
@app.route('/borrow_book', methods=['GET', 'POST'])
def borrow_book():
    if request.method == 'POST':
        member_id = request.form['member_id']
        book_id = request.form['book_id']

        conn = sqlite3.connect('library.db')
        cur = conn.cursor()

        # reduce book quantity
        cur.execute("UPDATE Books SET qty = qty - 1 WHERE id = ? AND qty > 0", (book_id,))
        
        # insert transaction
        cur.execute("INSERT INTO Transactions (member_id, book_id, borrow_date) VALUES (?, ?, ?)", 
                    (member_id, book_id, datetime.now().strftime('%Y-%m-%d')))
        
        conn.commit()
        conn.close()
        return redirect('/')
    return render_template('borrow_book.html')

# ---------------- Return Book ----------------
@app.route('/return_book', methods=['GET', 'POST'])
def return_book():
    if request.method == 'POST':
        trans_id = request.form['trans_id']

        conn = sqlite3.connect('library.db')
        cur = conn.cursor()

        # get book id from transaction
        cur.execute("SELECT book_id FROM Transactions WHERE id = ?", (trans_id,))
        book_id = cur.fetchone()[0]

        # update return date
        cur.execute("UPDATE Transactions SET return_date = ? WHERE id = ?", 
                    (datetime.now().strftime('%Y-%m-%d'), trans_id))
        
        # increase book quantity
        cur.execute("UPDATE Books SET quantity = quantity + 1 WHERE id = ?", (book_id,))
        
        conn.commit()
        conn.close()
        return redirect('/')
    return render_template('return_book.html')

# ---------------- View Data ----------------
@app.route('/view_data')
def view_data():
    conn = sqlite3.connect('library.db')
    cur = conn.cursor()

    cur.execute("SELECT * FROM Members")
    members = cur.fetchall()

    cur.execute("SELECT * FROM Books")
    books = cur.fetchall()

    cur.execute("SELECT * FROM Transactions")
    transactions = cur.fetchall()

    conn.close()
    return render_template('view_data.html', members=members, books=books, transactions=transactions)

if __name__ == '__main__':
    app.run(debug=True)


