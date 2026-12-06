# Daily Journal

A simple daily journal app. Open it every day, write what happened, save it,
read old entries later.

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
  - `GET /` (`index`) shows today's writing box plus all past entries.
  - `POST /save` (`save`) stores what you wrote. Saving again the same day
    updates today's entry instead of making a second one.
  - Entries live in `journal.db`, a SQLite database — one file on your
    computer, no separate database server to install.
- `templates/index.html` — the page you see. The `{{ }}` bits are placeholders
  Flask fills in with real data (today's date, your entries).
- `requirements.txt` — the Python packages the app needs (just Flask for now).

## What's next

Ideas for later versions, one at a time:

- Mood meter: pick a mood (😀 🙂 😐 😞) when you save, see it next to entries.
- Search your old entries.
- A calendar view of which days you wrote.
- AI insights: read your entries and point out patterns (good weeks, things
  that keep coming up, streaks).
