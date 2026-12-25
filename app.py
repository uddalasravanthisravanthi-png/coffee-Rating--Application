from flask import Flask, jsonify, render_template
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("coffee.db")
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                votes INTEGER NOT NULL DEFAULT 0
            )
        """)

        coffees = [
            "Cappuccino",
            "Latte",
            "Espresso",
            "Americano",
            "Mocha"
        ]

        for coffee in coffees:
            conn.execute(
                "INSERT OR IGNORE INTO items (name, votes) VALUES (?, 0)",
                (coffee,)
            )


@app.route("/")
def home():
    return render_template("index.html")


# GET API: Display all coffees
@app.route("/items", methods=["GET"])
def get_items():
    with get_db() as conn:
        items = conn.execute("""
            SELECT * FROM items
            ORDER BY votes DESC, id ASC
        """).fetchall()

    return jsonify([dict(item) for item in items])


# POST API: Add one vote
@app.route("/items/<int:item_id>/vote", methods=["POST"])
def vote(item_id):
    with get_db() as conn:
        cursor = conn.execute("""
            UPDATE items
            SET votes = votes + 1
            WHERE id = ?
        """, (item_id,))

        if cursor.rowcount == 0:
            return jsonify({"error": "Coffee not found"}), 404

        item = conn.execute(
            "SELECT * FROM items WHERE id = ?",
            (item_id,)
        ).fetchone()

    return jsonify(dict(item))


if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)