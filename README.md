# Daily Journal

A daily journal that looks like a paper book. Open it every day, write what
happened, save it, flip back and read old days later.

The book opens on today: two plain pages side by side, the title centered
on the top line and the date on the line below it, then one blank line
before the writing starts, handwriting font. Each
page holds 26 lines and never scrolls — the first page gives you 24, since
the title and date take the top two lines and one blank line sits between
the date and the writing. Pages without a title start one line lower too,
so no writing hugs the top edge. When a page fills up, keep
typing and your words flow onto the next page — the book turns the page
for you, and the page bends as it turns, like a real page. When you
turn a page forward, the words you were reading get covered bit by
bit as the sheet swings over them, and only then give way to the new
page. When you turn back, it is the mirror image: the page you are
going back to is uncovered bit by bit, left to right, as the sheet
lifts away from it — words, date, and title alike — it never pops in
all at once after the turn. The dark spine in the middle stays put
through the whole turn, on either side. Previous sits
at the bottom left, Next at the bottom right, and
a dark fold runs down the middle like a real book's spine.
Keep writing across as many pages as you want — there is no limit, so one
day can be 1 page and another day 10 pages. **Next** turns the page with
a flip, **Previous** goes back. The title and date only live on the first
page; every page after that is all writing space, like the second page.
**Next** from a page you have written on opens a fresh blank spread to
keep going. **Previous** from today's first page takes
you to yesterday, and older days before that, read-only. Tomorrow's page
only shows up once you hit **Done with today's entry** — it is always just
the next day, never further ahead, and when that day comes, the day after
it shows up the same way. **Done with today's entry** saves the whole day
and says Done! A previous day's entry can be edited too: **Edit the entry**
sits next to its date — click it, add more, and its pages re-flow just
like today's, with no page limit. **Save this entry** saves it and puts it
back to read-only; **Cancel** drops the unsaved changes.

Bullet lists: **Ctrl+Shift+8** turns the line the cursor is on into a
bullet point (`●`, big and easy to see), already indented under the line
above it like a real list. **Enter** on a bullet makes a
new bullet below it at the same indent, and **Enter** on an empty bullet takes the bullet
away. **Backspace** at the start of a bullet takes the bullet away.
**Tab** indents a bullet one level deeper (so `●`
becomes `○`, then `■`), and it works even on a full page; **Shift+Tab** outdents it. Bullets
are just text, so they save and reload like any other writing.

Journals live in a panel on the left: a slim rail with an arrow on its right
edge. Click the arrow and the panel slides open, pushing the book to the
side. There is one journal called "default" to start; make more with
**+ New journal** (up to five journals in all — at five, the button
goes quiet and clicking it does nothing), double-click a journal's
name to rename it, or delete one with the minus button
next to it (it asks first, and the last remaining journal cannot be
deleted). Each journal keeps its own entries, and the big heading at the top shows
the name of the journal you have open. The journal you are on has a slim
light-brown tab at its left edge, and hovering a journal only brightens
its name — no white background, so nothing looks like the active marking
but the tab. Under the journals sits a little glass calendar of
the month — dotted days have entries, and clicking one opens that
day in the book. Clicking a journal swaps the book
in place — the page never reloads, so switching never flickers or jumps.
The panel only closes when you click
the arrow — it stays open when you switch journals, because its state is
applied before the page paints.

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

## Online (Render + Supabase) — v23

The same code also runs on the internet, so you can open it from your
phone when you are away from your laptop.

- The entries live in a Supabase Postgres database instead of the
  `journal.db` file. The app picks which one to use from the
  `DATABASE_URL` setting: if it is there, it talks to Postgres; if it
  is not there, it uses the file on your laptop, exactly like before.
  So `python app.py` on your laptop still works the same way.
- On Render, the app is started with gunicorn instead of `python
  app.py`: build command `pip install -r requirements.txt`, start
  command `gunicorn app:app --bind 0.0.0.0:$PORT`, Free plan, and one
  environment variable, `DATABASE_URL`, pasted with the Supabase
  connection string (use the Session pooler one, since Render connects
  over IPv4 and the direct connection is IPv6-only). Every push to
  GitHub redeploys it automatically.
