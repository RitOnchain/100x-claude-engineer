"""The daily GTM summary. Run `python -m app.digest` from cron to get it every morning."""
from datetime import datetime, timedelta

from sqlmodel import Session, func, select

from app.models import FollowUp, Lead


def due_followups(s: Session, today):
    query = (select(FollowUp, Lead).join(Lead, Lead.id == FollowUp.lead_id)
             .where(FollowUp.due_on <= today, FollowUp.done == False)  # noqa: E712
             .order_by(FollowUp.due_on, Lead.id))
    return list(s.exec(query))


def build_digest(s: Session, now: datetime) -> str:
    naive_now = now.replace(tzinfo=None)
    new = s.exec(select(func.count()).select_from(Lead).where(Lead.created_at >= naive_now - timedelta(hours=24))).one()
    total = s.exec(select(func.count()).select_from(Lead)).one()
    due = due_followups(s, now.date())
    lines = [f"GTM digest for {now.date().isoformat()}",
             f"New leads (last 24h): {new}",
             f"Follow-ups due: {len(due)}",
             f"Total leads: {total}"]
    lines += [f"  #{lead.id} {lead.name} ({lead.company})" for _, lead in due]
    return "\n".join(lines)


def main() -> None:
    from datetime import timezone

    from app.config import Settings
    from app.db import init_db, session
    from app.telegram import TelegramClient

    settings = Settings.from_env()
    init_db()
    with session() as s:
        text = build_digest(s, datetime.now(timezone.utc))
    TelegramClient(settings.bot_token).send_message(settings.owner_chat_id, text)


if __name__ == "__main__":
    main()
