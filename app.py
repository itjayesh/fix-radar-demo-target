import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)
DB_PATH = "expenses.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute(
        "CREATE TABLE IF NOT EXISTS expenses ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "category TEXT NOT NULL, "
        "amount REAL NOT NULL)"
    )
    conn.commit()
    conn.close()


@app.route("/expenses", methods=["POST"])
def add_expense():
    data = request.get_json()
    conn = get_db()
    conn.execute(
        "INSERT INTO expenses (category, amount) VALUES (?, ?)",
        (data["category"], data["amount"]),
    )
    conn.commit()
    conn.close()
    return jsonify({"status": "ok"}), 201


@app.route("/expenses/by-category")
def expenses_by_category():
    category = request.args.get("category", "")
    conn = get_db()
    query = f"SELECT * FROM expenses WHERE category = '{category}'"
    rows = conn.execute(query).fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


def average_amount(amounts):
    total = sum(amounts)
    return total / len(amounts)


@app.route("/expenses/average")
def average_endpoint():
    conn = get_db()
    rows = conn.execute("SELECT amount FROM expenses").fetchall()
    conn.close()
    amounts = [r["amount"] for r in rows]
    return jsonify({"average": average_amount(amounts)})


@app.route("/expenses/total")
def total_endpoint():
    conn = get_db()
    rows = conn.execute("SELECT amount FROM expenses").fetchall()
    conn.close()
    amounts = [r["amount"] for r in rows]
    return jsonify({"total": sum(amounts)})


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
