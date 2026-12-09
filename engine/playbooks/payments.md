# Playbook: payments and subscriptions

Lenses: security, backend, reliability, data, testing. Always Medium or Large.

## Decisions to state
- Provider: the one in the map, else Stripe (default). Hosted checkout (default) over a custom card form: it keeps card data off your servers.
- One-time payment or subscription; which plans and prices (ask the user for real prices; never invent them in UI copy).
- Source of truth for "is this user paid": your database, updated only by verified webhooks (default). Never the redirect back from checkout.

## Must-haves
- Prices and amounts are decided on the server from your own catalog. Never trust an amount, price id or plan from the client.
- Webhook endpoint: verify the signature with the raw body, return 2xx quickly, dedupe by event id, process idempotently, handle out-of-order events.
- Store provider ids (customer, subscription, payment intent) on your records.
- Every state change (paid, failed, cancelled, refunded) handled, including subscription renewal failures and cancellations at period end.
- Test mode keys in development; live keys only in production secrets.
- Money as integer minor units plus currency.

## Checks to prove
- Creating a checkout session for a known plan works; an unknown plan id is rejected.
- A webhook with a bad signature is rejected (400).
- Replaying the same webhook event twice changes state once.
- After a "payment succeeded" event the user's access flips to paid; after "subscription deleted" it flips back.

## Hand the user
- Which keys to set (publishable, secret, webhook secret), and the CLI command to forward webhooks locally (`stripe listen --forward-to ...`).
- A reminder that going live needs their own provider account review.
