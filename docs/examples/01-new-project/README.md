# Example 1: a new project from one prompt

> **Real run, recorded on 9 December 2026.** Claude followed `/100x:build` step by step in an empty folder. Every command output below was copied from that session. The project it produced is in [`project/`](project/).

**Prompt:** `/100x:build build a URL shortener API`

## 1. Know the project
```text
$ x100 map
map: .100x/map.md (new project, 0 files, 0 routes, 0 models, 0 env vars)
```
New project, so the new-project playbook applied: a virtual env, pinned dependencies, lint, tests, README, `.env.example`, `.gitignore` and CI.

## 2. Plan
Sized **medium**, with lenses architecture, api, backend, data, security and testing. The full plan is in [`plan.md`](plan.md). Decisions made without asking the user:
- FastAPI + SQLModel + SQLite (swap `DATABASE_URL` for Postgres later)
- random 7-character codes, so links can't be enumerated
- the same URL twice returns the same code (idempotent create)
- only `http`/`https` URLs, so `javascript:` links can't be planted
- 307 redirects, so browsers don't cache them forever

## 3. The stop guard, live
Right after `x100 plan start`, the Stop hook got the JSON Claude Code sends when Claude tries to finish:
```json
{
    "decision": "block",
    "reason": "100x guard: the job \"build a URL shortener API\" is not proven yet (C1 NOT RUN, C2 NOT RUN, C3 NOT RUN, C4 NOT RUN, C5 NOT RUN, C6 NOT RUN). Run the open checks with `x100 check <id>` ..."
}
```
A second attempt in the same turn (`stop_hook_active: true`) is let through, so it can never loop.

## 4. Build and prove
Tests were written first and failed (nothing existed yet). Lint then flagged non-idiomatic dependency injection, fixed with FastAPI's `Annotated` style rather than silenced.
```text
$ x100 check all
C1: PASS · exit 0 · 0.82s · .venv/bin/pytest -q tests/test_links.py -k "create_and_redirect"
...
C6: PASS · exit 0 · 0.9s · rm -f test.db && .venv/bin/pytest -q
```
**Can the riskiest check fail?** The scheme check was disabled on purpose:
```text
$ x100 check C3 --expect-fail
C3: CAUGHT the planted bug · exit 1 · 0.87s · .venv/bin/pytest -q tests/test_links.py -k "rejects"
```
The change was undone and C3 passed again.

## 5. A flaw found by running it for real
Running the server with curl showed `created_at` without a timezone (`2026-12-09T12:12:06.866464`), which breaks the API lens's "ISO 8601 UTC" rule. After the fix, every receipt turned **STALE**, because the code changed. All six were re-run, and `x100 done` closed the job:
```text
PROVEN. The job is closed.
```
Full receipts: [`report.md`](report.md). The map after the build: [`map-after.md`](map-after.md).


---

<div align="center">

<a href="../../../README.md">Home</a> · <a href="../../install.md">Install</a> · <a href="../../how-it-works.md">How it works</a> · <a href="../../benchmarks.md">Benchmarks</a>

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · <a href="https://quants.md">quants.md</a> · <a href="https://hft.md">hft.md</a></sub>

</div>
