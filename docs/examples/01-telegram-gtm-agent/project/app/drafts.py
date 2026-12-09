"""Outreach drafts: an AI model when configured, a template otherwise or when the AI call fails."""
import logging

import httpx

from app.models import Lead

log = logging.getLogger(__name__)
API_URL = "https://api.anthropic.com/v1/messages"


def template_draft(lead: Lead) -> str:
    where = f" at {lead.company}" if lead.company else ""
    hook = f" You mentioned: {lead.notes}." if lead.notes else ""
    return (f"Hi {lead.name.split()[0]}, great to connect{where}.{hook} "
            "Would a 15-minute call next week be useful? Happy to work around your schedule.")


class TemplateDrafter:
    def draft(self, lead: Lead) -> str:
        return template_draft(lead)


class AIDrafter:
    def __init__(self, api_key: str, model: str, sender: str = "me", client: httpx.Client | None = None):
        self._key, self._model, self._sender = api_key, model, sender
        self._client = client or httpx.Client()

    def draft(self, lead: Lead) -> str:
        prompt = (f"Write a short, friendly first outreach message (under 80 words, plain text, no subject line) "
                  f"from {self._sender} to {lead.name} at {lead.company or 'their company'}. "
                  f"Context: {lead.notes or 'none'}. End with one clear, low-pressure ask.")
        try:
            res = self._client.post(
                API_URL,
                headers={"x-api-key": self._key, "anthropic-version": "2023-06-01", "content-type": "application/json"},
                json={"model": self._model, "max_tokens": 300, "messages": [{"role": "user", "content": prompt}]},
                timeout=httpx.Timeout(20.0),
            )
            res.raise_for_status()
            text = "".join(b.get("text", "") for b in res.json().get("content", []) if b.get("type") == "text").strip()
            return text or template_draft(lead)
        except (httpx.HTTPError, ValueError) as exc:
            log.warning("AI draft failed (%s); using the template", type(exc).__name__)
            return template_draft(lead)
