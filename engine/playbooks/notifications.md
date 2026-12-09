# Playbook: email and notifications

Lenses: reliability, backend, security, product.

## Decisions to state
- Provider: the one in the map, else a transactional email service with an API (Resend, Postmark, SES). Never send through a personal SMTP account.
- Channels: email (default), in-app, push. Start with one.

## Must-haves
- Send from a background job, not the request, with retries.
- Idempotency key per notification so retries never double-send.
- Templates with a plain-text version; no user input rendered as raw HTML.
- Unsubscribe link and preference storage for anything that isn't strictly transactional.
- Respect user preferences before sending; record what was sent and when.
- In development, send to a local catcher or log instead of real inboxes.
- Sender domain set up with SPF, DKIM and DMARC (tell the user; it's their DNS).

## Checks to prove
- Triggering the event queues exactly one message with the right recipient and subject.
- Re-running the job does not send twice.
- A user who opted out gets nothing.
