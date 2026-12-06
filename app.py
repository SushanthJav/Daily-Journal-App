"""Daily Journal - v1.

A tiny journal app. One entry per day: write it, save it, read old ones.

Run it:
    python app.py
Then open http://127.0.0.1:5000 in your browser.
"""
import sqlite3
from datetime import date
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for

APP_DIR = Path(__file__).parent
DB_PATH = APP_DIR / "journal.db"

app = Flask(__name__)


def get_db():
    """Open a connection to the SQLite database file."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # lets us use row["content"] instead of row[1]
    return conn


def init_db():
    """Create the entries table if it doesn't exist yet."""
    with get_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS entries (
                id INTEGER PRIMARY KEY,
                entry_date TEXT UNIQUE NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT (datetime('now'))
            )
            """
        )


init_db()


@app.route("/", methods=["GET"])
def index():
    """Home page: today's writing box + all past entries, newest first."""
    today = date.today().isoformat()
    with get_db() as conn:
        rows = conn.execute(
            "SELECT entry_date, content FROM entries ORDER BY entry_date DESC"
        ).fetchall()
        today_row = conn.execute(
            "SELECT content FROM entries WHERE entry_date = ?", (today,)
        ).fetchone()
    return render_template(
        "index.html",
        entries=rows,
        today=today,
        today_content=today_row["content"] if today_row else "",
    )


@app.route("/save", methods=["POST"])
def save():
    """Save today's entry. Saving again the same day updates it."""
    today = date.today().isoformat()
    content = request.form.get("content", "").strip()
    if content:
        with get_db() as conn:
            conn.execute(
                """
                INSERT INTO entries (entry_date, content)
                VALUES (?, ?)
                ON CONFLICT(entry_date) DO UPDATE SET content = excluded.content
                """,
                (today, content),
            )
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
