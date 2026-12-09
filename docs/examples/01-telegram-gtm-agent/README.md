# Example 1: a Telegram GTM agent from one prompt

```text
/100x:build a Telegram agent that handles all my GTM
```

A real run in an empty folder. Everything below comes from that run: the plan, the checks, the report and the code it built.

## What you get

A Telegram bot that only answers you. From one chat you can:

| Command | What it does |
|---|---|
| `/lead Name \| Company \| notes` | Saves the lead and replies with an outreach draft |
| `/followup <id> <days>` | Schedules a follow-up |
| `/due` | Lists the follow-ups due today |
| `/leads` | Lists recent leads |
| `/digest` | Your GTM summary for the day (can also run from cron) |

Stack: FastAPI webhook, SQLite (Postgres by changing `DATABASE_URL`), an AI model for drafts with a plain template as backup. The code is in [project/](project/), and its own setup guide is [project/PROJECT-README.md](project/PROJECT-README.md).

## 1. "All my GTM" became a phase 1 you can ship

"All my GTM" is too big for one step, so the plan sized it as **large** and split it. Phase 1 covers leads, drafts, follow-ups and the digest. Sending email or LinkedIn messages, tracking replies and CRM sync are listed as phase 2, not built. Full plan: [plan.md](plan.md).

## 2. Four risks were handled before any code

| Risk | Decision |
|---|---|
| Anyone can message a public bot | Only your chat (`OWNER_CHAT_ID`) can use it |
| The webhook URL is public | Every call must carry Telegram's secret token, or it gets 401 |
| Telegram re-sends updates when the server is slow | Each update is processed once, by `update_id` |
| The AI call can hang or fail | 20-second timeout, then a template draft, so the bot always answers |

Long replies are also split under Telegram's 4,096-character limit, because Telegram rejects longer messages.

## 3. Review caught a real bug

The first version saved the update id first and did the work second. If the server crashed in between, Telegram's retry would look like a duplicate and **the lead would be lost without a trace**. The fix puts both in one transaction, and check C9 now proves a crash loses nothing.

## 4. Proof, not "should work"

9 checks, each one a real command. All 9 passed. For the riskiest one (C3, strangers are ignored), the owner check was removed on purpose: C3 failed, which shows the test really guards it. Then the code was restored and C3 passed again.

```text
✓ PROVEN · 9 passed · 0 waived · 0 open · 1 shown able to fail
```

Full table: [report.md](report.md).

The server was also started for real: `/health` answered ok, a webhook call without the secret got 401, and a message from a stranger was accepted and ignored.

## Files

- [plan.md](plan.md): the plan, with the decisions, the bug found during the build and the checks
- [report.md](report.md): the receipts for every check
- [project/](project/): the code as the run left it (commit `32e97d8`)

Next: [example 2](../02-add-lead-scoring/) adds lead scoring to this same agent.
