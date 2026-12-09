# Project map: shortlink

<!-- built by 100x 0.1.0 from commit no-git; refresh: x100 map -->

**Status:** existing project · 15 files · 310 lines read

## Stack
- Languages: Python (8)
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
- `app/` 5 files (.py): app routes / screens
- `tests/` 3 files (.py): tests

## Entry points
- `app/main.py`

## Routes (4)
- GET `/health` → `app/main.py:38`
- POST `/links` → `app/main.py:43`
- GET `/links/{code}` → `app/main.py:66`
- GET `/{code}` → `app/main.py:74`

## Data models (1)
- `Link` (table) → `app/models.py:15`

## Environment variables (1)
`DATABASE_URL`

## How to use this map
- Read this file instead of exploring the repo. Open only the files a task needs.
- Find files for a task with `x100 find <words>` (searches symbols, routes, models and paths).
- Follow the stack and tooling above. Do not add a library that duplicates one already listed.
