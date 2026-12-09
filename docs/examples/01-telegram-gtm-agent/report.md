# 100x report: build a Telegram agent that handles all my GTM

> Rebuilt from `.100x/receipts.log` of the recorded run: the next job in the same folder replaced `report.md` (since fixed: `x100 done` now archives every job in `.100x/jobs/`). The log keeps exit codes, commands and timings, not output tails.

**Verdict:** PROVEN · 9 passed · 0 waived · 0 open · 1 shown able to fail

| Check | Claim | Result | Can fail? | Evidence |
|---|---|---|---|---|
| C1 | /lead saves the lead and replies to the owner with an outreach draft | PASS | - | `.venv/bin/pytest -q tests/test_agent.py -k "lead_saved_and_drafted"` → exit 0 in 0.9s |
| C2 | A webhook call without the right secret token gets 401 and changes nothing | PASS | - | `.venv/bin/pytest -q tests/test_agent.py -k "secret"` → exit 0 in 0.96s |
| C3 | Messages from anyone but the owner are ignored: nothing saved, nothing sent | PASS | yes | `.venv/bin/pytest -q tests/test_agent.py -k "stranger"` → exit 0 in 0.9s |
| C4 | Telegram re-sending the same update creates the lead once | PASS | - | `.venv/bin/pytest -q tests/test_agent.py -k "duplicate_update"` → exit 0 in 0.83s |
| C5 | /followup and /due show exactly the follow-ups due today | PASS | - | `.venv/bin/pytest -q tests/test_agent.py -k "followup"` → exit 0 in 0.9s |
| C6 | /digest counts new leads and due follow-ups, and long replies are split under 4,096 characters | PASS | - | `.venv/bin/pytest -q tests/test_agent.py -k "digest or split"` → exit 0 in 0.84s |
| C7 | The AI drafter sends a valid request with a timeout and falls back to the template when the AI call fails | PASS | - | `.venv/bin/pytest -q tests/test_drafts.py` → exit 0 in 0.74s |
| C9 | A crash while handling an update leaves nothing half-saved, and Telegram's retry is processed (no lost lead) | PASS | - | `.venv/bin/pytest -q tests/test_agent.py -k "crash"` → exit 0 in 0.88s |
| C8 | The full suite and lint pass | PASS | - | `rm -f test.db && .venv/bin/pytest -q && .venv/bin/ruff check app tests` → exit 0 in 1.36s |

Planted bug (owner check removed): `.venv/bin/pytest -q tests/test_agent.py -k "stranger"` → exit 1 in 0.91s, so C3 caught it. The check passed again after the code was restored.
