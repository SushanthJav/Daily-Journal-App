"""Daily Journal - v88, the book (and now a dashboard).

A tiny journal app that looks like a paper book: plain pages, 26 lines each
(24 on the first page, since the title and date take the top two lines and
one blank line sits between the date and the writing), handwriting font,
two pages open at a time. Pages without a title start one line lower too,
so no writing hugs the top edge. When a page fills up, keep typing and
the words flow onto the next page — the book turns the page for you, and
the page bends as it turns, like a real page, instead of flipping like a
stiff board. Flip back to read older days. When you turn a page
forward, the words you were reading get covered bit by bit as the
sheet swings over them, and only then give way to the new page. When
you turn back, it is the mirror image: the page you are going back to
is uncovered bit by bit, left to right, as the sheet lifts away from
it — words, date, and title alike — it never pops in all at once
after the turn. The dark spine in the middle stays put through the
whole turn, on either side. Write as many pages as you want
in a day — there is no limit. Tomorrow's page only shows up once today
has been saved with Done, and it is always just the next day, never
further ahead. One entry per day per journal: write it, hit Done, read
old ones later. A previous day's entry can be edited too: "Edit the
entry" sits next to its date, and saving it puts it back to read-only.

Bullet lists: Ctrl+Shift+8 turns the line the cursor is on into a bullet
("      ● ", big and easy to see, already indented under the line above
it like a real list). Enter on a bullet makes a new bullet below
it at the same indent; Enter on an empty bullet takes the bullet away. Backspace at the
start of a bullet takes the bullet away. Tab indents a bullet one level
deeper ("            ○ ", then "                  ■ "); Shift+Tab outdents it. A bullet
indent/toggle is a reformat of one line, never a new line, so the
page-cap logic never undoes it, even on a full page. Bullets are just
text, so they save and reload like any other writing.

Journals live in a panel on the left: one called "default" to start, and
you can make more — up to five journals in all. Double-click a
journal's name to rename it. The
"+ New journal" button stops working once you have five. A minus
button next to each journal deletes it (and its entries), after
asking first; the last remaining journal cannot be deleted, so the
book always has somewhere to open. The journal you are on has a slim
light-brown tab at its left edge, and hovering a journal only brightens
its name — there is no white background anywhere, so nothing looks like
the active marking but the tab. Under the journals sits a little
glass calendar of the month: dotted days have entries, and
clicking one opens that day in the book. Clicking a journal swaps the book in
place — the page never reloads, so switching never flickers or jumps.
A blank line starts a new page. That is the only rule. The panel only
closes when you click its arrow.

Run it:
    python app.py
Then open http://127.0.0.1:5000 in your browser.

v23: the app can also live online. If the DATABASE_URL setting is
there (a Postgres address, like the one Supabase gives you), the app
talks to that database instead of the journal.db file on your laptop.
If DATABASE_URL is not set, nothing changes: it still uses the local
file, exactly like before. That way the same code runs on your laptop
(python app.py) and on a host like Render (which starts it with
gunicorn instead). The database words are the same in both places;
only the little ? markers in the questions become %s for Postgres.

v24: the journal name at the top of the page is now red. This was a
small test of the loop: fix the code, push it to GitHub, and Render
redeploys the site by itself.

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

v29: journals are capped at five. Once you have five, the
"+ New journal" button goes quiet — clicking it does nothing, and
the server refuses a sixth journal too, so the cap holds even if
the page is stale. Each journal row also gets a minus button that
deletes the journal and all its entries, after a confirmation; the
last remaining journal cannot be deleted. Deleting the journal you
are reading opens the first remaining one instead. The "default"
journal is now only created when the journals table is completely
empty, so a deleted default stays deleted after a restart.

v30: the rename pencil is gone. Double-click a journal's name (or
anywhere on its row) and the name turns into a text box, selected
and ready to type over; Enter or clicking away saves it in the
background, Escape cancels. Renaming the journal you are reading
also updates the big heading right away — before, the heading kept
the old name until you switched journals. Double-clicks on the
minus button or inside the rename box itself don't count.

v31: a little calendar now sits under the journals in the panel —
a glass card (translucent, blurred backdrop, soft border) showing
one month at a time in seven equal columns of square cells. Days
with entries get a dot, today is filled in peach (the Done
button's color), and the day open in the book gets a ring.
Clicking a dotted day (or today) opens that day in the book; the
arrows flip months, never past the current one. The calendar's
"today" is the book's today (the editable day), so the two always
agree, and it redraws whenever the book does — page turns,
journal switches, and saves included.

v32: the journals panel is wider (320px open, up from 248px) so
the calendar fits comfortably, and the calendar now stretches
all the way to the bottom of the panel. The panel's sections sit
in a column with the same 1rem gap between each, and inside the
calendar the week rows are all the same height with the same 4px
gap everywhere — each day stays a round cell, centered in its
row. The phone drawer matches the new width.

v33: the panel is a little narrower again (280px) and the space
around the book is now truly even. The page puts the same 1rem
gap between the panel and the book's area as the 1rem padding at
its right edge, and the book centers in the space that's left —
so the gap between the panel and the book's left side always
equals the gap between the book's right side and the edge of
the page. The book also caps at the width of its area instead
of 96vw, so it can never crowd the panel on a narrower window.

v34: the calendar's days no longer stretch or squeeze when the
journal list grows or shrinks. Every cell keeps the same square
size and the same gap; instead, the calendar shows as many week
rows as fit — the named month first, then dates from the next
month flowing in below (with a day or two of the month before
completing the first week at the top, dimmed). Add a journal
and the last rows drop away; delete one and more dates appear.
The spacing itself never changes. The row count also follows
window resizes.

v35: v34's fixed spacing did not hold up on the live site — the
browser still stretched the calendar rows taller than the
columns were wide, so the spacing changed with the panel height
after all, and today's peach circle spilled into its neighbors.
The calendar now sizes every cell explicitly in the script
(height set to the exact column width, row height set to match,
cells pinned to the top of their rows), so there is nothing
left for the layout to stretch. A ResizeObserver recounts the
rows whenever the calendar's space changes for any reason — the
new-journal form opening, a rename box, fonts settling, a
resize — so the count is never stale. On phones the journals
drawer is now nearly solid, so the book's words no longer bleed
through it. And pages are sent with Cache-Control: no-store, so
a new version always shows up on the next load instead of the
browser serving a stale copy.

v37: the calendar now scrolls like the Windows calendar
instead of flipping months with arrows. Weeks flow
continuously in a scrollable area that snaps week by week;
the month title at the top follows the scroll, flipping to a
new month the moment that month's 1st reaches the top row.
Dates in the titled month are full brightness while dates
from the neighboring months sit dulled, so the two months on
screen are easy to tell apart. The rendered range grows as
you scroll toward either end, and when the book moves to a
different day its week scrolls into view. Uniform spacing is
kept: every row is one cell tall, every gap the same 4px.

v38: v37's scrolling calendar did not scroll on the live
site — the panel grew to fit all 61 rendered weeks, so the
whole page scrolled instead of the calendar's inner area, the
title stayed stuck on the first rendered month, and the
calendar never opened on the current month. The cause was
one missing line: the sidebar, as a flex item, refused to
shrink below its content height. It now has min-height: 0,
so the panel stays at the book column's height, the
calendar's scroll area gets a bounded height, and the
scrolling, title flips, and bright/dulled split work as
built in v37.

v39: v38's min-height fix was not enough — a stretched flex
item in an auto-height row still sizes to its content, so the
panel kept growing to fit all 61 weeks and the page kept
scrolling. The panel now has a hard height cap (viewport
minus the page's vertical padding), which bounds the
calendar's scroll area for real: dates scroll inside their
box, the title flips, and the calendar opens on the current
month. The panel is also sticky, so it stays on screen while
the page scrolls on short windows, and scrolling inside the
calendar no longer chains to the page at the range's end.

v40: the month title flipped one row late on the live site
(opening on the previous month's name with the current
month's dates dulled). The top-row calculation used floor on
a fractional scroll offset that can land a hair under the
row boundary; it now rounds to the nearest row, so the title
flips exactly when a month's 1st reaches the top row.

v41: two polish fixes from Sushanth's screenshot. Today's
peach highlight sat off-center; it is now drawn by a centered
pseudo-element circle, dead-center in its cell. And the
Journals panel no longer sticks in place while the page
scrolls — it scrolls up with everything else (the height cap
that bounds the calendar stays).

v42: the Journals panel's bottom now lines up with the bottom
of the notebook. The page layout became a grid — the panel
spans the title, banner, and book rows — so the panel ends
exactly where the book ends, and the calendar shows as many
week rows as fit that height (cell size and spacing unchanged;
more or fewer dates visible at a time). The grid span also
replaces the old viewport height cap as the thing bounding
the calendar's scroll area.

v43: v42 aligned the bottoms the wrong way — the panel's
contents pushed the grid rows taller, ballooning the page
and pushing the book far down. The panel now has size
containment, so its height comes only from the rows it
spans (title + book): the bottoms align with the book in
its normal place, and the calendar scrolls inside the
panel again.

v44: today's highlight is now a rounded square filling its
cell (hover and the open-day ring match), centered on the
date — the old circle read as off-center against the
handwriting font's digits.

v45: the digits themselves were the off-center part — the
handwriting font gives them uneven side bearings, so the ink
sat right of the cell's center. Each date number (and weekday
letter) is now measured and nudged so its ink is dead-center
in its cell, inside the rounded square.

v46: fixes the ink-offset sign (canvas reports the left ink
edge as a distance going left from the origin), loads both
font weights explicitly before re-centering, and temporarily
reports the raw ink metrics in the page title so the fix can
be verified from outside.

v47: removes the temporary diagnostic; the ink-centering
fix stays.

v48: every past date in the calendar is clickable. Clicking
a date goes to that day's entry; a past day with no entry
opens a blank page ("No entry for this day yet") with a
"Write this entry" button, so a missed day can be filled
in. The blank day only becomes a real entry (and earns its
calendar dot) when saved; leaving it still empty drops it.
Future dates stay locked and dimmed. Calendar clicks now
also keep whatever is on screen before switching days.

v49: the app opens on a dashboard home page now, and the
book lives at /journal. The dashboard is the first piece of
Sushanth's wellness-hub redesign: futuristic warm-amber
glass widget cards on a bento grid — different sizes, but
always tiling flush with even gaps. This first piece has
the journal cards only (writing-streak ring, entries this
month, total words, a quote from a past entry, and a today
card that opens the book); water, training, mood, and
food cards come in later pieces. An Edit layout mode lets
you drag cards into a new order and cycle each card's size
(1x1, 2x1, 1x2, 2x2 grid units); the layout is remembered
in the browser. The book itself is unchanged for now —
its dark futuristic re-skin is a later piece. Old links
like /?journal=2 still work: they hop over to the book.

v50: the dashboard frame went plain and neutral (the
all-amber page looked too AI-generated); only the journal
widgets keep the amber glass theme, flatter. Edit layout
gained a widget tray: drag or tap tray widgets to add
them, an x button removes a card back to the tray, and
cards resize by dragging their corner (rectangles and
squares only, 1-4 wide, 1-2 tall). New optional widgets:
this week, longest streak, total entries. Total words
starts hidden in the tray.

v51: the top bar went back to the v49 pill tabs (brand
with the amber "Journal", pill tabs pushed right, dashed
Edit layout pill) on v50's neutral frame.

v52: editing feels like iOS now. The Edit layout button
is gone: double-click (or long-press) any widget to enter
edit mode, where the cards jiggle gently, the tray opens,
and a Done button (or Esc) exits. The resize button is
gone too: drag a card's bottom-right corner grip bigger
or smaller and it snaps to the grid.

v53: the edit-mode controls now look like iOS's: the
delete button is a gray circle with a minus sitting on
the card's top-left corner, and the resize grip is a
curved pill hugging the bottom-right corner.

v54: the streak card shrinks its ring at the smallest
size so its bottom line no longer clips.

v55: finishing an edit session works three ways now.
Clicking the bare background (or Esc) keeps the changes.
The tray's Done button became Cancel: it undoes
everything changed since edit mode opened. A "Return to
default" button next to it restores the stock home
screen (today, streak, entries, quote; the rest back in
the tray).

v56: two edit-mode papercuts fixed: releasing a resize
drag outside the card no longer counts as a background
click, and tapping a tray chip no longer exits edit mode.

v57: resizing is smooth now. Dragging a corner lifts the
card out of the grid and it stretches/squeezes with the
pointer over a dashed ghost; on release the halfway rule
picks the size (past halfway settles bigger, before
halfway settles back) and the card glides into place
instead of snapping.

v58: the halfway tipping point is now the true midpoint
between two sizes (it sat a few pixels past halfway
before, because the grid gap was counted twice).

v59: widgets can no longer be resized below the smallest
size (1x1) — the drag stops there — and the today/quote/
entries cards compact their content at 1x1 so nothing
spills out.

v60: widgets show more as they grow and less as they
shrink. Each card has detail tiers (small / medium /
large); during a resize drag the tier follows the live
size past each midpoint and detail lines fade/slide in
or out smoothly, so text never overlaps or pops.
dashboard_stats() gained the extra numbers the tiers
show (words today, week pattern, longest entry, journal
count, first entry, streak goal percent, month days
left).

v61: big widgets use their space. Typography and the
streak ring scale up at large sizes, and an extra-large
tier (3x2 / 4x2) adds filling content: a last-14-days
strip and goal bar on the streak card, month progress
on today's entry, per-week bars on entries, day letters
under the week dots, and more. No more vast empty
cards.

v62: the biggest cards (3x2 / 4x2) now use their full
width: the streak card puts the ring on the left with
its stats stacked on the right, today's entry splits
writing and month progress into two columns, details
(dots, strips, bars, buttons) render bigger, and the
number cards spread their content out — so a big widget
reads big instead of huddling in one corner.

v63: the streak widget shows the actual days written —
a mini calendar of the current month (filled days have
entries, today is ringed) at large sizes, and a
last-30-days strip at extra-large.

v64: layout fixes from Sushanth's screenshots — the
streak calendar no longer overlaps the lines around it
(it flexes to fit its space, detail caps raised, the
30-day strip is one row), and tall today's-entry cards
fill their middle with streak/month details and week
dots instead of sitting empty.

v65: second round of overlap fixes from live testing —
big-card blocks get explicit grid rows (auto-placement
was stacking the week dots on the calendar letters and
the streak line on the date), the 2x2 streak calendar
gets a compact stack that fits, the ring column no
longer clips at the bottom, the calendar fills the
right column's width, and tall today's-entry keeps its
button at the bottom.

v66: biggest cards use named grid areas — every block
owns a named area and stretches to it, so the calendar
can no longer paint over the lines around it and the
streak/month line stays in its own column.

v67: the strip and goal-bar blocks got explicit classes
so their named areas attach reliably.

v68: calendar rows get a height floor (and the ring
column shrank a little) so the month calendar can never
collapse into stacked digits at wide sizes.

v69: streak wide layout restructured — the longest line
shares the title row, the last-30 label sits beside its
strip, and calendar rows clip inside their own box, so
the full month always fits at wide sizes.
"""
import calendar as _calendar
import hashlib
import hmac
import os
import secrets
import time
import random
import re
import sqlite3
import struct
import zlib
from datetime import date, datetime, timedelta
from pathlib import Path

