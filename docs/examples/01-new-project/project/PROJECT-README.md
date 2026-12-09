# shortlink

A small URL shortener API: `POST /links` turns a long URL into a 7-character code, and `GET /{code}` redirects to it.

## Run it

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/uvicorn app.main:app --reload
```

Then:

```bash
curl -s -X POST localhost:8000/links -H 'content-type: application/json' -d '{"url":"https://example.com"}'
curl -si localhost:8000/<code>            # 307 redirect
curl -s localhost:8000/links/<code>       # click count
```

## Test

```bash
.venv/bin/pytest -q
.venv/bin/ruff check app tests
```

## Configuration

| Variable | Default | Purpose |
|---|---|---|
| `DATABASE_URL` | `sqlite:///./shortlink.db` | Database connection. Use Postgres in production. |

## Behaviour worth knowing

- Codes are random, not sequential, so links can't be enumerated.
- Submitting a URL that already has a code returns the existing code (200) instead of a new one (201).
- Only `http` and `https` URLs up to 2,048 characters are accepted.
- Redirects use 307 so browsers don't cache them permanently.
- Errors use one shape: `{"error": {"code": "...", "message": "..."}}`.
