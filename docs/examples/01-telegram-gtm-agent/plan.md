# Plan: build a Telegram agent that handles all my GTM

**Size:** large → phase 1 now · **Project:** new · **Playbook:** new-project, notifications, background-jobs · **Lenses:** product, security, backend, reliability, data, testing

## Goal
From one Telegram chat, I can capture leads, get a personalised outreach draft for each, never miss a follow-up, and get a daily GTM summary.

## Phase 1 (this run)
- `/lead Name | Company | notes` saves a lead and replies with an outreach draft
- `/followup <id> <days>` schedules a follow-up · `/due` lists what is due today
- `/leads` lists recent leads · `/digest` sends the GTM summary (also runnable from cron)

Phase 2 (listed, not built): sending outreach from email/LinkedIn, reply tracking, CRM sync.

## Decisions made for you
- Stack: FastAPI webhook + SQLModel on SQLite, because one small service is enough; `DATABASE_URL` swaps in Postgres later.
- Webhook, not polling, because Telegram pushes updates and the bot stays idle otherwise.
- Only the owner's chat may use the bot (`OWNER_CHAT_ID`), because a bot username is public and anyone can message it.
- Every webhook call must carry Telegram's `X-Telegram-Bot-Api-Secret-Token`, because the webhook URL is public.
- Updates are processed once by `update_id`, because Telegram re-sends an update whenever the webhook is slow or fails.
- Drafts come from an AI model when `ANTHROPIC_API_KEY` is set (20 s timeout), with a template fallback, so the bot always answers even when the AI call fails.
- Replies are plain text and split at Telegram's 4,096-character limit, because a long digest is rejected otherwise.

## Files
- `app/main.py` (new): webhook route, command router
- `app/models.py` (new): `Lead`, `FollowUp`, `ProcessedUpdate`
- `app/db.py` (new): engine, session, `DATABASE_URL`
- `app/telegram.py` (new): `sendMessage` client with timeout, message splitting
- `app/drafts.py` (new): AI drafter with timeout + template fallback
- `app/config.py` (new): settings read and validated once
- `app/digest.py` (new): digest builder + `python -m app.digest` for cron
- `tests/` (new), `README.md`, `.env.example`, `.gitignore`, `pyproject.toml`, `requirements*.txt`, `.github/workflows/ci.yml`

## Out of scope
- Sending emails or LinkedIn messages, reading replies, CRM sync, multiple users.

## Found during the build
- The webhook first committed the update id on its own, then did the work. A crash in between would make Telegram's retry look like a duplicate and silently drop the lead. Fixed: one transaction for both (C9).

## Risks
- A public bot used by strangers → owner allow-list (C3).
- Telegram retries creating duplicate leads → dedupe (C4).

## Checks
- [C1] /lead saves the lead and replies to the owner with an outreach draft
  run: .venv/bin/pytest -q tests/test_agent.py -k "lead_saved_and_drafted"
- [C2] A webhook call without the right secret token gets 401 and changes nothing
  run: .venv/bin/pytest -q tests/test_agent.py -k "secret"
- [C3] Messages from anyone but the owner are ignored: nothing saved, nothing sent
  run: .venv/bin/pytest -q tests/test_agent.py -k "stranger"
- [C4] Telegram re-sending the same update creates the lead once
  run: .venv/bin/pytest -q tests/test_agent.py -k "duplicate_update"
- [C5] /followup and /due show exactly the follow-ups due today
  run: .venv/bin/pytest -q tests/test_agent.py -k "followup"
- [C6] /digest counts new leads and due follow-ups, and long replies are split under 4,096 characters
  run: .venv/bin/pytest -q tests/test_agent.py -k "digest or split"
- [C7] The AI drafter sends a valid request with a timeout and falls back to the template when the AI call fails
  run: .venv/bin/pytest -q tests/test_drafts.py
- [C9] A crash while handling an update leaves nothing half-saved, and Telegram's retry is processed (no lost lead)
  run: .venv/bin/pytest -q tests/test_agent.py -k "crash"
- [C8] The full suite and lint pass
  run: rm -f test.db && .venv/bin/pytest -q && .venv/bin/ruff check app tests
