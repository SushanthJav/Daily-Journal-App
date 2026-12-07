# Daily Journal

A daily journal that looks like a paper book. Open it every day, write what
happened, save it, flip back and read old days later.

The book opens on today: two plain pages side by side, the title centered
on the top line and the date on the line below it, handwriting font. Each
page holds 27 lines and never scrolls — the first page gives you 25, since
the title and date take the top two lines. When a page fills up, keep
typing and your words flow onto the next page — the book turns the page
for you. Previous sits at the bottom left, Next at the bottom right, and
a dark fold runs down the middle like a real book's spine.
Keep writing across as many pages as you want — **Next** turns the page with
a flip, **Previous** goes back. **Previous** from today's first page takes
you to yesterday, and older days before that, read-only. After today's last
page comes tomorrow's page, with tomorrow's date — it stays locked until it
is that day. **Done with today's entry** saves the whole day and says Done!

Journals live in a panel on the left: a slim rail with an arrow on its right
edge. Click the arrow and the panel slides open, pushing the book to the
side. There is one journal called "default" to start; make more with
**+ New journal**, and rename any of them with the pencil next to its name.
Each journal keeps its own entries, and the big heading at the top shows
the name of the journal you have open.

One rule: a blank line starts a new page. So press Enter once for a new line,
Enter twice to start a fresh page.

## Run it

You need Python 3.11 or newer.

```sh
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000 in your browser.

## How the code works

- `app.py` — the whole app. It uses Flask, a small Python web framework.
  - `GET /` (`index`) opens the book on today, with every older day loaded
    behind it so you can flip back and read them.
  - `POST /save` (`save`) stores today's title and all its pages, joined
    with blank lines. Saving again the same day updates today's entry
    instead of making a second one. After saving it sends you back with
    `?saved=1`, which shows the "Done!" message.
  - Entries live in `journal.db`, a SQLite database — one file on your
    computer, no separate database server to install. The `title` column
    was added later; `init_db` adds it to older databases automatically
    so nothing already written is lost.
- `templates/index.html` — the page you see: the book, the flip animation,
  and the journals panel on the left. The `{{ }}` bits are placeholders
  Flask fills in with real data (today's date, your entries, your journals).
  - The JavaScript keeps one list of pages per day. A blank line in your
    writing splits one page from the next.
  - The flip is a sheet with two faces (the page turning, and the page it
    lands on) that rotates around the book's spine. The real pages swap
    underneath, mid-flip.
- `requirements.txt` — the Python packages the app needs (just Flask for now).

## What's next

Ideas for later versions, one at a time:

- Mood meter: pick a mood (😀 🙂 😐 😞) when you save, see it next to entries.
- Search your old entries.
- A calendar view of which days you wrote.
- AI insights: read your entries and point out patterns (good weeks, things
  that keep coming up, streaks).
