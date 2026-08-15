from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__)

DATABASE = "database/expenses.db"


# ---------------- DATABASE ----------------

def get_db():
    os.makedirs("database", exist_ok=True)

    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    return connection


def create_database():

    db = get_db()

    db.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            transaction_type TEXT NOT NULL,
            date TEXT NOT NULL
        )
    """)

    db.commit()
    db.close()


# ---------------- DASHBOARD ----------------

@app.route("/")
def dashboard():

    db = get_db()

    transactions = db.execute("""
        SELECT *
        FROM transactions
        ORDER BY date DESC, id DESC
        LIMIT 5
    """).fetchall()

    income = db.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM transactions
        WHERE transaction_type = 'Income'
    """).fetchone()[0]

    expenses = db.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM transactions
        WHERE transaction_type = 'Expense'
    """).fetchone()[0]

    balance = income - expenses

    db.close()

    return render_template(
        "dashboard.html",
        transactions=transactions,
        income=income,
        expenses=expenses,
        balance=balance
    )


# ---------------- TRANSACTIONS ----------------

@app.route("/transactions")
def transactions():

    db = get_db()

    data = db.execute("""
        SELECT *
        FROM transactions
        ORDER BY date DESC, id DESC
    """).fetchall()

    db.close()

    return render_template(
        "transactions.html",
        transactions=data
    )


# ---------------- ADD TRANSACTION ----------------

@app.route("/add", methods=["POST"])
def add_transaction():

    title = request.form["title"]
    amount = request.form["amount"]
    category = request.form["category"]
    transaction_type = request.form["transaction_type"]
    date = request.form["date"]

    db = get_db()

    db.execute("""
        INSERT INTO transactions
        (title, amount, category, transaction_type, date)
        VALUES (?, ?, ?, ?, ?)
    """, (
        title,
        amount,
        category,
        transaction_type,
        date
    ))

    db.commit()
    db.close()

    return redirect("/transactions")


# ---------------- DELETE ----------------

@app.route("/delete/<int:id>")
def delete_transaction(id):

    db = get_db()

    db.execute(
        "DELETE FROM transactions WHERE id = ?",
        (id,)
    )

    db.commit()
    db.close()

    return redirect("/transactions")


# ---------------- ANALYTICS ----------------

@app.route("/analytics")
def analytics():

    db = get_db()

    categories = db.execute("""
        SELECT category, SUM(amount) AS total
        FROM transactions
        WHERE transaction_type = 'Expense'
        GROUP BY category
    """).fetchall()

    db.close()

    return render_template(
        "analytics.html",
        categories=categories
    )

# ---------------- START APPLICATION ----------------

if __name__ == "__main__":

    create_database()

    app.run(debug=True)