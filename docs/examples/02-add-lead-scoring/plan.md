# Plan: add lead scoring to my GTM agent

**Size:** medium · **Project:** existing (FastAPI + SQLModel + pytest, from the map) · **Playbook:** none · **Lenses:** product, data, backend, testing

## Goal
Every lead gets a 0–100 score with a one-line reason, and `/top` shows who to contact first.

## Decisions made for you
- Rule-based score, not AI, because it must be instant, free, and explainable in one line. Rules live in one file (`app/scoring.py`) so they are easy to change.
- Rules: company known +20 · decision-maker title in the notes (founder, CEO, CTO, VP, head of) +30 · buying signal in the notes (demo, pricing, trial, budget, buy) +35 · follow-up scheduled +15. Capped at 100.
- `/lead` replies with the score and the reasons; `/top` lists the 5 highest (ties: newest first).
- Existing databases: `create_all()` never adds a column to an existing table, so a small idempotent upgrade adds `lead.score` on startup, then **backfills scores for existing leads**, because otherwise every old lead would sit at 0 and `/top` would hide them.
- Scores are recomputed when a follow-up is scheduled, because that changes the score.

## Files
- `app/scoring.py` (new): rules and `score(lead, has_followup)`
- `app/models.py`: `Lead.score`
- `app/db.py`: idempotent upgrade + backfill
- `app/main.py`: score on `/lead`, rescore on `/followup`, new `/top`, help text
- `tests/test_scoring.py` (new), `README.md`

## Out of scope
- AI-based scoring, enrichment from external data, custom weights per user.

## Checks
- [C1] Each rule adds its points, scores cap at 100, and the reasons name the rules that matched
  run: .venv/bin/pytest -q tests/test_scoring.py -k "rules"
- [C2] /lead replies with the score and its reasons; /followup raises the score
  run: .venv/bin/pytest -q tests/test_scoring.py -k "reply or followup"
- [C3] /top lists the five highest-scoring leads, ties newest first
  run: .venv/bin/pytest -q tests/test_scoring.py -k "top"
- [C4] A database from phase 1 upgrades on startup and its existing leads get scored
  run: .venv/bin/pytest -q tests/test_scoring.py -k "upgrade"
- [C5] The whole suite (old and new tests) and lint pass
  run: rm -f test.db && .venv/bin/pytest -q && .venv/bin/ruff check app tests
