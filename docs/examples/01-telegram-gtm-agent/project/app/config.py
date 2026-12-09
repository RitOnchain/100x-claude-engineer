"""Settings, read from the environment once and validated at startup."""
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    bot_token: str
    webhook_secret: str
    owner_chat_id: int
    anthropic_api_key: str | None = None
    anthropic_model: str | None = None
    sender_name: str = "me"

    @classmethod
    def from_env(cls) -> "Settings":
        required = ("TELEGRAM_BOT_TOKEN", "TELEGRAM_WEBHOOK_SECRET", "OWNER_CHAT_ID")
        missing = [k for k in required if not os.environ.get(k)]
        if missing:
            raise RuntimeError(f"Missing environment variables: {', '.join(missing)}. See .env.example.")
        try:
            owner = int(os.environ["OWNER_CHAT_ID"])
        except ValueError as exc:
            raise RuntimeError("OWNER_CHAT_ID must be your numeric Telegram chat id.") from exc
        return cls(
            bot_token=os.environ["TELEGRAM_BOT_TOKEN"],
            webhook_secret=os.environ["TELEGRAM_WEBHOOK_SECRET"],
            owner_chat_id=owner,
            anthropic_api_key=os.environ.get("ANTHROPIC_API_KEY") or None,
            anthropic_model=os.environ.get("ANTHROPIC_MODEL") or None,
            sender_name=os.environ.get("SENDER_NAME", "me"),
        )
