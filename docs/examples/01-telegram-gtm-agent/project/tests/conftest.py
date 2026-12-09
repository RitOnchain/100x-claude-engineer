import os
from datetime import datetime, timezone

import pytest
from fastapi.testclient import TestClient
from sqlmodel import SQLModel

os.environ.setdefault("DATABASE_URL", "sqlite:///./test.db")

from app.config import Settings  # noqa: E402
from app.db import engine  # noqa: E402
from app.main import create_app  # noqa: E402

OWNER = 42
SECRET = "test-secret-token"


class FakeTelegram:
    """Records what the bot would have sent, instead of calling Telegram."""

    def __init__(self):
        self.sent = []

    def send_message(self, chat_id, text):
        self.sent.append((chat_id, text))


class FakeDrafter:
    def draft(self, lead):
        return f"Hi {lead.name}, loved what {lead.company} is doing."


class Clock:
    def __init__(self):
        self.now = datetime(2026, 12, 9, 9, 0, tzinfo=timezone.utc)

    def __call__(self):
        return self.now


@pytest.fixture()
def bot():
    SQLModel.metadata.drop_all(engine)
    SQLModel.metadata.create_all(engine)
    settings = Settings(bot_token="123:abc", webhook_secret=SECRET, owner_chat_id=OWNER)
    telegram, clock = FakeTelegram(), Clock()
    app = create_app(settings=settings, telegram=telegram, drafter=FakeDrafter(), clock=clock)
    with TestClient(app) as client:
        yield client, telegram, clock


_next_id = [1000]


def update(text, chat_id=OWNER, update_id=None):
    if update_id is None:
        _next_id[0] += 1
        update_id = _next_id[0]
    return {"update_id": update_id, "message": {"message_id": 1, "chat": {"id": chat_id}, "text": text}}


def send(client, text, chat_id=OWNER, update_id=None, secret=SECRET):
    headers = {"X-Telegram-Bot-Api-Secret-Token": secret} if secret is not None else {}
    return client.post("/telegram/webhook", json=update(text, chat_id, update_id), headers=headers)