from flask import (Flask, Response, jsonify, redirect, render_template,
                   request, session, url_for)

APP_DIR = Path(__file__).parent
DB_PATH = APP_DIR / "journal.db"

# Where the entries live. On your laptop there is no DATABASE_URL, so the
# app uses the journal.db file, like always. On Render you set
# DATABASE_URL to the Supabase connection string, and the app uses that
# database instead — that is what keeps entries safe when the host
# restarts, because the host's own files get wiped on redeploy.
DATABASE_URL = os.environ.get("DATABASE_URL", "").strip()
USE_POSTGRES = bool(DATABASE_URL)

# The most journals one person can have. The "+ New journal" button
# stops at this many, and the server refuses any more, so the cap
# holds even from a stale page.
MAX_JOURNALS = 5

app = Flask(__name__)

# --- v117: login gate + security headers --------------------------------
# One shared password, set only in the host's settings (Render ->
# Environment -> JOURNAL_PASSWORD). It is never written in the code and
# never typed into chat. If JOURNAL_PASSWORD is not set, the gate stays
# OFF and the app behaves exactly as before — that way shipping this
# code can never lock Sushanth out before he sets the password, and
# removing the variable in Render is the instant rollback.
# SECRET_KEY signs the "you are logged in" cookie; set it on Render too
# (any long random string). The fallback below is for laptop use only.
# v228: never sign sessions with a known string. If SECRET_KEY is
# missing, use a fresh random key for this process only (a restart
# just logs everyone out) instead of a guessable fallback that
# would let anyone forge a "logged in" cookie.
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
app.config.update(
    MAX_CONTENT_LENGTH=1024 * 1024,  # v228: cap request bodies at 1 MB
    SESSION_COOKIE_HTTPONLY=True,          # JavaScript cannot read it
    SESSION_COOKIE_SAMESITE="Lax",         # not sent on cross-site posts
    SESSION_COOKIE_SECURE=bool(os.environ.get("RENDER")),  # https only online
    PERMANENT_SESSION_LIFETIME=timedelta(days=30),
)

_PUBLIC_ENDPOINTS = {"login", "robots_txt", "llms_txt", "static", "manifest",
                     "service_worker", "pwa_icon", "apple_touch_icon"}

# Simple in-memory throttle: 5 wrong tries from one address locks the
# login form for 5 minutes. Enough to stop guessing scripts cold.
_login_fails = {}  # ip -> [fail_count, locked_until_epoch]


def _gate_on():
    return bool(os.environ.get("JOURNAL_PASSWORD", ""))


@app.context_processor
def _inject_gate():
    # gate_on + saved settings (appearance class, name) for templates.
    try:
        settings = get_settings()
    except Exception:
        settings = dict(_SETTINGS_DEFAULTS)
    return {"gate_on": _gate_on(), "settings": settings}


@app.before_request
def _same_origin_posts():
    """v228 CSRF guard: a POST whose Origin/Referer names a
    different host is refused. SameSite=Lax already keeps the
    cookie off cross-site posts; this is the second lock. Requests
    with no Origin/Referer (curl, some same-origin fetches) pass —
    they still need the login cookie."""
    if request.method != "POST":
        return None
    from urllib.parse import urlparse
    for header in ("Origin", "Referer"):
        value = request.headers.get(header, "")
        if value:
            if urlparse(value).netloc != request.host:
                return jsonify(error="cross-site request refused"), 403
            return None
    return None


@app.errorhandler(404)
def _not_found(_err):
    return Response("not found", status=404, mimetype="text/plain")


@app.errorhandler(413)
def _too_large(_err):
    return Response("that was too large to save", status=413,
                    mimetype="text/plain")


@app.errorhandler(500)
def _server_error(err):
    # v228: log the detail server-side, show the visitor nothing
    # but a plain sentence (no stack traces, no paths).
    app.logger.exception("unhandled error: %s", err)
    return Response("something went wrong — try again", status=500,
                    mimetype="text/plain")


@app.before_request
def require_login():
    """Send everyone to /login first, unless already logged in."""
    if not _gate_on():
        return None  # No password set yet: gate off, nothing changes.
    if request.endpoint in _PUBLIC_ENDPOINTS:
        return None
    if session.get("logged_in"):
        return None
    # API calls expect JSON, not a login web page: answer 401 so the
    # page's JavaScript gets a clear signal instead of HTML.
    if request.path.startswith("/api/"):
        return jsonify(error="login required"), 401
    return redirect(url_for("login", next=request.full_path.rstrip("?")))


@app.route("/login", methods=["GET", "POST"])
def login():
    """The one password page. Wrong password: same page, no entry."""
    if not _gate_on() or session.get("logged_in"):
        return redirect(url_for("dashboard"))
    nxt = request.args.get("next", "/")
    if not nxt.startswith("/") or nxt.startswith("//"):
        nxt = "/"  # never bounce to some other site after login
    error = ""
    if request.method == "POST":
        ip = request.headers.get("X-Forwarded-For", request.remote_addr or "?")
        ip = ip.split(",")[0].strip()[:64]
        if len(_login_fails) > 10000:
            _login_fails.clear()  # v228: throttle table cannot grow forever
        fails, locked_until = _login_fails.get(ip, [0, 0])
        if time.time() < locked_until:
            error = "too many tries — wait a few minutes, then try again"
        else:
            given = request.form.get("password", "")
            # Compare hashes in constant time: the answer never leaks
            # how much of the password was right by timing.
            ok = hmac.compare_digest(
                hashlib.sha256(given.encode()).digest(),
                hashlib.sha256(
                    os.environ["JOURNAL_PASSWORD"].encode()).digest(),
            )
            if ok:
                _login_fails.pop(ip, None)
                session.clear()
                session["logged_in"] = True
                session.permanent = True  # stay logged in 30 days
                return redirect(nxt)
            fails += 1
            if fails >= 5:
                _login_fails[ip] = [0, time.time() + 300]
                error = "too many tries — wait a few minutes, then try again"
            else:
                _login_fails[ip] = [fails, 0]
                error = "that password didn't match — try again"
            time.sleep(0.5)  # slow down guessing, barely noticeable once
    return render_template("login.html", error=error, next=nxt)


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/robots.txt")
def robots_txt():
    """Tell search engines: this is a private journal, do not index it."""
    body = (
        "User-agent: *\n"
        "Disallow: /\n"
        "\n"
        "# today is a private, password-protected personal journal.\n"
        "# A short public description for language models is at /llms.txt\n"
    )
    return Response(body, mimetype="text/plain")


