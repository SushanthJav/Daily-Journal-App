# today — public demo (demo-pages branch)

Temporary public demo of the **today** personal homescreen app, published so
site-quality checkers can crawl the real UI (widgets, liquid-glass section
slider, count-up animations) without touching the private app.

- **Fake data only.** Every number, journal entry, and note in `demo-site/`
  is generated demo content. No real journal or health data is present.
- **Read-only.** Static snapshot; logging buttons and forms never send or
  save anything (writes are intercepted in the browser).
- **No login.** The real app stays private behind its password on Render
  (deploys from `main`, untouched by this branch).

Live demo: https://sushanthjav.github.io/Daily-Journal-App/

## Remove it

GitHub → repo → Settings → Pages → Source: **None**, then delete the
`demo-pages` branch. The real app on `main`/Render is unaffected.
