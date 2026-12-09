# Lens: reliability and operations

Read for: anything that runs in production, talks to other services, runs on a schedule, or handles money or messages.

## Failure is normal
- Every network call can hang, fail or succeed twice. Timeouts on everything; retries only on idempotent operations, with backoff and jitter.
- When a dependency is down, degrade instead of crashing: show cached data, queue the work, or return a clear "try again" error.
- Background jobs are idempotent and safe to re-run. They record progress so a crash halfway doesn't redo finished work.
- Webhooks: verify the signature, respond 2xx fast, process asynchronously, and dedupe on the event id.

## Know when it breaks
- Structured logs (JSON) with a request id that follows a request across services.
- Error tracking (Sentry or what the project has) on server and client, with releases tagged.
- A health endpoint that checks the app and its database, for the load balancer or uptime monitor.
- For anything that moves money or sends messages: a metric or log you can count (succeeded, failed, retried).

## Change safely
- Config and feature flags let you turn a feature off without a deploy.
- Database changes follow expand-then-contract (see the data lens).
- Know how to roll back: the previous build can be redeployed, and its database schema still works.

## Limits
- Rate limit public endpoints. Cap request body size. Cap job concurrency so one burst doesn't starve everything else.
