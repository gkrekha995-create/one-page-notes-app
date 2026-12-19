from flask import Flask, jsonify, request, render_template
import sqlite3
from pathlib import Path

app = Flask(__name__)
DB_PATH = Path(__file__).with_name("notes.db")


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/notes", methods=["GET"])
def get_notes():
    with get_db_connection() as conn:
        rows = conn.execute(
            "SELECT id, text, created_at FROM notes ORDER BY id DESC"
        ).fetchall()
    return jsonify([dict(row) for row in rows])


@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json(silent=True) or {}
    note_text = data.get("text", "")
    if not isinstance(note_text, str) or not note_text.strip():
        return jsonify({"error": "Note cannot be empty."}), 400

    with get_db_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO notes (text) VALUES (?)", (note_text.strip(),)
        )
        conn.commit()
        row = conn.execute(
            "SELECT id, text, created_at FROM notes WHERE id = ?",
            (cursor.lastrowid,)
        ).fetchone()

    return jsonify(dict(row)), 201


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
