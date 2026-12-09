"""Minimal Telegram Bot API client: sendMessage only, plain text, with a timeout."""
import logging

import httpx

MAX_MESSAGE = 4096  # Telegram rejects longer messages
log = logging.getLogger(__name__)


def split_message(text: str, limit: int = MAX_MESSAGE) -> list[str]:
    """Split on line breaks where possible so every part fits Telegram's limit."""
    parts, current = [], ""
    for line in text.split("\n"):
        while len(line) > limit:  # a single overlong line: hard split
            if current:
                parts.append(current)
                current = ""
            parts.append(line[:limit])
            line = line[limit:]
        candidate = line if not current else current + "\n" + line
        if len(candidate) > limit:
            parts.append(current)
            current = line
        else:
            current = candidate
    if current or not parts:
        parts.append(current)
    return parts


class TelegramClient:
    def __init__(self, bot_token: str, client: httpx.Client | None = None):
        self._url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
        self._client = client or httpx.Client(timeout=httpx.Timeout(10.0))

    def send_message(self, chat_id: int, text: str) -> None:
        for part in split_message(text):
            try:
                res = self._client.post(self._url, json={"chat_id": chat_id, "text": part})
                res.raise_for_status()
            except httpx.HTTPError as exc:
                # Never log the URL: it contains the bot token.
                log.error("telegram sendMessage failed: %s", type(exc).__name__)
                raise