@app.route("/llms.txt")
def llms_txt():
    """Public, content-free summary for language models and crawlers.

    The app itself is private and password-protected; this file only
    describes what it is, never any journal or health data.
    """
    body = (
        "# today\n"
        "\n"
        "> today is a private personal homescreen for daily journaling "
        "and everyday wellbeing: water, books, workout, activity, "
        "food and mood, each as its own widget.\n"
        "\n"
        "The application is password-protected and intended for one "
        "person. There is no public content to index, quote or "
        "summarize beyond this description.\n"
        "\n"
        "## Pages\n"
        "\n"
        "- [Sign in](/login): password sign-in for the private app.\n"
        "- [Home](/): personal homescreen with journal, water, books, "
        "workout, activity, food and mood widgets (sign-in required).\n"
        "- [Journal](/journal): daily journal entries "
        "(sign-in required).\n"
        "- [Settings](/settings): name, goals and appearance "
        "(sign-in required).\n"
    )
    return Response(body, mimetype="text/plain")


# --- v185: PWA (installable home-screen app) ---------------------------
# Manifest, icons and the service worker are public (the browser asks
# for them before login). Icons are drawn here in code as PNGs so no
# binary files live in the repo: dark glass rounded square, white
# house, matching the dock/home mark. The service worker caches ONLY
# the icons + manifest; pages and API calls are always network-first
# and never cached, so it can never serve a stale page.

_icon_cache = {}


def _icon_png(size):
    if size in _icon_cache:
        return _icon_cache[size]

    def seg_dist(px, py, ax, ay, bx, by):
        dx, dy = bx - ax, by - ay
        t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy)
                         / (dx * dx + dy * dy)))
        cx, cy = ax + t * dx, ay + t * dy
        return ((px - cx) ** 2 + (py - cy) ** 2) ** 0.5

    # House outline in unit space: roof, walls, door.
    u = size / 512.0
    thick = 26 * u
    segs = [((128, 268), (256, 140)), ((256, 140), (384, 268)),
            ((168, 232), (168, 384)), ((344, 232), (344, 384)),
            ((168, 384), (344, 384)),
            ((228, 384), (228, 300)), ((284, 384), (284, 300)),
            ((228, 300), (284, 300))]
    segs = [((a[0] * u, a[1] * u), (b[0] * u, b[1] * u)) for a, b in segs]
    inset, radius = 36 * u, 104 * u
    rows = []
    for y in range(size):
        row = bytearray()
        for x in range(size):
            # Glass card: rounded rect, dark gradient, faint top light.
            cx = min(max(x, inset + radius), size - inset - radius)
            cy = min(max(y, inset + radius), size - inset - radius)
            inside = ((x - cx) ** 2 + (y - cy) ** 2) <= radius ** 2
            if inside:
                t = y / size
                r = int(44 - 26 * t); g = int(44 - 26 * t); b = int(50 - 30 * t)
                if y < inset + 3 * u:
                    r, g, b = 92, 92, 100
            else:
                r = g = b = 0
            for (ax, ay), (bx, by) in segs:
                if seg_dist(x, y, ax, ay, bx, by) <= thick / 2:
                    r = g = b = 245
                    break
            row += bytes((r, g, b))
        rows.append(b"\x00" + bytes(row))
    raw = b"".join(rows)

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    _icon_cache[size] = png
    return png


@app.route("/manifest.json")
def manifest():
    body = {
        "name": "today \u2014 daily journal",
        "short_name": "today",
        "description": "Your personal homescreen: journal, water, books, workout, food and mood.",
        "start_url": "/",
        "scope": "/",
        "display": "standalone",
        "orientation": "portrait",
        "background_color": "#000000",
        "theme_color": "#000000",
        "icons": [
            {"src": "/icons/icon-192.png", "sizes": "192x192",
             "type": "image/png", "purpose": "any maskable"},
            {"src": "/icons/icon-512.png", "sizes": "512x512",
             "type": "image/png", "purpose": "any maskable"},
        ],
    }
    import json as _json
    return Response(_json.dumps(body),
                    mimetype="application/manifest+json")


@app.route("/icons/icon-<int:size>.png")
def pwa_icon(size):
    if size not in (192, 512):
        return Response("not found", status=404)
    resp = Response(_icon_png(size), mimetype="image/png")
    resp.headers["Cache-Control"] = "public, max-age=604800"
    return resp


@app.route("/apple-touch-icon.png")
def apple_touch_icon():
    resp = Response(_icon_png(180), mimetype="image/png")
    resp.headers["Cache-Control"] = "public, max-age=604800"
    return resp


@app.route("/sw.js")
def service_worker():
    js = """
const CACHE = 'today-shell-v185';
const SHELL = ['/manifest.json', '/icons/icon-192.png',
               '/icons/icon-512.png', '/apple-touch-icon.png'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL))
    .then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(
    keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  // Pages, API and everything else: network only, never cached,
  // so the app can never show a stale page.
  if (e.request.method !== 'GET' || !SHELL.includes(url.pathname)) return;
  e.respondWith(caches.match(e.request).then(hit => hit || fetch(e.request)));
});
"""
    resp = Response(js, mimetype="application/javascript")
    resp.headers["Cache-Control"] = "no-cache"
    resp.headers["Service-Worker-Allowed"] = "/"
    return resp


@app.after_request
def add_security_headers(response):
    """Pages are never cached, and every reply carries the basic
    browser safety headers (the Dec 21 VibeDoctor fix, bundled in)."""
    if response.mimetype == "text/html":
        response.headers["Cache-Control"] = "no-cache, no-store"  # v222: Home Screen app never holds a stale page
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["X-Robots-Tag"] = "noindex, nofollow"
    response.headers["Permissions-Policy"] = (
        "camera=(), microphone=(), geolocation=()"
    )
    # Content-Security-Policy: only load things from this site, plus
    # Google Fonts. 'unsafe-inline' stays because the templates carry
    # their own <style>/<script> blocks and the book's embedded font.
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "script-src 'self' 'unsafe-inline'; "
        "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
        "font-src 'self' data: https://fonts.gstatic.com; "
        "img-src 'self' data:; "
        "connect-src 'self'; "
        "frame-ancestors 'none'; base-uri 'self'; form-action 'self'"
    )
    if os.environ.get("RENDER"):
        response.headers["Strict-Transport-Security"] = (
            "max-age=31536000; includeSubDomains"
        )
    return response


def _ph(sql):
    """Swap ? markers for %s when talking to Postgres.

    The two databases ask questions almost the same way, except SQLite
    marks a blank with ? and Postgres marks it with %s. The questions
    themselves never contain a ? or a %, so a plain swap is safe.
    """
    return sql.replace("?", "%s") if USE_POSTGRES else sql


def get_db():
    """Open a connection to the database.

    SQLite on your laptop (a file), Postgres online (an address).
    Either way you get a connection whose rows you read with
    row["content"], and a `with` block saves your work when it ends.
    """
    if USE_POSTGRES:
        import psycopg
        from psycopg.rows import dict_row

        return psycopg.connect(DATABASE_URL, row_factory=dict_row)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # lets us use row["content"] instead of row[1]
    return conn


def display_date(iso_day):
    """'2026-12-06' -> '12 06 26 Sunday', like the top of a journal page."""
    return datetime.strptime(iso_day, "%Y-%m-%d").strftime("%m %d %y %A")


def split_pages(content):
    """Split entry text into pages, the same way the browser does: a
    blank line starts a new page. Always returns at least two pages,
    and an even count, so the book opens as a spread."""
    parts = [] if content.strip() == "" else re.split(r"\n\s*\n", content)
    while len(parts) < 2:
        parts.append("")
    if len(parts) % 2 == 1:
        parts.append("")
    return parts


