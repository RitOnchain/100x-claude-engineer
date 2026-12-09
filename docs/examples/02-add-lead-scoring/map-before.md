# Project map: gtm-agent

<!-- built by 100x 0.1.0 from commit 32e97d8; refresh: x100 map -->

**Status:** existing project · 19 files · 661 lines read

## Stack
- Languages: Python (12)
- Frameworks: FastAPI
- Data: SQLModel
- Tests: pytest
- Tooling: Ruff, GitHub Actions
- Package manager: pip · manifests: pyproject.toml, requirements.txt, requirements-dev.txt

## Commands
- `pytest`

## Folders
- `.github/` 1 files (.yml): CI workflows
- `.github/workflows/` 1 files (.yml)
- `app/` 8 files (.py): app routes / screens
- `tests/` 4 files (.py): tests

## Entry points
- `app/main.py`

## Routes (2)
- GET `/health` → `app/main.py:85`
- POST `/telegram/webhook` → `app/main.py:89`

## Data models (3)
- `FollowUp` (table) → `app/models.py:14`
- `Lead` (table) → `app/models.py:6`
- `ProcessedUpdate` (table) → `app/models.py:21`

## Environment variables (7)
`ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, `DATABASE_URL`, `OWNER_CHAT_ID`, `SENDER_NAME`, `TELEGRAM_BOT_TOKEN`, `TELEGRAM_WEBHOOK_SECRET`

## How to use this map
- Read this file instead of exploring the repo. Open only the files a task needs.
- Find files for a task with `x100 find <words>` (searches symbols, routes, models and paths).
- Follow the stack and tooling above. Do not add a library that duplicates one already listed.
