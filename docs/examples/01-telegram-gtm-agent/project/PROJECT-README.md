# gtm-agent

A Telegram agent for your go-to-market: capture leads from your phone, get an outreach draft for each, never miss a follow-up, and get a daily summary.

| Command | What it does |
|---|---|
| `/lead Name \| Company \| notes` | Saves the lead and replies with an outreach draft |
| `/followup <id> <days>` | Reminds you to follow up |
| `/due` | Follow-ups due today |
| `/leads` | The 10 most recent leads |
| `/digest` | Today's summary: new leads, follow-ups due, total |

Drafts are written by Claude when `ANTHROPIC_API_KEY` and `ANTHROPIC_MODEL` are set, and by a template otherwise (also used if the AI call fails or takes over 20 seconds).

## Run it

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements-dev.txt
cp .env.example .env    # fill in the values
set -a && . ./.env && set +a
.venv/bin/uvicorn app.main:create_app --factory --port 8000
```

Expose the port over HTTPS (your host, or a tunnel while testing), then register the webhook with the same secret:

```bash
curl "https://api.telegram.org/bot$TELEGRAM_BOT_TOKEN/setWebhook" \
  -d "url=https://YOUR-HOST/telegram/webhook" -d "secret_token=$TELEGRAM_WEBHOOK_SECRET"
```

Daily digest from cron: `0 8 * * * cd /path/to/gtm-agent && .venv/bin/python -m app.digest`

## Test

```bash
.venv/bin/pytest -q && .venv/bin/ruff check app tests
```

Tests use a fake Telegram and a fake AI model; nothing leaves your machine.

## Safety

- Only `OWNER_CHAT_ID` can use the bot; other chats are ignored.
- Every webhook call must carry Telegram's secret token header, or it gets 401.
- Telegram re-sends updates; each update is processed once, in one transaction with the work it causes.
- The bot token is never logged.