def _init_home_tables(conn):
    """Tables for the homescreen widgets (water, food, reading,
    body, mood). One row per day for the daily trackers, so logging
    again just adds to today's row. The same CREATE TABLE words
    work in SQLite and Postgres here because every column is plain
    TEXT or INTEGER and the day itself is the primary key."""
    conn.execute(
        "CREATE TABLE IF NOT EXISTS water_days ("
        "day TEXT PRIMARY KEY, ml INTEGER NOT NULL DEFAULT 0)"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS food_days ("
        "day TEXT PRIMARY KEY, kcal INTEGER NOT NULL DEFAULT 0, "
        "protein INTEGER NOT NULL DEFAULT 0, "
        "carbs INTEGER NOT NULL DEFAULT 0, "
        "fat INTEGER NOT NULL DEFAULT 0)"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS body_days ("
        "day TEXT PRIMARY KEY, sleep_min INTEGER NOT NULL DEFAULT 0, "
        "steps INTEGER NOT NULL DEFAULT 0, "
        "active_min INTEGER NOT NULL DEFAULT 0, "
        "workout TEXT NOT NULL DEFAULT '')"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS mood_days ("
        "day TEXT PRIMARY KEY, score INTEGER NOT NULL DEFAULT 0, "
        "note TEXT NOT NULL DEFAULT '')"
    )
    # Reading is one current book, not one row per day: a single
    # row with id 1 that you update as you read.
    # v195: one-row-per-key settings (name, goals, appearance, demo).
    conn.execute(
        "CREATE TABLE IF NOT EXISTS settings ("
        "key TEXT PRIMARY KEY, value TEXT NOT NULL DEFAULT '')"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS reading_state ("
        "id INTEGER PRIMARY KEY, book TEXT NOT NULL DEFAULT '', "
        "author TEXT NOT NULL DEFAULT '', "
        "page INTEGER NOT NULL DEFAULT 0, "
        "total_pages INTEGER NOT NULL DEFAULT 0, "
        "pages_today INTEGER NOT NULL DEFAULT 0, "
        "books_done INTEGER NOT NULL DEFAULT 0, "
        "quote TEXT NOT NULL DEFAULT '', "
        "quote_by TEXT NOT NULL DEFAULT '', "
        "updated_day TEXT NOT NULL DEFAULT '')"
    )


def init_db():
    """Create the tables if they don't exist yet.

    Brings older databases along, too: adds a title column, a journal_id
    column, and a journals table if they are missing, and rebuilds the
    entries table once so one entry per day is per journal (not per day
    across all journals). Nothing already written is lost.

    Online (Postgres) the database starts empty, so it just creates the
    two tables and the "default" journal. The laptop-file fixes below
    (PRAGMA, the rebuild) only make sense for SQLite, so they only run
    there.
    """
    with get_db() as conn:
        if USE_POSTGRES:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS entries (
                    id SERIAL PRIMARY KEY,
                    entry_date TEXT NOT NULL,
                    journal_id INTEGER NOT NULL DEFAULT 1,
                    title TEXT NOT NULL DEFAULT '',
                    content TEXT NOT NULL,
                    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
                    UNIQUE(entry_date, journal_id)
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS journals (
                    id SERIAL PRIMARY KEY,
                    name TEXT NOT NULL,
                    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
                )
                """
            )
            # The "default" journal only appears when there are no
            # journals at all — otherwise a deleted default would
            # come back on every restart.
            conn.execute(
                "INSERT INTO journals (id, name) SELECT 1, 'default' "
                "WHERE NOT EXISTS (SELECT 1 FROM journals)"
            )
            # The "default" journal above took id 1 by hand, so point the
            # auto-numbering past it, or the next new journal would try
            # to take id 1 again and crash.
            conn.execute(
                "SELECT setval(pg_get_serial_sequence('journals', 'id'), "
                "(SELECT MAX(id) FROM journals))"
            )
            _init_home_tables(conn)
            return
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS entries (
                id INTEGER PRIMARY KEY,
                entry_date TEXT NOT NULL,
                journal_id INTEGER NOT NULL DEFAULT 1,
                title TEXT NOT NULL DEFAULT '',
                content TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT (datetime('now')),
                UNIQUE(entry_date, journal_id)
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS journals (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT (datetime('now'))
            )
            """
        )
        # The "default" journal only appears when there are no
        # journals at all — otherwise a deleted default would come
        # back on every restart.
        conn.execute(
            "INSERT INTO journals (id, name) SELECT 1, 'default' "
            "WHERE NOT EXISTS (SELECT 1 FROM journals)"
        )
        cols = [row[1] for row in conn.execute("PRAGMA table_info(entries)")]
        if "title" not in cols:
            conn.execute("ALTER TABLE entries ADD COLUMN title TEXT NOT NULL DEFAULT ''")
        if "journal_id" not in cols:
            conn.execute(
                "ALTER TABLE entries ADD COLUMN journal_id INTEGER NOT NULL DEFAULT 1"
            )
        create_sql = conn.execute(
            "SELECT sql FROM sqlite_master WHERE type = 'table' AND name = 'entries'"
        ).fetchone()[0] or ""
        if "UNIQUE(entry_date, journal_id)" not in create_sql:
            # Old table: one entry per day across all journals. Rebuild it
            # so each journal gets its own entry per day.
            conn.execute("ALTER TABLE entries RENAME TO entries_old")
            conn.execute(
                """
                CREATE TABLE entries (
                    id INTEGER PRIMARY KEY,
                    entry_date TEXT NOT NULL,
                    journal_id INTEGER NOT NULL DEFAULT 1,
                    title TEXT NOT NULL DEFAULT '',
                    content TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT (datetime('now')),
                    UNIQUE(entry_date, journal_id)
                )
                """
            )
            conn.execute(
                """
                INSERT INTO entries
                    (id, entry_date, journal_id, title, content, created_at)
                SELECT id, entry_date, journal_id, title, content, created_at
                FROM entries_old
                """
            )
            conn.execute("DROP TABLE entries_old")
        _init_home_tables(conn)


init_db()


def load_journal(journal_id):
    """One journal's days for the book.

    Today (editable) first, then every older day. Tomorrow (locked) only
    shows up once today has been saved with Done, so the future never
    appears before you finish the day — and it is always just the next
    day, never further ahead. Returns (journals, current, days, today_row).
    """
    today = date.today().isoformat()
    tomorrow = (date.today() + timedelta(days=1)).isoformat()
    with get_db() as conn:
        journals = conn.execute(
            "SELECT id, name FROM journals ORDER BY id"
        ).fetchall()
        if not any(j["id"] == journal_id for j in journals):
            # That journal is gone (deleted) — open the first one
            # there is instead of assuming journal 1 exists.
            journal_id = journals[0]["id"]
        rows = conn.execute(
            _ph(
                "SELECT entry_date, title, content FROM entries "
                "WHERE journal_id = ? ORDER BY entry_date DESC"
            ),
            (journal_id,),
        ).fetchall()
    current = next(j for j in journals if j["id"] == journal_id)
    by_date = {row["entry_date"]: row for row in rows}
    today_row = by_date.get(today)

    days = []
    if today_row:
        # Today is done (saved), so tomorrow's page can show up now.
        days.append(
            {
                "date": tomorrow,
                "display": display_date(tomorrow),
                "title": "",
                "content": "",
                "editable": False,
                "future": True,
            }
        )
    days.append(
        {
            "date": today,
            "display": display_date(today),
            "title": today_row["title"] if today_row else "",
            "content": today_row["content"] if today_row else "",
            "editable": True,
            "future": False,
        }
    )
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
                "future": False,
            }
        )
    return journals, current, days, today_row


def _year_graph(entries_by_month):
    """SVG line/area/points for entries per month (viewBox 1200x300,
    point i over tick i, baseline y=272, top y=28, scale floor 7)."""
    graph_max = max(7, max(entries_by_month))
    pts = [((i + 0.5) * 100, 272 - v / graph_max * 244)
           for i, v in enumerate(entries_by_month)]
    def _smooth(pts):
        d = "M{:.1f} {:.1f}".format(*pts[0])
        for i in range(len(pts) - 1):
            p0 = pts[max(i - 1, 0)]; p1, p2 = pts[i], pts[i + 1]
            p3 = pts[min(i + 2, len(pts) - 1)]
            c1 = (p1[0] + (p2[0] - p0[0]) / 6,
                  min(272, max(20, p1[1] + (p2[1] - p0[1]) / 6)))
            c2 = (p2[0] - (p3[0] - p1[0]) / 6,
                  min(272, max(20, p2[1] - (p3[1] - p1[1]) / 6)))
            d += " C{:.1f} {:.1f} {:.1f} {:.1f} {:.1f} {:.1f}".format(
                c1[0], c1[1], c2[0], c2[1], p2[0], p2[1])
        return d
    line = _smooth(pts)
    area = line + " L{:.1f} 272 L{:.1f} 272 Z".format(pts[-1][0], pts[0][0])
    return line, area, [{"x": round(x, 1), "y": round(y, 1)} for x, y in pts]


def dashboard_stats():
    """The numbers behind the dashboard's journal cards.

    Everything comes from the entries already saved — no new
    tables. A "writing day" is a day with at least one entry in
    any journal. The streak counts writing days in a row ending
    today, or ending yesterday if today is not written yet (the
    streak is still alive until the day ends).
    """
    today = date.today()
    with get_db() as conn:
        rows = conn.execute(
            "SELECT e.entry_date, e.title, e.content, j.name AS journal_name "
            "FROM entries e JOIN journals j ON j.id = e.journal_id "
            "ORDER BY e.entry_date DESC"
        ).fetchall()
    writing_days = sorted({row["entry_date"] for row in rows})
    day_set = set(writing_days)

    def iso(d):
        return d.isoformat()

    streak = 0
    cursor = today if iso(today) in day_set else today - timedelta(days=1)
    while iso(cursor) in day_set:
        streak += 1
        cursor -= timedelta(days=1)

    longest = 0
    run = 0
    prev = None
    for day_iso in writing_days:
        day = datetime.strptime(day_iso, "%Y-%m-%d").date()
        run = run + 1 if prev is not None and (day - prev).days == 1 else 1
        longest = max(longest, run)
        prev = day

    month_prefix = today.strftime("%Y-%m")
    month_days = sum(1 for d in writing_days if d.startswith(month_prefix))
    words_month = sum(len(r["content"].split()) for r in rows
                      if r["entry_date"].startswith(month_prefix))
    # v116: the journal graph is real — entries per month for the
    # whole current year, one point over each Jan..Dec tick below.
    # Scale floor of 7 so a couple of entries reads as a low bump,
    # not a mountain; zero months honestly sit on the baseline.
    year_prefix = today.strftime("%Y-")
    entries_by_month = [0] * 12
    for r in rows:
        if r["entry_date"].startswith(year_prefix):
            entries_by_month[int(r["entry_date"][5:7]) - 1] += 1
    year_graph_line, year_graph_area, year_graph_points = \
        _year_graph(entries_by_month)
    week_start = today - timedelta(days=today.weekday())  # Monday
    week_days = sum(1 for i in range(7)
                    if (week_start + timedelta(days=i)).isoformat() in writing_days)
    days_in_month = _calendar.monthrange(today.year, today.month)[1]

    total_words = sum(len(row["content"].split()) for row in rows)
    total_entries = len(rows)
    avg_words = round(total_words / total_entries) if total_entries else 0

    # Extra numbers for the widgets' bigger-size detail tiers.
    words_today = sum(len(r["content"].split()) for r in rows
                      if r["entry_date"] == iso(today))
    entries_week = sum(1 for r in rows
                       if iso(week_start) <= r["entry_date"]
                       <= iso(week_start + timedelta(days=6)))
    week_pattern = [(week_start + timedelta(days=i)).isoformat() in writing_days
                    for i in range(7)]
    longest_entry = None
    for r in rows:
        n = len(r["content"].split())
        if longest_entry is None or n > longest_entry["words"]:
            longest_entry = {"words": n, "date": r["entry_date"]}
    if longest_entry:
        d = datetime.strptime(longest_entry["date"], "%Y-%m-%d")
        longest_entry["date"] = d.strftime("%b %-d, %Y" if os.name != "nt" else "%b %d, %Y")
    first_entry = None
    if writing_days:
        d = datetime.strptime(writing_days[0], "%Y-%m-%d")
        first_entry = d.strftime("%b %-d, %Y" if os.name != "nt" else "%b %d, %Y")
    with get_db() as conn:
        journals_count = conn.execute(
            "SELECT COUNT(*) AS n FROM journals").fetchone()["n"]
    month_remaining = days_in_month - today.day
    streak_pct = round(100 * streak / 30) if streak else 0
    last14 = [(today - timedelta(days=13 - i)).isoformat() in writing_days
              for i in range(14)]
    month_week_days = []
    first_of_month = today.replace(day=1)
    cursor = first_of_month
    while cursor.month == today.month:
        week_end = min(cursor + timedelta(days=6),
                       first_of_month + timedelta(days=days_in_month - 1))
        month_week_days.append(sum(
            1 for i in range((week_end - cursor).days + 1)
            if (cursor + timedelta(days=i)).isoformat() in writing_days))
        cursor = week_end + timedelta(days=1)
    with get_db() as conn:
        journal_names = [r["name"] for r in conn.execute(
            "SELECT name FROM journals ORDER BY id").fetchall()]
    days_to_beat_best = max(longest - streak + 1, 0) if longest else 0
    avg_per_writing_day = round(total_words / len(writing_days)) if writing_days else 0
    last30 = [(today - timedelta(days=29 - i)).isoformat() in writing_days
              for i in range(30)]
    # Mini month calendar for the streak card: weeks of
    # (day number or None, written?, is today?).
    month_grid = []
    first_weekday = first_of_month.weekday()  # Monday = 0
    cells = [None] * first_weekday + list(range(1, days_in_month + 1))
    while len(cells) % 7:
        cells.append(None)
    for i in range(0, len(cells), 7):
        week = []
        for day_num in cells[i:i + 7]:
            if day_num is None:
                week.append(None)
            else:
                d = first_of_month + timedelta(days=day_num - 1)
                week.append({"day": day_num,
                             "written": d.isoformat() in writing_days,
                             "today": d == today})
        month_grid.append(week)

    quote = None
    past_rows = [r for r in rows if r["entry_date"] < iso(today)] or rows
    if past_rows:
        pick = random.choice(past_rows)
        line = ""
        for raw in pick["content"].splitlines():
            cleaned = raw.strip().lstrip("●○■").strip()
            if cleaned:
                line = cleaned
                break
        if len(line) > 140:
            line = line[:137].rstrip() + "…"
        quote = {
            "text": line,
            "date": datetime.strptime(pick["entry_date"], "%Y-%m-%d").strftime(
                "%b %-d, %Y"
            )
            if os.name != "nt"
            else datetime.strptime(pick["entry_date"], "%Y-%m-%d").strftime(
                "%b %d, %Y"
            ),
            "journal": pick["journal_name"],
        }

    today_preview = ""
    for row in rows:
        if row["entry_date"] == iso(today):
            for raw in row["content"].splitlines():
                cleaned = raw.strip().lstrip("●○■").strip()
                if cleaned:
                    today_preview = cleaned
                    break
            if today_preview:
                break
    if len(today_preview) > 160:
        today_preview = today_preview[:157].rstrip() + "…"

    # Latest entry for the journal widget's book preview: title or
    # date, plus a short excerpt (first two written lines, capped).
    latest_entry = None
    if rows:
        r = rows[0]
        lines = [ln.strip().lstrip("●○■").strip()
                 for ln in r["content"].splitlines() if ln.strip()]
        excerpt = " ".join(lines[:2])
        if len(excerpt) > 150:
            excerpt = excerpt[:147].rstrip() + "…"
        d = datetime.strptime(r["entry_date"], "%Y-%m-%d")
        latest_entry = {
            "title": r["title"].strip(),
            "date": d.strftime("%b %-d, %Y") if os.name != "nt" else d.strftime("%b %d, %Y"),
            "excerpt": excerpt,
            "journal": r["journal_name"],
            "is_today": r["entry_date"] == iso(today),
        }

    # v112 big-face info: recent entries + words this week.
    recent_entries = []
    for r in rows[:4]:
        lines = [ln.strip().lstrip("●○■").strip()
                 for ln in r["content"].splitlines() if ln.strip()]
        excerpt = " ".join(lines[:2])
        if len(excerpt) > 110:
            excerpt = excerpt[:107].rstrip() + "…"
        d = datetime.strptime(r["entry_date"], "%Y-%m-%d")
        recent_entries.append({
            "title": r["title"].strip() or d.strftime("%b %-d" if os.name != "nt" else "%b %d"),
            "date": d.strftime("%b %-d" if os.name != "nt" else "%b %d"),
            "excerpt": excerpt,
            "words": len(r["content"].split()),
        })
    words_week = sum(len(r["content"].split()) for r in rows
                     if iso(week_start) <= r["entry_date"] <= iso(week_start + timedelta(days=6)))

    return {
        "recent_entries": recent_entries,
        "words_week": words_week,
        "latest_entry": latest_entry,
        "entries_by_month": entries_by_month,
        "year_graph_line": year_graph_line,
        "year_graph_area": year_graph_area,
        "year_graph_points": year_graph_points,
        "year": today.year,
        "today_preview": today_preview,
        "streak": streak,
        "streak_goal": 30,
        "longest_streak": longest,
        "month_days": month_days,
        "days_in_month": days_in_month,
        "month_pct": round(100 * month_days / days_in_month) if days_in_month else 0,
        "month_name": today.strftime("%B %Y"),
        "words_month": words_month,
        "week_days": week_days,
        "words_today": words_today,
        "entries_week": entries_week,
        "week_pattern": week_pattern,
        "longest_entry": longest_entry,
        "journals_count": journals_count,
        "first_entry": first_entry,
        "month_remaining": month_remaining,
        "streak_pct": streak_pct,
        "writing_days_total": len(writing_days),
        "last14": last14,
        "month_week_days": month_week_days,
        "journal_names": journal_names,
        "days_to_beat_best": days_to_beat_best,
        "avg_per_writing_day": avg_per_writing_day,
        "last30": last30,
        "month_grid": month_grid,
        "total_words": total_words,
        "total_entries": total_entries,
        "avg_words": avg_words,
        "quote": quote,
        "today_written": iso(today) in day_set,
        "today_display": display_date(iso(today)),
    }


def _clamp_int(value, low, high, default=0):
    """Read a whole number from the browser, safely.

    Anything missing or not a number becomes the default, and the
    result is kept between low and high so a typo (or a prank)
    cannot log a million glasses of water.
    """
    try:
        number = int(float(value))
    except (TypeError, ValueError, OverflowError):
        # v228: "inf"/"nan"/junk become the default, never a 500.
        number = default
    return max(low, min(high, number))


_SETTINGS_DEFAULTS = {
    "name": "",
    "water_goal_ml": 2500,
    "kcal_goal": 2000,
    "appearance": "glass",   # glass | plain
    "demo_stats": "1",       # v164 temporary fake stats on/off
}


def get_settings():
    """Saved settings merged over defaults (goals as ints)."""
    out = dict(_SETTINGS_DEFAULTS)
    with get_db() as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS settings ("
            "key TEXT PRIMARY KEY, value TEXT NOT NULL DEFAULT '')"
        )
        for r in conn.execute("SELECT key, value FROM settings").fetchall():
            if r["key"] in out:
                out[r["key"]] = r["value"]
    out["water_goal_ml"] = _clamp_int(out["water_goal_ml"], 500, 6000, 2500)
    out["kcal_goal"] = _clamp_int(out["kcal_goal"], 800, 6000, 2000)
    if out["appearance"] not in ("glass", "plain"):
        out["appearance"] = "glass"
    out["demo_stats"] = "1" if str(out["demo_stats"]) == "1" else "0"
    out["name"] = str(out["name"])[:40]
    return out


def save_settings(updates):
    with get_db() as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS settings ("
            "key TEXT PRIMARY KEY, value TEXT NOT NULL DEFAULT '')"
        )
        for key, value in updates.items():
            if key in _SETTINGS_DEFAULTS:
                conn.execute(
                    _ph("INSERT INTO settings (key, value) VALUES (?, ?) "
                        "ON CONFLICT(key) DO UPDATE SET value = excluded.value"),
                    (key, str(value)),
                )


def home_stats(demo=None):
    """The numbers behind the homescreen widgets.

    Journal numbers reuse dashboard_stats() (real entries). The
    other widgets read their own one-row-per-day tables; a day
    with nothing logged yet simply reads as zeros.
    """
    today = date.today()
    today_iso = today.isoformat()
    week_start = today - timedelta(days=today.weekday())  # Monday
    week_days = [week_start + timedelta(days=i) for i in range(7)]
    with get_db() as conn:
        water_rows = {
            r["day"]: r["ml"]
            for r in conn.execute(
                _ph("SELECT day, ml FROM water_days WHERE day >= ? AND day <= ?"),
                ((week_days[0] - timedelta(days=60)).isoformat(), week_days[6].isoformat()),
            ).fetchall()
        }
        food = conn.execute(
            _ph("SELECT kcal, protein, carbs, fat FROM food_days WHERE day = ?"),
            (today_iso,),
        ).fetchone()
        food_rows = {
            r["day"]: dict(r)
            for r in conn.execute(
                _ph("SELECT day, kcal, protein, carbs, fat FROM food_days "
                    "WHERE day >= ? AND day <= ?"),
                ((today - timedelta(days=6)).isoformat(), week_days[6].isoformat()),
            ).fetchall()
        }
        body = conn.execute(
            _ph(
                "SELECT sleep_min, steps, active_min, workout "
                "FROM body_days WHERE day = ?"
            ),
            (today_iso,),
        ).fetchone()
        active_rows = {
            r["day"]: dict(r)
            for r in conn.execute(
                _ph(
                    "SELECT day, active_min, workout, steps FROM body_days "
                    "WHERE day >= ? AND day <= ?"
                ),
                ((today.replace(day=1) - timedelta(days=31)).isoformat(),
                 week_days[6].isoformat()),
            ).fetchall()
        }
        mood_rows = {
            r["day"]: r
            for r in conn.execute(
                _ph(
                    "SELECT day, score, note FROM mood_days "
                    "WHERE day >= ? AND day <= ? ORDER BY day"
                ),
                ((today - timedelta(days=29)).isoformat(), week_days[6].isoformat()),
            ).fetchall()
        }
        reading = conn.execute(
            "SELECT book, author, page, total_pages, pages_today, "
            "books_done, quote, quote_by FROM reading_state WHERE id = 1"
        ).fetchone()

    settings = get_settings()
    water_ml = water_rows.get(today_iso, 0)
    water_goal = settings["water_goal_ml"]
    kcal_goal = settings["kcal_goal"]
    food = dict(food) if food else {"kcal": 0, "protein": 0, "carbs": 0, "fat": 0}
    body = (
        dict(body)
        if body
        else {"sleep_min": 0, "steps": 0, "active_min": 0, "workout": ""}
    )
    reading = (
        dict(reading)
        if reading
        else {
            "book": "",
            "author": "",
            "page": 0,
            "total_pages": 0,
            "pages_today": 0,
            "books_done": 0,
            "quote": "",
            "quote_by": "",
        }
    )
    reading_pct = (
        round(100 * reading["page"] / reading["total_pages"])
        if reading["total_pages"]
        else 0
    )
    mood_today = mood_rows.get(today_iso)
    journal = dashboard_stats()
    # Heatmap dots for the journal widget: the last 35 days
    # (five weeks), oldest first, lit on days with an entry.
    with get_db() as conn:
        written = {
            r["entry_date"]
            for r in conn.execute(
                _ph("SELECT DISTINCT entry_date FROM entries WHERE entry_date >= ?"),
                ((today - timedelta(days=34)).isoformat(),),
            ).fetchall()
        }
    heat35 = [
        (today - timedelta(days=34 - i)).isoformat() in written for i in range(35)
    ]

    # Workout streak: days in a row (ending today or yesterday)
    # with a workout or active minutes logged.
    with get_db() as conn:
        active_days = {
            r["day"]
            for r in conn.execute(
                "SELECT day FROM body_days "
                "WHERE active_min > 0 OR workout != ''"
            ).fetchall()
        }
    body_streak = 0
    cursor = today if today_iso in active_days else today - timedelta(days=1)
    while cursor.isoformat() in active_days:
        body_streak += 1
        cursor -= timedelta(days=1)

    # ---- v112 big-face extras (real logged data only) ----
    elapsed = today.weekday() + 1  # Mon..today
    last7 = [today - timedelta(days=6 - i) for i in range(7)]
    water_week_ml = [water_rows.get(d.isoformat(), 0) for d in last7]
    water_week_total = sum(water_week_ml)
    water_best_i = max(range(7), key=lambda i: water_week_ml[i])
    water_goal_streak = 0
    cursor = today if water_rows.get(today_iso, 0) >= water_goal else today - timedelta(days=1)
    while water_rows.get(cursor.isoformat(), 0) >= water_goal:
        water_goal_streak += 1
        cursor -= timedelta(days=1)
    water_last14 = [
        {"label": (today - timedelta(days=13 - i)).strftime("%a")[0],
         "ml": water_rows.get((today - timedelta(days=13 - i)).isoformat(), 0),
         "pct": min(100, round(100 * water_rows.get((today - timedelta(days=13 - i)).isoformat(), 0) / water_goal)),
         "today": i == 13}
        for i in range(14)
    ]
    food_logged = [food_rows[d.isoformat()] for d in last7
                   if d.isoformat() in food_rows and food_rows[d.isoformat()]["kcal"] > 0]
    food_week_avg = round(sum(r["kcal"] for r in food_logged) / len(food_logged)) if food_logged else 0
    macro_kcal = food["protein"] * 4 + food["carbs"] * 4 + food["fat"] * 9
    def _share(part):
        return round(100 * part / macro_kcal) if macro_kcal else 0
    body_week_min = [active_rows.get(d.isoformat(), {}).get("active_min", 0) for d in last7]
    body_week_total = sum(body_week_min)
    body_active_days_week = sum(1 for i in range(7)
                                if body_week_min[i] > 0
                                or active_rows.get(last7[i].isoformat(), {}).get("workout"))
    body_best_i = max(range(7), key=lambda i: body_week_min[i])
    month_prefix = today.strftime("%Y-%m")
    activity_month_days = sum(
        1 for day, r in active_rows.items()
        if day.startswith(month_prefix) and day <= today_iso
        and (r.get("active_min", 0) > 0 or r.get("workout")))
    mood_names = {1: "heavy", 2: "tired", 3: "steady", 4: "calm", 5: "bright"}
    mood_scores_30 = [r["score"] for r in mood_rows.values() if r["score"]]
    mood_common = ""
    if mood_scores_30:
        mood_common = mood_names[max(set(mood_scores_30), key=mood_scores_30.count)]
    mood_week_checkins = sum(1 for d in last7
                             if d.isoformat() in mood_rows and mood_rows[d.isoformat()]["score"])
    mood_recent_notes = [
        {"date": datetime.strptime(day, "%Y-%m-%d").strftime("%b %-d" if os.name != "nt" else "%b %d"),
         "note": mood_rows[day]["note"], "word": mood_names.get(mood_rows[day]["score"], "")}
        for day in sorted(mood_rows, reverse=True)
        if mood_rows[day]["note"]
    ][:3]
    pages_left = max(0, reading["total_pages"] - reading["page"])
    pace_days = (round(pages_left / reading["pages_today"])
                 if reading["pages_today"] and pages_left else 0)

    result = {
        "name": settings["name"],
        "settings": settings,
        "today_label": today.strftime("%A, %B ") + str(today.day),
        "today_iso": today.isoformat(),
        "month_num": today.month,
        "year": today.year,
        "body_streak": body_streak,
        "journal": journal,
        "heat35": heat35,
        "water": {
            "ml": water_ml,
            "liters": round(water_ml / 1000, 2),
            "goal_ml": water_goal,
            "pct": min(100, round(100 * water_ml / water_goal)),
            "week_total_l": round(water_week_total / 1000, 1),
            "week_avg_l": round(water_week_total / 7 / 1000, 2),
            "best_day": last7[water_best_i].strftime("%a"),
            "best_l": round(water_week_ml[water_best_i] / 1000, 2),
            "glasses": round(water_ml / 250, 1),
            "goal_streak": water_goal_streak,
            "last14": water_last14,
            "week": [
                {
                    "label": d.strftime("%a")[0],
                    "ml": water_rows.get(d.isoformat(), 0),
                    "pct": min(
                        100, round(100 * water_rows.get(d.isoformat(), 0) / water_goal)
                    ),
                    "today": d == today,
                }
                for d in week_days
            ],
        },
        "food": {
            **food,
            "goal": kcal_goal,
            "pct": min(100, round(100 * food["kcal"] / kcal_goal)),
            "remaining": max(0, kcal_goal - food["kcal"]),
            "protein_pct": min(100, round(100 * food["protein"] / 110)),
            "carbs_pct": min(100, round(100 * food["carbs"] / 225)),
            "fat_pct": min(100, round(100 * food["fat"] / 70)),
            "week_avg": food_week_avg,
            "days_logged": len(food_logged),
            "protein_share": _share(food["protein"] * 4),
            "carbs_share": _share(food["carbs"] * 4),
            "fat_share": _share(food["fat"] * 9),
            "protein_left": max(0, 110 - food["protein"]),
            "last7": [{"label": d.strftime("%a")[0],
                       "kcal": food_rows.get(d.isoformat(), {}).get("kcal", 0),
                       "pct": min(100, round(100 * food_rows.get(d.isoformat(), {}).get("kcal", 0) / kcal_goal)),
                       "today": d == today} for d in last7],
        },
        "reading": {**reading, "pct": reading_pct,
                    "pages_left": pages_left, "pace_days": pace_days},
        "body": {
            **body,
            "sleep_label": f"{body['sleep_min'] // 60}h {body['sleep_min'] % 60:02d}m"
            if body["sleep_min"]
            else "—",
            "week_total": body_week_total,
            "week_avg": round(body_week_total / 7),
            "active_days_week": body_active_days_week,
            "best_day": last7[body_best_i].strftime("%a"),
            "best_min": body_week_min[body_best_i],
            "month_active_days": activity_month_days,
            "last30_active": [
                bool(active_rows.get((today - timedelta(days=29 - i)).isoformat(), {}).get("active_min", 0)
                     or active_rows.get((today - timedelta(days=29 - i)).isoformat(), {}).get("workout"))
                for i in range(30)],
            # Workout ovals: fill = active minutes that day
            # (60+ min = full). Real data only — unlogged days
            # stay empty (v103 removed the sample week).
            "week": [
                {
                    "label": d.strftime("%a")[0],
                    "active_min": active_rows.get(d.isoformat(), {}).get("active_min", 0),
                    "pct": min(
                        100,
                        round(
                            100
                            * active_rows.get(d.isoformat(), {}).get("active_min", 0)
                            / 60
                        ),
                    ),
                    # Stepped brightness level 0-5 (one clear step
                    # per ~12 min) so each day reads at a glance:
                    # 0 dim, 1-2 low, 3 mid, 4 high, 5 = 60+ bright.
                    "level": min(
                        5,
                        (
                            active_rows.get(d.isoformat(), {}).get("active_min", 0)
                            + 11
                        )
                        // 12
                        if active_rows.get(d.isoformat(), {}).get("active_min", 0)
                        else 0,
                    ),
                    "today": d == today,
                    # v113: activity week dots — active that day?
                    "on": bool(
                        active_rows.get(d.isoformat(), {}).get("active_min", 0)
                        or active_rows.get(d.isoformat(), {}).get("workout")
                    ),
                }
                for i, d in enumerate(week_days)
            ],
        },
        "mood": {
            "common": mood_common,
            "checkins_week": mood_week_checkins,
            "checkins_30": len(mood_scores_30),
            "recent_notes": mood_recent_notes,
            "score": mood_today["score"] if mood_today else 0,
            "note": mood_today["note"] if mood_today else "",
            "week": [
                {
                    "label": d.strftime("%a")[0],
                    "score": mood_rows[d.isoformat()]["score"]
                    if d.isoformat() in mood_rows
                    else 0,
                    "today": d == today,
                    "word": mood_names.get(
                        mood_rows[d.isoformat()]["score"], "")
                    if d.isoformat() in mood_rows else "",
                }
                for d in week_days
            ],
        },
    }

    # v164 TEMPORARY demo stats (user asked "for now"): overlay
    # realistic fake numbers on the home widgets WITHOUT touching
    # the database. Default ON; ?demo=0 shows real stats.
    # REMOVE: delete this block (and the demo pill in dashboard.html).
    # v200: demo overlay fills only widgets with NO real data
    # today, so logging anything real immediately replaces that
    # widget's fake numbers instead of being blocked by them.
    demo_on = (request.args.get("demo", settings["demo_stats"]) != "0"
               if demo is None else bool(demo))
    if demo_on:
        result["demo"] = True
        real = {
            "water": result["water"]["ml"] > 0,
            "body": bool(result["body"]["active_min"] or result["body"]["workout"]
                         or result["body"]["steps"] or result["body"]["sleep_min"]),
            "reading": bool(result["reading"]["book"] or result["reading"]["page"]),
            "food": result["food"]["kcal"] > 0,
            "mood": result["mood"]["score"] > 0,
            "journal": bool(result["journal"]["today_written"]),
        }
        wd = today.weekday()  # Mon=0; fill Mon..today, future stays 0
        def wk(vals):
            return [vals[i] if i <= wd else 0 for i in range(7)]
        water_wk = wk([2250, 1800, 2500, 2000, 2400, 1600, 2100]) if not real["water"] else None
        if water_wk is not None:
            if wd == 0: water_wk[0] = 1800
            else: water_wk[wd] = 1800
            for i, d in enumerate(result["water"]["week"]):
                d["ml"] = water_wk[i]; d["pct"] = min(100, round(100*water_wk[i]/water_goal))
            result["water"].update(ml=1800, liters=1.8, pct=min(100, round(100*1800/water_goal)), glasses=7.2,
                week_total_l=round(sum(water_wk)/1000,1),
                week_avg_l=round(sum(water_wk)/7/1000,2),
                best_day=result["water"]["week"][max(range(7), key=lambda i: water_wk[i])]["label"],
                best_l=round(max(water_wk)/1000,2), goal_streak=3)
            for i, d in enumerate(result["water"]["last14"]):
                ml = [2000,2400,1750,2500,2200,1900,2600,2100,1800,2450,2300,2000,2250,1800][i]
                d["ml"] = ml; d["pct"] = min(100, round(100*ml/water_goal))
        if not real["body"]:
            body_wk = wk([45, 30, 60, 0, 50, 75, 20]); body_wk[wd] = 35
            for i, d in enumerate(result["body"]["week"]):
                m = body_wk[i]
                d.update(active_min=m, pct=min(100, round(100*m/60)),
                         level=min(5, (m+11)//12) if m else 0, on=bool(m))
            result["body"].update(active_min=35, workout="arms + core",
                sleep_min=452, sleep_label="7h 32m", steps=8432,
                week_total=sum(body_wk), week_avg=round(sum(body_wk)/7),
                active_days_week=sum(1 for m in body_wk if m),
                best_day=result["body"]["week"][max(range(7), key=lambda i: body_wk[i])]["label"],
                best_min=max(body_wk), month_active_days=18,
                last30_active=[i % 7 not in (3,) and i not in (2, 11, 23) for i in range(30)])
            result["body_streak"] = 6
        if not real["reading"]:
            result["reading"].update(book="Atomic Habits", author="James Clear",
                page=134, total_pages=320, pages_today=18, books_done=3,
                pct=42, pages_left=186, pace_days=10,
                quote="You do not rise to the level of your goals. You fall to the level of your systems.",
                quote_by="James Clear")
        if not real["food"]:
            result["food"].update(kcal=1450, protein=86, carbs=164, fat=48,
                pct=min(100, round(100*1450/kcal_goal)), remaining=max(0, kcal_goal-1450), protein_pct=78, carbs_pct=73, fat_pct=69,
                week_avg=1820, days_logged=6, protein_share=24, carbs_share=45,
                fat_share=31, protein_left=24)
            food_wk = wk([1900, 1450, 2050, 1750, 1980, 2200, 1680]); food_wk[wd] = 1450
            for i, d in enumerate(result["food"]["last7"]):
                d["kcal"] = food_wk[i]; d["pct"] = min(100, round(100*food_wk[i]/kcal_goal))
        if not real["mood"]:
            mood_wk = wk([4, 5, 3, 4, 5, 4, 5]); mood_wk[wd] = 5
            names = {0:"",1:"heavy",2:"tired",3:"steady",4:"calm",5:"bright"}
            for i, d in enumerate(result["mood"]["week"]):
                d["score"] = mood_wk[i]; d["word"] = names[mood_wk[i]]
            result["mood"].update(score=5, note="good day, got a lot done",
                common="calm", checkins_week=sum(1 for x in mood_wk if x),
                checkins_30=24,
                recent_notes=[{"date": today.strftime("%b %-d") if os.name != "nt" else today.strftime("%b %d"),
                               "note": "good day, got a lot done", "word": "bright"}])
        if not real["journal"]:
            j = result["journal"]
            j.update(streak=12, longest_streak=21, month_days=24, month_pct=77,
                words_month=8420, week_days=6, words_today=214, entries_week=6,
                words_week=1380, total_words=24860, total_entries=96,
                avg_words=259, writing_days_total=88, today_written=True,
                week_pattern=[i <= wd for i in range(7)],
                last14=[i not in (3, 9) for i in range(14)],
                last30=[i not in (2, 8, 15, 22) for i in range(30)],
                entries_by_month=[6,8,10,9,12,11,13,12,14,15,16,24])
            _l, _a, _p = _year_graph(j["entries_by_month"])
            j.update(year_graph_line=_l, year_graph_area=_a,
                     year_graph_points=_p)
            result["heat35"] = [i not in (4, 11, 19, 27) for i in range(35)]
    return result


@app.route("/api/home/water", methods=["POST"])
def home_water():
    """Add (or remove) a glass of water for today. 250 ml a glass."""
    data = request.get_json(silent=True) or request.form
    delta = _clamp_int(data.get("delta_ml"), -2500, 2500)
    today = date.today().isoformat()
    with get_db() as conn:
        conn.execute(
            _ph(
                "INSERT INTO water_days (day, ml) VALUES (?, ?) "
                "ON CONFLICT(day) DO UPDATE SET ml = water_days.ml + excluded.ml"
            ),
            (today, delta),
        )
        conn.execute(
            _ph("UPDATE water_days SET ml = 0 WHERE day = ? AND ml < 0"), (today,)
        )
        ml = conn.execute(
            _ph("SELECT ml FROM water_days WHERE day = ?"), (today,)
        ).fetchone()["ml"]
    return jsonify(
        {"ml": ml, "liters": round(ml / 1000, 2), "pct": min(100, round(100 * ml / get_settings()["water_goal_ml"])),
         "home": home_stats(demo=False)}
    )


@app.route("/api/home/food", methods=["POST"])
def home_food():
    """Add a meal's calories and macros to today."""
    data = request.get_json(silent=True) or request.form
    kcal = _clamp_int(data.get("kcal"), 0, 5000)
    protein = _clamp_int(data.get("protein"), 0, 500)
    carbs = _clamp_int(data.get("carbs"), 0, 1000)
    fat = _clamp_int(data.get("fat"), 0, 500)
    today = date.today().isoformat()
    with get_db() as conn:
        conn.execute(
            _ph(
                "INSERT INTO food_days (day, kcal, protein, carbs, fat) "
                "VALUES (?, ?, ?, ?, ?) ON CONFLICT(day) DO UPDATE SET "
                "kcal = food_days.kcal + excluded.kcal, "
                "protein = food_days.protein + excluded.protein, "
                "carbs = food_days.carbs + excluded.carbs, "
                "fat = food_days.fat + excluded.fat"
            ),
            (today, kcal, protein, carbs, fat),
        )
        row = conn.execute(
            _ph("SELECT kcal, protein, carbs, fat FROM food_days WHERE day = ?"),
            (today,),
        ).fetchone()
    out = dict(row)
    kcal_goal = get_settings()["kcal_goal"]
    out["pct"] = min(100, round(100 * out["kcal"] / kcal_goal))
    out["remaining"] = max(0, kcal_goal - out["kcal"])
    out["protein_pct"] = min(100, round(100 * out["protein"] / 110))
    out["carbs_pct"] = min(100, round(100 * out["carbs"] / 225))
    out["fat_pct"] = min(100, round(100 * out["fat"] / 70))
    out["home"] = home_stats(demo=False)
    return jsonify(out)


@app.route("/api/home/reading", methods=["POST"])
def home_reading():
    """Update the current book: title, author, page, total pages."""
    data = request.get_json(silent=True) or request.form
    today = date.today().isoformat()
    with get_db() as conn:
        old = conn.execute(
            "SELECT book, author, page, total_pages, pages_today, "
            "books_done, quote, quote_by, updated_day "
            "FROM reading_state WHERE id = 1"
        ).fetchone()
        old = dict(old) if old else {}
        book = str(data.get("book", old.get("book", ""))).strip()[:120]
        author = str(data.get("author", old.get("author", ""))).strip()[:80]
        page = _clamp_int(data.get("page"), 0, 100000, old.get("page", 0))
        total = _clamp_int(
            data.get("total_pages"), 0, 100000, old.get("total_pages", 0)
        )
        if total and page > total:
            page = total
        # Pages read today: how far the page number moved since the
        # last update today; a new day starts the count fresh.
        if old.get("updated_day") == today and book == old.get("book"):
            pages_today = old.get("pages_today", 0) + max(0, page - old.get("page", 0))
        else:
            pages_today = 0
        books_done = old.get("books_done", 0)
        if data.get("finished"):
            books_done += 1
        quote = str(data.get("quote", old.get("quote", ""))).strip()[:300]
        quote_by = str(data.get("quote_by", old.get("quote_by", ""))).strip()[:80]
        conn.execute(
            _ph(
                "INSERT INTO reading_state (id, book, author, page, "
                "total_pages, pages_today, books_done, quote, quote_by, "
                "updated_day) VALUES (1, ?, ?, ?, ?, ?, ?, ?, ?, ?) "
                "ON CONFLICT(id) DO UPDATE SET book = excluded.book, "
                "author = excluded.author, page = excluded.page, "
                "total_pages = excluded.total_pages, "
                "pages_today = excluded.pages_today, "
                "books_done = excluded.books_done, "
                "quote = excluded.quote, quote_by = excluded.quote_by, "
                "updated_day = excluded.updated_day"
            ),
            (book, author, page, total, pages_today, books_done, quote, quote_by, today),
        )
    pct = round(100 * page / total) if total else 0
    return jsonify(
        {
            "book": book,
            "author": author,
            "page": page,
            "total_pages": total,
            "pages_today": pages_today,
            "books_done": books_done,
            "pct": pct,
            "home": home_stats(demo=False),
        }
    )


@app.route("/api/home/body", methods=["POST"])
def home_body():
    """Set today's sleep, steps, active minutes, and workout name."""
    data = request.get_json(silent=True) or request.form
    today = date.today().isoformat()
    with get_db() as conn:
        old = conn.execute(
            _ph(
                "SELECT sleep_min, steps, active_min, workout "
                "FROM body_days WHERE day = ?"
            ),
            (today,),
        ).fetchone()
        old = dict(old) if old else {}
        sleep_min = _clamp_int(
            data.get("sleep_min"), 0, 1440, old.get("sleep_min", 0)
        )
        if data.get("sleep_hours") not in (None, ""):
            # v228: junk text must not crash float() into a 500.
            try:
                hours = float(data.get("sleep_hours"))
            except (TypeError, ValueError, OverflowError):
                hours = sleep_min / 60
            sleep_min = _clamp_int(hours * 60, 0, 1440, sleep_min)
        steps = _clamp_int(data.get("steps"), 0, 200000, old.get("steps", 0))
        active = _clamp_int(
            data.get("active_min"), 0, 1440, old.get("active_min", 0)
        )
        workout = str(data.get("workout", old.get("workout", ""))).strip()[:60]
        conn.execute(
            _ph(
                "INSERT INTO body_days (day, sleep_min, steps, active_min, "
                "workout) VALUES (?, ?, ?, ?, ?) ON CONFLICT(day) DO UPDATE "
                "SET sleep_min = excluded.sleep_min, steps = excluded.steps, "
                "active_min = excluded.active_min, workout = excluded.workout"
            ),
            (today, sleep_min, steps, active, workout),
        )
    return jsonify(
        {
            "sleep_min": sleep_min,
            "sleep_label": f"{sleep_min // 60}h {sleep_min % 60:02d}m"
            if sleep_min
            else "—",
            "steps": steps,
            "active_min": active,
            "workout": workout,
            "home": home_stats(demo=False),
        }
    )


@app.route("/api/home/mood", methods=["POST"])
def home_mood():
    """Set today's mood check-in (1-5) and an optional note."""
    data = request.get_json(silent=True) or request.form
    today = date.today().isoformat()
    score = _clamp_int(data.get("score"), 0, 5)
    note = str(data.get("note", "")).strip()[:140]
    with get_db() as conn:
        if not note:
            old = conn.execute(
                _ph("SELECT note FROM mood_days WHERE day = ?"), (today,)
            ).fetchone()
            note = old["note"] if old else ""
        conn.execute(
            _ph(
                "INSERT INTO mood_days (day, score, note) VALUES (?, ?, ?) "
                "ON CONFLICT(day) DO UPDATE SET score = excluded.score, "
                "note = excluded.note"
            ),
            (today, score, note),
        )
    return jsonify({"score": score, "note": note, "home": home_stats(demo=False)})



def _history(table, column, goal, fmt):
    """Last 14 days of one tracker table as label/value/bar rows."""
    today = date.today()
    days = [today - timedelta(days=13 - i) for i in range(14)]
    with get_db() as conn:
        rows = {
            r["day"]: r[column]
            for r in conn.execute(
                _ph(f"SELECT day, {column} FROM {table} WHERE day >= ?"),
                (days[0].isoformat(),),
            ).fetchall()
        }
    return [
        {
            "label": d.strftime("%a %d"),
            "value": fmt(rows.get(d.isoformat(), 0)),
            "pct": min(100, round(100 * rows.get(d.isoformat(), 0) / goal)) if goal else 0,
        }
        for d in days
    ]


@app.route("/water", methods=["GET"])
@app.route("/books", methods=["GET"])
@app.route("/body", methods=["GET"])
@app.route("/food", methods=["GET"])
@app.route("/mood", methods=["GET"])
def detail():
    """One widget's own page: its numbers, history, and logging."""
    kind = request.path.strip("/")
    home = home_stats()
    mood_names = {0: "not checked in", 1: "heavy", 2: "tired", 3: "steady", 4: "calm", 5: "bright"}
    pages = {
        "water": dict(
            title="water", label1="water", label2="", label3="· today",
            hero=f"{home['water']['liters']}L of {home['water']['goal_ml'] / 1000:g}L",
            sub=f"goal {home['water']['goal_ml'] / 1000:g}L · a glass is 250 ml",
            pct=home["water"]["pct"],
            stats=[(f"{home['water']['pct']}%", "of goal"),
                   (f"{home['water']['ml']} ml", "today")],
            history=_history("water_days", "ml", home["water"]["goal_ml"], lambda v: f"{v / 1000:.2f} L"),
            quote="", quote_by="",
        ),
        "books": dict(
            title="books", label1="books", label2="", label3="· read",
            hero=f"{home['reading']['pct']}%",
            sub=(home["reading"]["book"] or "add a book")
            + (f" · p. {home['reading']['page']} of {home['reading']['total_pages']}"
               if home["reading"]["total_pages"] else ""),
            pct=home["reading"]["pct"],
            stats=[(home["reading"]["books_done"], "finished"),
                   (home["reading"]["pages_today"], "pages today"),
                   (max(0, home["reading"]["total_pages"] - home["reading"]["page"]), "pages left")],
            history=[{"label": "Today", "value": f"{home['reading']['pages_today']} pages",
                      "pct": min(100, home["reading"]["pages_today"] * 2)}],
            quote=home["reading"]["quote"], quote_by=home["reading"]["quote_by"],
        ),
        "body": dict(
            title="workout", label1="workout", label2="", label3="· today",
            hero=f"{home['body']['active_min']} min",
            sub=home["body"]["workout"] or "nothing logged yet",
            pct=min(100, round(100 * home["body"]["active_min"] / 60)),
            stats=[(home["body"]["sleep_label"], "sleep"),
                   (f"{home['body']['steps']:,}", "steps"),
                   (home["body_streak"], "day streak")],
            history=_history("body_days", "active_min", 60, lambda v: f"{v} min"),
            quote="", quote_by="",
        ),
        "food": dict(
            title="food", label1="food", label2="", label3="· today",
            hero=f"{home['food']['kcal']:,} kcal",
            sub=f"{home['food']['remaining']:,} remaining of {home['food']['goal']:,}",
            pct=home["food"]["pct"],
            stats=[(f"{home['food']['protein']}g", "protein"),
                   (f"{home['food']['carbs']}g", "carbs"),
                   (f"{home['food']['fat']}g", "fat")],
            history=_history("food_days", "kcal", home["food"]["goal"], lambda v: f"{v:,} kcal"),
            quote="", quote_by="",
        ),
        "mood": dict(
            title="mood", label1="mood", label2="", label3="· today",
            hero=mood_names[home["mood"]["score"]],
            sub=home["mood"]["note"] or "how is today feeling?",
            pct=home["mood"]["score"] * 20,
            stats=[(mood_names[d["score"]], d["label"]) for d in home["mood"]["week"] if d["today"]],
            history=_history("mood_days", "score", 5, lambda v: mood_names[v]),
            quote="", quote_by="",
        ),
    }
    return render_template("detail.html", kind=kind, home=home, **pages[kind])


@app.route("/settings", methods=["GET", "POST"])
def settings_page():
    """v195: personalize, goals, appearance, demo, account."""
    if request.method == "POST":
        form = request.form
        try:
            water_ml = int(round(float(form.get("water_goal_l", 2.5)) * 1000))
        except (TypeError, ValueError):
            water_ml = 2500
        save_settings({
            "name": str(form.get("name", "")).strip()[:40],
            "water_goal_ml": _clamp_int(water_ml, 500, 6000, 2500),
            "kcal_goal": _clamp_int(form.get("kcal_goal"), 800, 6000, 2000),
            "appearance": form.get("appearance")
            if form.get("appearance") in ("glass", "plain") else "glass",
            "demo_stats": "1" if form.get("demo_stats") else "0",
        })
        return redirect(url_for("settings_page", saved=1))
    return render_template(
        "settings.html", saved=request.args.get("saved") == "1",
        today_label=date.today().strftime("%A, %B ") + str(date.today().day),
        today_iso=date.today().isoformat())


@app.route("/", methods=["GET"])
def dashboard():
    """Home page: the wellness dashboard.

    Old book links (/?journal=2) still work — they hop over to
    the book at /journal with the same journal open.
    """
    if "journal" in request.args:
        return redirect(url_for("index", journal=request.args.get("journal")))
    return render_template("dashboard.html", home=home_stats())


@app.route("/journal", methods=["GET"])
def index():
    """The book, opened on today, and the list of journals."""
    today = date.today().isoformat()
    try:
        journal_id = int(request.args.get("journal", "1"))
    except ValueError:
        journal_id = 1
    journals, current, days, today_row = load_journal(journal_id)
    # Today's first spread, written into the page itself so the book
    # already shows your words on the first paint (the browser then
    # takes over from the same text, so nothing jumps).
    today_pages = split_pages(today_row["content"] if today_row else "")
    return render_template(
        "index.html",
        journals=journals,
        current_journal=current,
        max_journals=MAX_JOURNALS,
        days=days,
        first_left=today_pages[0],
        first_right=today_pages[1],
        today_display=display_date(today),
        today_title=today_row["title"] if today_row else "",
        saved=request.args.get("saved") == "1",
    )


@app.route("/api/journal/<int:jid>", methods=["GET"])
def journal_data(jid):
    """One journal's days as JSON, so switching journals in the browser
    swaps the book in place instead of reloading the page."""
    _, current, days, _ = load_journal(jid)
    return jsonify({"id": current["id"], "name": current["name"], "days": days})


@app.route("/save", methods=["POST"])
def save():
    """Save an entry into the current journal.

    Saving again the same day updates it. Normally that is today, but an
    edited previous day sends its own date (entry_date) instead — never
    a future date.
    """
    today = date.today().isoformat()
    # v228: bounded lengths; a real entry fits far inside these.
    title = request.form.get("title", "").strip()[:200]
    content = request.form.get("content", "").strip()[:100000]
    entry_date = request.form.get("entry_date", "").strip() or today
    try:
        parsed = date.fromisoformat(entry_date).isoformat()
    except ValueError:
        parsed = today  # junk dates land on today, never stored raw
    entry_date = parsed if parsed <= today else today
    try:
        journal_id = int(request.form.get("journal_id", "1"))
    except ValueError:
        journal_id = 1
    if content:
        with get_db() as conn:
            exists = conn.execute(
                _ph("SELECT 1 FROM journals WHERE id = ?"), (journal_id,)
            ).fetchone()
            if not exists:
                # That journal was deleted — save into the first
                # journal there is instead of a missing journal 1.
                journal_id = conn.execute(
                    "SELECT id FROM journals ORDER BY id LIMIT 1"
                ).fetchone()["id"]
            conn.execute(
                _ph(
                    """
                    INSERT INTO entries (entry_date, journal_id, title, content)
                    VALUES (?, ?, ?, ?)
                    ON CONFLICT(entry_date, journal_id) DO UPDATE SET
                        title = excluded.title,
                        content = excluded.content
                    """
                ),
                (entry_date, journal_id, title, content),
            )
    return redirect(url_for("index", journal=journal_id, saved="1"))


@app.route("/journal/create", methods=["POST"])
def create_journal():
    """Make a new journal and open it. A blank name gets a plain one.

    Five journals is the most: at the cap this does nothing and
    sends you back to the book, the same as the quiet button does.
    """
    name = request.form.get("name", "").strip()[:80]
    with get_db() as conn:
        count = conn.execute(
            "SELECT COUNT(*) AS total FROM journals"
        ).fetchone()["total"]
        if count >= MAX_JOURNALS:
            return redirect(url_for("index"))
        if not name:
            name = f"Journal {count + 1}"
        if USE_POSTGRES:
            # Postgres has no lastrowid, so ask it to hand back the id.
            new_id = conn.execute(
                _ph("INSERT INTO journals (name) VALUES (?) RETURNING id"),
                (name,),
            ).fetchone()["id"]
        else:
            cur = conn.execute(
                "INSERT INTO journals (name) VALUES (?)", (name,)
            )
            new_id = cur.lastrowid
    return redirect(url_for("index", journal=new_id))


@app.route("/journal/<int:jid>/rename", methods=["POST"])
def rename_journal(jid):
    """Rename a journal. A blank name keeps the old one."""
    name = request.form.get("name", "").strip()[:80]
    if name:
        with get_db() as conn:
            conn.execute(
                _ph("UPDATE journals SET name = ? WHERE id = ?"), (name, jid)
            )
    return redirect(url_for("index", journal=jid))


@app.route("/journal/<int:jid>/delete", methods=["POST"])
def delete_journal(jid):
    """Delete a journal and all its entries.

    The last remaining journal cannot be deleted — the book always
    needs one journal to open. If you delete the journal you are
    reading, the first remaining one opens instead; deleting some
    other journal leaves you where you were.
    """
    try:
        current_id = int(request.form.get("current_journal", "0"))
    except ValueError:
        current_id = 0
    with get_db() as conn:
        journals = conn.execute(
            "SELECT id FROM journals ORDER BY id"
        ).fetchall()
        ids = [j["id"] for j in journals]
        if jid not in ids or len(ids) <= 1:
            return redirect(url_for("index", journal=current_id or jid))
        conn.execute(
            _ph("DELETE FROM entries WHERE journal_id = ?"), (jid,)
        )
        conn.execute(_ph("DELETE FROM journals WHERE id = ?"), (jid,))
        remaining = [i for i in ids if i != jid]
    target = current_id if current_id in remaining else remaining[0]
    return redirect(url_for("index", journal=target))


if __name__ == "__main__":
    # v228: debug (interactive debugger) only when explicitly asked
    # for locally; production runs under gunicorn and never sees this.
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
