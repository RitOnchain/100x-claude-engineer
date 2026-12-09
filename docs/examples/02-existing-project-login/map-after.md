# Project map: shortlink

<!-- built by 100x 0.1.0 from commit 75e03dc; refresh: x100 map -->

**Status:** existing project · 17 files · 664 lines read

## Stack
- Languages: Python (10)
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
- `app/` 6 files (.py): app routes / screens
- `tests/` 4 files (.py): tests

## Entry points
- `app/main.py`

## Routes (9)
- POST `/auth/login` → `app/main.py:68`
- POST `/auth/logout` → `app/main.py:81`
- POST `/auth/signup` → `app/main.py:52`
- GET `/health` → `app/main.py:101`
- POST `/links` → `app/main.py:106`
- GET `/links/{code}` → `app/main.py:129`
- GET `/me` → `app/main.py:89`
- GET `/me/links` → `app/main.py:94`
- GET `/{code}` → `app/main.py:137`

## Data models (4)
- `Link` (table) → `app/models.py:31`
- `User` (table) → `app/models.py:16`
- `UserSession` (table) → `app/models.py:23`
- `link` (sql) → `tests/test_auth.py:90`

## Environment variables (1)
`DATABASE_URL`

## How to use this map
- Read this file instead of exploring the repo. Open only the files a task needs.
- Find files for a task with `x100 find <words>` (searches symbols, routes, models and paths).
- Follow the stack and tooling above. Do not add a library that duplicates one already listed.
