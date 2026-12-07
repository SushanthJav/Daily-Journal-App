"""Daily Journal - v4, the book.

A tiny journal app that looks like a paper book: lined pages, 27 lines each
(25 on the first page, since the title and date take the top two lines),
handwriting font, two pages open at a time. When a page fills up, keep
typing and the words flow onto the next page — the book turns the page for
you. Flip back to read older days. One entry per day: write it, hit Done,
read old ones later.

A blank line starts a new page. That is the only rule.

Run it:
    python app.py
Then open http://127.0.0.1:5000 in your browser.
"""
import sqlite3
from datetime import date, datetime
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


def display_date(iso_day):
    """'2026-12-06' -> '12 06 26 Sunday', like the top of a journal page."""
    return datetime.strptime(iso_day, "%Y-%m-%d").strftime("%m %d %y %A")


def init_db():
    """Create the entries table if it doesn't exist yet.

    Adds a title column to older databases that were made before titles
    existed, so nothing already written is lost.
    """
    with get_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS entries (
                id INTEGER PRIMARY KEY,
                entry_date TEXT UNIQUE NOT NULL,
                title TEXT NOT NULL DEFAULT '',
                content TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT (datetime('now'))
            )
            """
        )
        cols = [row[1] for row in conn.execute("PRAGMA table_info(entries)")]
        if "title" not in cols:
            conn.execute("ALTER TABLE entries ADD COLUMN title TEXT NOT NULL DEFAULT ''")


init_db()


@app.route("/", methods=["GET"])
def index():
    """Home page: the book, opened on today, plus the list of all entries."""
    today = date.today().isoformat()
    with get_db() as conn:
        rows = conn.execute(
            "SELECT entry_date, title, content FROM entries ORDER BY entry_date DESC"
        ).fetchall()
    by_date = {row["entry_date"]: row for row in rows}
    today_row = by_date.get(today)

    # The book's days: today first (editable), then every older day.
    days = [
        {
            "date": today,
            "display": display_date(today),
            "title": today_row["title"] if today_row else "",
            "content": today_row["content"] if today_row else "",
            "editable": True,
        }
    ]
    for row in rows:
        if row["entry_date"] == today:
            continue
        days.append(
            {
                "date": row["entry_date"],
                "display": display_date(row["entry_date"]),
                "title": row["title"],
                "content": row["content"],
                "editable": False,
            }
        )
    return render_template(
        "index.html",
        entries=rows,
        days=days,
        today=today,
        saved=request.args.get("saved") == "1",
    )


@app.route("/save", methods=["POST"])
def save():
    """Save today's entry. Saving again the same day updates it."""
    today = date.today().isoformat()
    title = request.form.get("title", "").strip()
    content = request.form.get("content", "").strip()
    if content:
        with get_db() as conn:
            conn.execute(
                """
                INSERT INTO entries (entry_date, title, content)
                VALUES (?, ?, ?)
                ON CONFLICT(entry_date) DO UPDATE SET
                    title = excluded.title,
                    content = excluded.content
                """,
                (today, title, content),
            )
    return redirect(url_for("index", saved="1"))


if __name__ == "__main__":
    app.run(debug=True)