- The two databases ask questions almost the same way, except SQLite
  marks a blank with `?` and Postgres with `%s` — the app swaps those
  with a small `_ph()` helper, so the rest of the code never notices.

v24: the journal name at the top of the page is now red — a small test
of the loop, where a push to GitHub makes Render redeploy the site by
itself.

v25: the journal name is back to the cream shade it had before
(#f5ead9) — the red was only a test.

v26: the writing on the pages — title, date, and page text — now uses
the Naturalist font (by FreshTypeINK, free for personal use), which
looks much closer to real handwriting than Caveat. It is not on
Google Fonts, so it is embedded in the page itself as base64 inside
the @font-face rule — the font file is binary, and the GitHub push
tool only takes text files, so embedding keeps the font with the code
instead of a separate file. Everything around the book (journal names
in the panel, Previous/Next, the page label, Done) still uses Caveat.
Naturalist only comes in one weight, so the title and date are no
longer bold — the font is already thick on its own, and asking the
browser to fake bold would blur the letters. The bullet dots (● ○ ■)
are not in this font, so they still come from the system font, like
they did with Caveat.

v27: deleting from a page now pulls the words after it back up, so
the pages stay full and flowing — before, deleting left a gap and you
had to copy words over from the next page by hand. It takes as much
as fits (the same binary-search trick the typing overflow uses, in
reverse), and a page that empties is taken out so the page after it
slides up into its place.

v28: words never split across pages anymore — if a word doesn't fit
on a page, the whole word moves to the next page instead of being cut
in half ("tut" | "oring"). Works both ways: typing past the bottom of
a page moves the whole word over, and deleting pulls whole words back
up (and finishes a word that was split by an earlier version). A giant
spaceless run like a pasted link still splits by characters, the way a
browser would, so the pages keep flowing.

v29: journals are capped at five — at five, **+ New journal** goes
quiet and the server refuses a sixth. Each journal row gets a minus
button that deletes the journal and all its entries after asking
first; the last remaining journal cannot be deleted, and deleting
the one you are reading opens the first remaining one. The
"default" journal is only created when no journals exist at all, so
a deleted default stays deleted after a restart.

v30: the rename pencil is gone — double-click a journal's name (or
anywhere on its row) to rename it. Enter or clicking away saves in
the background; Escape cancels. Renaming the journal you are
reading now updates the big heading right away too.

v31: a little glass calendar sits under the journals in the
panel, showing one month at a time in seven equal columns. Days
with entries get a dot, today is filled in peach, and the day
open in the book gets a ring. Click a dotted day (or today) to
open it in the book; the arrows flip months, never past the
current one.

v32: the journals panel is wider (320px) and the calendar
stretches to the bottom of it. Spacing is even throughout: the
same gap between every panel section, week rows of equal height,
and the same small gap between every calendar cell.

v33: the panel is 280px wide, and the space around the book is
even: the gap between the panel and the book's left side always
matches the gap between the book's right side and the edge of
the page.

v34: the calendar's spacing never changes when you add or
delete a journal. Instead, more dates flow in: the named month
first, then as many dates from the next month as fit in the
space left. Delete a journal and extra dates appear; add one
and the last rows drop away.

v35: v34's spacing still stretched on the live site, so the
calendar now sizes every cell explicitly — each day is set to
the exact column width, rows to match — and recounts its rows
whenever its space changes for any reason. On phones the
journals drawer is nearly solid now, and pages are never
cached, so updates always show up right away.

v37: the calendar scrolls like the Windows one now — no more
month arrows. Scroll up or down and the weeks flow by; the
month name at the top updates the moment a new month's 1st
reaches the top row, and dates from the other month on screen
sit dulled so the two months are easy to tell apart.

