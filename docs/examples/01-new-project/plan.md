# Plan: build a URL shortener API

**Size:** medium · **Project:** new · **Playbook:** new-project, crud-api · **Lenses:** architecture, api, backend, data, security, testing

## Goal
Anyone can turn a long URL into a short code, and visiting the short code redirects to the long URL.

## Decisions made for you
- Stack: FastAPI + SQLModel + SQLite, because the ask is API-only and SQLite needs no server; swap `DATABASE_URL` for Postgres later.
- Codes: 7 random URL-safe characters from `secrets`, because sequential ids let anyone enumerate every link.
- Same URL submitted twice returns the existing code (idempotent create), because clients retry.
- Only `http` and `https` URLs, max 2,048 characters, because `javascript:` and `data:` links are a phishing vector.
- Redirect with 307, because 301 gets cached forever by browsers and blocks future edits.
- Click counting increments in the same request, because volume is low; move to a job if it ever isn't.

## Files
- `app/main.py` (new): app factory, routes
- `app/db.py` (new): engine and session from `DATABASE_URL`
- `app/models.py` (new): `Link` table and request/response shapes
- `app/codes.py` (new): code generation
- `tests/test_links.py` (new): API tests
- `pyproject.toml`, `requirements.txt`, `README.md`, `.env.example`, `.gitignore` (new)
- `.github/workflows/ci.yml` (new): lint + tests

## Out of scope
- User accounts, custom aliases, analytics dashboards, link expiry.

## Risks
- Code collisions: unique index on `code` plus a retry loop on insert.
- Open redirect abuse: scheme allow-list; no redirects to our own host.

## Checks
- [C1] Creating a link returns a 7-character code and visiting it redirects (307) to the original URL
  run: .venv/bin/pytest -q tests/test_links.py -k "create_and_redirect"
- [C2] Submitting the same URL twice returns the same code (idempotent)
  run: .venv/bin/pytest -q tests/test_links.py -k "idempotent"
- [C3] javascript:, data: and over-long URLs are rejected with 422
  run: .venv/bin/pytest -q tests/test_links.py -k "rejects"
- [C4] Unknown codes return 404 in the shared error shape, clicks are counted, and times are UTC
  run: .venv/bin/pytest -q tests/test_links.py -k "unknown or clicks or utc"
- [C5] Lint is clean
  run: .venv/bin/ruff check app tests
- [C6] The full test suite passes from a clean database
  run: rm -f test.db && .venv/bin/pytest -q
