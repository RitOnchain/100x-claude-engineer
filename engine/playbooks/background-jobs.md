# Playbook: background jobs and scheduled work

Lenses: reliability, backend, data, testing.

## When to use a job
- The work takes longer than the request's latency budget, calls slow or flaky services, sends email, processes files, or must retry until it succeeds.

## Decisions to state
- Queue: the one in the map (BullMQ, Celery, Sidekiq, a platform queue). For a small app with none, a database-backed job table is fine to start; say so.
- Schedules: cron expression and time zone written down (UTC by default).

## Must-haves
- Jobs are idempotent: running twice gives the same result. Use a unique job key for "do this once" work.
- Payloads carry ids, not whole objects; the job loads fresh data.
- Retries with exponential backoff and a maximum; after the last failure, move to a dead-letter list and alert.
- Timeouts per job. Concurrency limits per queue.
- Progress recorded for long jobs so a crash resumes instead of restarting.
- A way to see failed jobs and re-run one.

## Checks to prove
- Enqueuing the job and running the worker once produces the expected result.
- Running the same job twice does not duplicate the effect.
- A job whose dependency fails is retried and ends in the failed list after the max attempts.
