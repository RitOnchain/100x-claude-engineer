# Plan: add user accounts and login

**Size:** medium · **Project:** existing (FastAPI + SQLModel + pytest) · **Playbook:** auth-login · **Lenses:** security, backend, data, testing

## Goal
People can sign up, log in and out, and see the links they created; anonymous shortening keeps working.

## Decisions made for you
- Email + password, because nothing else was asked for. Passwords hashed with argon2id (`argon2-cffi`), because it is the current recommended default.
- Server-side sessions: a random token in an `HttpOnly; Secure; SameSite=Lax` cookie, stored hashed in a `UserSession` table, 14-day expiry, because API tokens in local storage leak to scripts.
- Login rate limit: 5 failed attempts per email + IP per 15 minutes, kept in memory, because the app runs as one process today. Move it to Redis before running several workers.
- Links created while signed in get an `owner_id`; anonymous links still work, because that is current behaviour and tests depend on it.
- Schema change without a migration tool: `owner_id` is nullable and added by a small idempotent `ALTER TABLE` at startup, because `create_all` never alters existing tables. Adopt Alembic before the next schema change.
- New routes live under `/auth/*` and `/me*`, declared **before** the catch-all `GET /{code}`, because that route would swallow them.

## Files
- `app/auth.py` (new): hashing, sessions, rate limiter, current-user dependency
- `app/models.py`: `User`, `UserSession` tables, `owner_id` on `Link`, request/response shapes
- `app/db.py`: idempotent upgrade for the existing `link` table
- `app/main.py`: `/auth/signup`, `/auth/login`, `/auth/logout`, `/me`, `/me/links`; owner on create
- `tests/test_auth.py` (new)
- `requirements.txt`, `README.md`, `.env.example`

## Out of scope
- Email verification, password reset, OAuth, deleting accounts. (Listed as next steps.)

## Risks
- Account enumeration: same message and status for unknown email and wrong password; signup on a taken email returns the generic 409 only.
- Existing databases: covered by C5 against a database created with the old schema.

## Checks
- [C1] Signup then login sets an HttpOnly, Secure, SameSite=Lax session cookie and /me returns the user
  run: .venv/bin/pytest -q tests/test_auth.py -k "signup_login_me"
- [C2] Wrong password and unknown email get the identical 401 response
  run: .venv/bin/pytest -q tests/test_auth.py -k "same_error"
- [C3] The 6th failed login within 15 minutes is rate limited with 429
  run: .venv/bin/pytest -q tests/test_auth.py -k "rate_limit"
- [C4] Logout kills the session server-side (the old cookie no longer works) and /me needs auth
  run: .venv/bin/pytest -q tests/test_auth.py -k "logout or requires_auth"
- [C5] A database created by the previous version upgrades on startup and its old links still redirect
  run: .venv/bin/pytest -q tests/test_auth.py -k "upgrade"
- [C6] Links created while signed in show up in /me/links, and anonymous shortening still works
  run: .venv/bin/pytest -q tests/test_auth.py -k "my_links"
- [C7] The whole suite (old and new tests) and lint pass
  run: rm -f test.db && .venv/bin/pytest -q && .venv/bin/ruff check app tests
