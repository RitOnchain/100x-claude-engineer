from datetime import timedelta

from sqlmodel import Session, select

from app.db import engine
from app.models import Lead
from app.telegram import MAX_MESSAGE, split_message
from tests.conftest import OWNER, send


def leads():
    with Session(engine) as s:
        return list(s.exec(select(Lead)))


def test_lead_saved_and_drafted(bot):
    client, telegram, _ = bot
    res = send(client, "/lead Ada Lovelace | Analytical Engines | met at PyCon, wants a demo")
    assert res.status_code == 200
    [lead] = leads()
    assert (lead.name, lead.company, lead.notes) == ("Ada Lovelace", "Analytical Engines", "met at PyCon, wants a demo")
    [(chat, text)] = telegram.sent
    assert chat == OWNER
    assert "Lead #1 saved" in text
    assert "Hi Ada Lovelace, loved what Analytical Engines is doing." in text


def test_lead_needs_a_name(bot):
    client, telegram, _ = bot
    send(client, "/lead   ")
    assert leads() == []
    assert "Usage: /lead" in telegram.sent[0][1]


def test_wrong_or_missing_secret_is_rejected(bot):
    client, telegram, _ = bot
    assert send(client, "/lead Eve | Evil Corp", secret=None).status_code == 401
    assert send(client, "/lead Eve | Evil Corp", secret="guess").status_code == 401
    assert leads() == [] and telegram.sent == []


def test_stranger_is_ignored(bot):
    client, telegram, _ = bot
    res = send(client, "/lead Mallory | Spam Inc", chat_id=99)
    assert res.status_code == 200
    assert leads() == [] and telegram.sent == []


def test_duplicate_update_is_processed_once(bot):
    client, telegram, _ = bot
    send(client, "/lead Grace Hopper | Navy", update_id=7)
    send(client, "/lead Grace Hopper | Navy", update_id=7)
    assert len(leads()) == 1
    assert len(telegram.sent) == 1


def test_followup_shows_up_when_due(bot):
    client, telegram, clock = bot
    send(client, "/lead Linus | Kernel Co")
    send(client, "/followup 1 3")
    assert "Follow-up for Linus set for 2026-12-12" in telegram.sent[-1][1]
    clock.now += timedelta(days=2)
    send(client, "/due")
    assert "Nothing due today" in telegram.sent[-1][1]
    clock.now += timedelta(days=1)
    send(client, "/due")
    assert "#1 Linus (Kernel Co)" in telegram.sent[-1][1]


def test_followup_for_unknown_lead(bot):
    client, telegram, _ = bot
    send(client, "/followup 999 2")
    assert "No lead #999" in telegram.sent[-1][1]


def test_digest_counts(bot):
    client, telegram, clock = bot
    send(client, "/lead Old Lead | Past Inc")
    clock.now += timedelta(days=2)
    send(client, "/lead Ana | A Co")
    send(client, "/lead Bo | B Co")
    send(client, "/followup 2 0")
    send(client, "/digest")
    text = telegram.sent[-1][1]
    assert "New leads (last 24h): 2" in text
    assert "Follow-ups due: 1" in text
    assert "Total leads: 3" in text


def test_long_replies_are_split():
    text = "\n".join(f"line {i} " + "x" * 50 for i in range(400))
    parts = split_message(text)
    assert len(parts) > 1
    assert all(len(p) <= MAX_MESSAGE for p in parts)
    assert "\n".join(parts) == text


def test_unknown_command_gets_help(bot):
    client, telegram, _ = bot
    send(client, "hello?")
    assert "/lead" in telegram.sent[-1][1] and "/digest" in telegram.sent[-1][1]


def test_crash_mid_update_is_retried_not_lost(bot):
    """If handling crashes, Telegram re-sends the update; it must not be dropped as a duplicate."""
    client, telegram, _ = bot
    from fastapi.testclient import TestClient

    from app.main import create_app
    from tests.conftest import SECRET, FakeDrafter, FakeTelegram, update

    class ExplodingDrafter:
        def draft(self, lead):
            raise RuntimeError("model crashed")

    from app.config import Settings
    settings = Settings(bot_token="123:abc", webhook_secret=SECRET, owner_chat_id=OWNER)
    crashing = TestClient(create_app(settings=settings, telegram=FakeTelegram(), drafter=ExplodingDrafter()),
                          raise_server_exceptions=False)
    body = update("/lead Retry Me | Flaky Co", update_id=555)
    headers = {"X-Telegram-Bot-Api-Secret-Token": SECRET}
    assert crashing.post("/telegram/webhook", json=body, headers=headers).status_code == 500
    assert leads() == []
    healthy = TestClient(create_app(settings=settings, telegram=telegram, drafter=FakeDrafter()))
    assert healthy.post("/telegram/webhook", json=body, headers=headers).status_code == 200
    assert [lead.name for lead in leads()] == ["Retry Me"]
