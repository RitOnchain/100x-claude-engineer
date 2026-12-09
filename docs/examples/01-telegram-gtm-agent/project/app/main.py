"""Telegram webhook for the GTM agent."""
import logging
import secrets
from contextlib import asynccontextmanager
from datetime import datetime, timedelta, timezone

from fastapi import FastAPI, Request, Response
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select

from app.config import Settings
from app.db import init_db, session
from app.digest import build_digest, due_followups
from app.drafts import AIDrafter, TemplateDrafter
from app.models import FollowUp, Lead, ProcessedUpdate
from app.telegram import TelegramClient

log = logging.getLogger(__name__)
HELP = ("Commands:\n"
        "/lead Name | Company | notes  save a lead and get an outreach draft\n"
        "/followup <id> <days>  remind me to follow up\n"
        "/due  follow-ups due today\n"
        "/leads  the 10 most recent leads\n"
        "/digest  today's GTM summary")


def _utc(clock) -> datetime:
    return clock().astimezone(timezone.utc)


def handle(text: str, s: Session, drafter, clock) -> str:
    command, _, rest = text.strip().partition(" ")
    command = command.split("@")[0].lower()
    if command == "/lead":
        fields = [p.strip() for p in rest.split("|")]
        name = fields[0] if fields else ""
        if not name:
            return "Usage: /lead Name | Company | notes"
        lead = Lead(name=name[:200], company=(fields[1] if len(fields) > 1 else "")[:200],
                    notes=(" | ".join(fields[2:]) if len(fields) > 2 else "")[:2000],
                    created_at=_utc(clock).replace(tzinfo=None))
        s.add(lead)
        s.flush()  # assigns lead.id; the webhook commits once, together with the update id
        return f"Lead #{lead.id} saved: {lead.name} ({lead.company or 'no company'})\n\nDraft:\n{drafter.draft(lead)}"
    if command == "/followup":
        args = rest.split()
        if len(args) != 2 or not all(a.isdigit() for a in args):
            return "Usage: /followup <lead id> <days from today>"
        lead = s.get(Lead, int(args[0]))
        if not lead:
            return f"No lead #{args[0]}."
        due_on = _utc(clock).date() + timedelta(days=int(args[1]))
        s.add(FollowUp(lead_id=lead.id, due_on=due_on))
        return f"Follow-up for {lead.name} set for {due_on.isoformat()}."
    if command == "/due":
        due = due_followups(s, _utc(clock).date())
        if not due:
            return "Nothing due today."
        return "Due today:\n" + "\n".join(f"#{lead.id} {lead.name} ({lead.company})" for _, lead in due)
    if command == "/leads":
        rows = list(s.exec(select(Lead).order_by(Lead.id.desc()).limit(10)))
        if not rows:
            return "No leads yet. Add one with /lead Name | Company | notes"
        return "\n".join(f"#{lead.id} {lead.name} ({lead.company})" for lead in rows)
    if command == "/digest":
        return build_digest(s, _utc(clock))
    return HELP


def create_app(settings: Settings | None = None, telegram=None, drafter=None, clock=None) -> FastAPI:
    settings = settings or Settings.from_env()
    telegram = telegram or TelegramClient(settings.bot_token)
    if drafter is None:
        drafter = (AIDrafter(settings.anthropic_api_key, settings.anthropic_model, settings.sender_name)
                   if settings.anthropic_api_key and settings.anthropic_model else TemplateDrafter())
    clock = clock or (lambda: datetime.now(timezone.utc))

    @asynccontextmanager
    async def lifespan(_: FastAPI):
        init_db()
        yield

    app = FastAPI(title="gtm-agent", lifespan=lifespan)

    @app.get("/health")
    def health() -> dict:
        return {"status": "ok"}

    @app.post("/telegram/webhook")
    async def webhook(request: Request) -> Response:
        given = request.headers.get("X-Telegram-Bot-Api-Secret-Token", "")
        if not secrets.compare_digest(given, settings.webhook_secret):
            return Response(status_code=401)
        try:
            update = await request.json()
            update_id = int(update["update_id"])
        except (ValueError, KeyError, TypeError):
            return Response(status_code=400)
        message = update.get("message") or {}
        chat_id = (message.get("chat") or {}).get("id")
        text = message.get("text")
        if chat_id != settings.owner_chat_id or not isinstance(text, str):
            return Response(status_code=200)  # strangers and non-text updates: acknowledge, do nothing
        # One transaction: the update id and the work it caused commit together, or not at all.
        # If handling crashes, nothing is recorded and Telegram's retry is processed normally.
        with session() as s:
            s.add(ProcessedUpdate(update_id=update_id))
            try:
                s.flush()
            except IntegrityError:
                return Response(status_code=200)  # Telegram re-sent an update we already handled
            reply = handle(text, s, drafter, clock)
            s.commit()
        try:
            telegram.send_message(chat_id, reply)
        except Exception:  # noqa: BLE001  the update is recorded; Telegram must not re-send it
            log.exception("could not deliver the reply")
        return Response(status_code=200)

    return app
