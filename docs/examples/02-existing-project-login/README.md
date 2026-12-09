# Example 2: add login to an existing project

> **Real run, recorded on 9 December 2026**, on the project from [example 1](../01-new-project/), committed and treated as an existing codebase. All output below is copied from that session.

**Prompt:** `/100x:build add user accounts and login`

## 1. Session start
The SessionStart hook added one line to Claude's context:
```text
100x: a project map exists at .100x/map.md (up to date). Read it before exploring the repo, and use `x100 find <words>` to locate files.
```
Claude read the ~290-token map instead of the code, and found what the plan had to respect: FastAPI, SQLModel, pytest, Ruff, four routes and one table.

## 2. Two traps found from the map alone
- **Route shadowing.** `GET /{code}` catches every path, so a new `GET /me` declared after it would never run. The plan put new routes before it.
- **No migration tool.** `create_all()` never alters existing tables, so databases created by the previous version would break on the new `owner_id` column. The plan added an idempotent upgrade, and check C5 proves it against a database built with the old schema.

## 3. Plan (auth-login playbook, lenses: security, backend, data, testing)
argon2id hashing, hashed server-side session tokens in `HttpOnly; Secure; SameSite=Lax` cookies, one error for wrong email and wrong password, a login rate limit, and anonymous shortening kept working. Full plan with 7 checks: [`plan.md`](plan.md).

## 4. A real bug the tests caught
The first test run failed on the rate limit: login used the **signup** password rules, so a short wrong password got a 422 and never reached the limiter. That leaks the password policy and skips rate limiting. The fix was a separate login input shape, not a looser test.

## 5. Prove
```text
$ x100 check all
C1: PASS ... C7: PASS
$ x100 check C4 --expect-fail     # planted bug: logout no longer deletes the server-side session
C4: CAUGHT the planted bug · exit 1 · 1.09s
$ x100 done
PROVEN. The job is closed.
```
Receipts: [`report.md`](report.md) · Diff: [`changes.diff`](changes.diff) ([`diffstat.txt`](diffstat.txt)) · New files: [`changed/`](changed/)


---

<div align="center">

<a href="../../../README.md">Home</a> · <a href="../../install.md">Install</a> · <a href="../../how-it-works.md">How it works</a> · <a href="../../benchmarks.md">Benchmarks</a>

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · <a href="https://quants.md">quants.md</a> · <a href="https://hft.md">hft.md</a></sub>

</div>
