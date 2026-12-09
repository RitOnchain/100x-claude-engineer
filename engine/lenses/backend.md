# Lens: backend

Read for: any server code, route handler, service, worker or integration.

## Every handler
- **Validate at the edge.** Parse the request body, query and params with a schema (Zod, Pydantic, Joi, etc., whatever the map lists). Reject unknown fields on writes. Never trust a client-sent id, role, price or owner.
- **Authorize every request**, not just authenticate. "Is this user allowed to touch this record?" is checked in the handler or a policy, every time.
- **Return honest status codes.** 400 bad input, 401 not signed in, 403 not allowed, 404 not found (also for records the user may not see), 409 conflict, 422 valid shape but rule broken, 429 rate limited, 5xx only for our faults.
- **One error shape** for the whole API, e.g. `{ "error": { "code": "...", "message": "..." } }`. Never leak stack traces or SQL to clients.

## Writes and retries
- **Idempotency.** Any write that a client or a queue might retry (payments, orders, emails, webhooks) takes an idempotency key or a natural unique key, and a repeat returns the first result instead of acting twice.
- **Transactions** around writes that must succeed or fail together. Keep them short; no network calls inside a transaction.
- **Concurrency.** Two requests editing the same row: use a version column, a conditional update, or a row lock. Decide which, don't ignore it.

## Calls to other services
- Every outbound call has a **timeout** (default 5 s for user-facing paths, longer only with a reason).
- **Retry** only idempotent calls, with exponential backoff and jitter, max 3 attempts.
- Wrap third-party SDKs in one small module so the rest of the code doesn't depend on their shapes.

## Latency budget
- Set one for user-facing endpoints (default: p95 under 300 ms for reads, under 800 ms for writes). Anything slower moves to a background job and the client polls or gets notified.
- No N+1 queries: fetch related rows in one query or a batched one.
- Paginate every list endpoint (default 20, max 100). Never return an unbounded list.

## Logging
- One structured log line per request: route, status, duration, user id (not email), request id.
- Never log passwords, tokens, full card numbers, or full request bodies of auth routes.