v38: fixes v37 on the live site — the panel was stretching
to fit the calendar's full height, so the page scrolled
instead of the calendar and the month title never updated.
One CSS line (the panel may now shrink to the book's height)
gives the calendar its bounded scroll area back.

v39: v38's fix wasn't enough — the panel still stretched.
It now has a hard height cap (the window height minus the
page padding), so the calendar truly scrolls inside its box:
cursor over the calendar scrolls the dates, cursor outside
scrolls the page. The panel also sticks in place while the
page scrolls.

v40: the month title was flipping one row late (the calendar
opened saying November with December's dates dulled). A
rounding fix makes the title flip exactly when a month's 1st
reaches the top row.

v41: today's peach highlight is now perfectly centered in
its cell, and the Journals panel scrolls up with the page
instead of staying pinned in place.

v42: the Journals panel now ends exactly at the bottom of
the notebook, and the calendar shows as many dates as fit
that height — same spacing, just more weeks on screen.

v43: fixed v42 stretching the page tall instead of fitting
the panel to the book — bottoms aligned, calendar scrolling
inside its box again.

v44: today's highlight is a rounded square centered on the
date instead of a circle.

v45: the date numbers themselves are now ink-centered in
their cells (the handwriting font's digits sat off-center),
so today sits dead-center in its square.

v48: clicking any past date in the calendar goes to that
day — its entry if it has one, or a blank page with a
"Write this entry" button if it doesn't, so missed days
can be filled in. Future dates stay locked.

v49: the app opens on a dashboard home page now (the book
moved to /journal; old /?journal= links still work). The
dashboard is piece 1 of the wellness-hub redesign:
futuristic warm-amber glass widget cards on a bento grid —
different sizes, always tiling flush. Cards so far:
today's entry, journal streak ring, entries this month,
total words, and a quote from a past entry. "Edit layout"
lets you drag cards around and cycle each card's size; the
layout is remembered in the browser. The book page has a
home icon in the top-right corner to get back. Water,
training, mood, and food cards come in later pieces, and
the book's dark re-skin is still to come.

v50: the dashboard looks plainer and more like a real app
now — the page frame went neutral and only the journal
widgets keep the amber theme. "Edit layout" opens a widget
tray: drag or tap widgets to put them on your home screen,
remove any card with its ✕, and resize cards by dragging
their corner (rectangles and squares only, snapping to the
grid). New optional widgets: this week, longest streak,
and total entries; total words starts hidden in the tray.

v51: the top bar went back to the v49 pill tabs — brand
with the amber "Journal", pill tabs on the right, dashed
Edit layout pill — on v50's plain neutral frame.

v52: editing works like iOS now. No more Edit layout
button: double-click (or long-press) any widget and the
cards start jiggling, the widget tray opens, and you can
remove, add, rearrange, and resize — resizing is dragging
a card's bottom-right corner, bigger or smaller. Done (or
Esc) finishes.

v53: the edit controls look like iOS's now — delete is a
gray minus circle on the card's top-left corner, and the
resize grip is a curved pill on the bottom-right corner.

v54: small fix — the streak card's ring shrinks at the
smallest size so its bottom line doesn't clip.

v55: click the background to finish editing (keeps your
changes). The tray now has Cancel — undoes everything
from this edit session — and "Return to default", which
restores the stock home screen.

## How the code works

- `app.py` — the whole app. It uses Flask, a small Python web framework.
  - `GET /` (`dashboard`) shows the home dashboard: journal
    cards computed from the saved entries by `dashboard_stats`
    (streak, month count, word totals, a random past-entry
    quote, today's status). `GET /journal` (`index`) opens the
    book on today, with every older day loaded behind it so you
    can flip back and read them. Tomorrow's page is only in
    there once today has been saved with Done.
  - `GET /api/journal/<id>` (`journal_data`) returns one journal's days as
    JSON, so clicking a journal swaps the book in place without reloading
    the page.
  - `POST /save` (`save`) stores today's title and all its pages, joined
    with blank lines. Saving again the same day updates today's entry
    instead of making a second one. After saving it sends you back with
    `?saved=1`, which shows the "Done!" message. An edited previous day
    sends its own date (`entry_date`) instead, so it updates that day.
  - Entries live in `journal.db`, a SQLite database — one file on your
    computer, no separate database server to install. The `title` column
    was added later; `init_db` adds it to older databases automatically
    so nothing already written is lost. Online, the same entries live in
    Supabase Postgres instead (see "Online" above); `init_db` creates
    the same two tables there the first time the app starts.
- `templates/index.html` — the page you see: the book, the flip animation,
  and the journals panel on the left. The `{{ }}` bits are placeholders
  Flask fills in with real data (today's date, your entries, your journals).
  - The JavaScript keeps one list of pages per day. A blank line in your
    writing splits one page from the next.
  - The flip is a sheet in two halves (the half by the spine, and the
    outer half) with two faces each (the page turning, and the page it
    lands on). The half by the spine swings around the spine while the
    outer half curls around a fold in the middle, so the page bends like
    a real page. The real pages swap underneath, mid-flip.
- `requirements.txt` — the Python packages the app needs: Flask, plus
  gunicorn (the server that runs the app online) and psycopg (the
  Postgres driver for the online database).

## What's next

Ideas for later versions, one at a time:

- Mood meter: pick a mood (😀 🙂 😐 😞) when you save, see it next to entries.
- Search your old entries.
- A calendar view of which days you wrote.
- AI insights: read your entries and point out patterns (good weeks, things
  that keep coming up, streaks).

v56: two small edit-mode fixes — releasing a resize drag
outside the card no longer finishes editing, and tapping
a tray chip to add a widget no longer exits edit mode.

v57: resizing feels smooth — the card stretches and
squeezes with your pointer, and when you let go it glides
to the nearest size (past halfway grows, before halfway
shrinks back) instead of snapping.

v58: the resize tipping point is exactly halfway between
two sizes now (it was a few pixels past halfway before).

v59: widgets can't shrink below the smallest size
anymore, and small cards compact their text so nothing
spills out.

v60: widgets show more as they grow and less as they
shrink — extra stats (week dots, words today, longest
entry, goal progress, and more) fade in smoothly at
bigger sizes and away at smaller ones, with no text
overlap while resizing.

v61: big widgets fill their space — larger type and
ring at big sizes, plus extra content (last-14-days
strip, goal bar, per-week bars, day-letter dots) at
the largest sizes instead of empty card.

v62: the biggest widgets spread out — ring left with
stats right on the streak card, two columns on today's
entry, and bigger dots/bars/buttons, so big cards look
full instead of empty on one side.

v63: the streak widget shows the actual days written —
a mini calendar of the current month at large sizes
(bright days have entries) and a last-30-days strip at
the biggest size.

v64: fixed overlapping text on the big streak card
(the calendar now fits its space) and filled the empty
middle of tall today's-entry cards.

v65: fixed the remaining overlaps on big cards (dots on
calendar letters, streak line on the date, garbled 2x2
calendar, clipped "day streak") and put the tall
today's-entry button back at the bottom.

v66: rebuilt the biggest cards' layouts with named grid
areas so no block can overlap another (the calendar was
still painting over its neighbours).

v67: small fix so the strip and goal bar attach to
their named areas reliably.

v68: the streak calendar rows now have a minimum height
so they can't collapse into stacked digits at wide
sizes.

v69: restructured the wide streak card so the full
month calendar fits (longest line moved up, strip label
beside its strip, calendar rows clip cleanly).

v70: fixed the wide calendar collapse for real — the
ring column was eating the calendar's height; it is
smaller now and the calendar row has a protected floor.

v73: removed an old style block that was overriding the
wide streak layout and squeezing the calendar (found
with a temporary on-page measurement).

v74: today's date highlight on the streak calendar is
now drawn inside its cell, so it never looks cut off
at the calendar's edge.

v75: the wide entries card fills its space — progress on
the left, days-left, week dots and tall per-week bars on
the right.

v76: the other number cards (words, this week, longest,
total) now use two-column wide layouts too, and the
entries card's left side stretches over the full height.

v77: wide number cards polished — full-height divider,
week dots spread across the column, bigger numbers.

v78: tall number cards spread over the full height,
and the wide divider is one unbroken line.

v79: half-width tall widgets fill their width too —
two-column number cards, full-width streak calendar,
two-column today's entry.

v80: the half-width streak card's calendar now fits
every week of the month without clipping.

v81: the dashboard wears the inadiz look — glowing
amber glass cards, stitched borders, dark text on
bright amber, warm brown page.

v82: the v81 re-skin was reverted the same day —
back to the v80 look.

v83: freecode-style redesign integrated properly —
espresso page, amber glass faces (dial, prompt,
wave, pills, flame) at every widget size.

v87: dashboard is now the freecode version exactly
(faces, Arial, art, words) with resizing fixes so
the faces work at every widget size.
