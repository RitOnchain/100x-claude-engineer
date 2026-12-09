# Lens: performance

Read for: hot paths, list pages, dashboards, anything users complain is slow, anything that grows with data.

## Measure first
- Find the slow part before changing anything: a timing log, the database's query plan (`EXPLAIN ANALYZE`), the browser's performance panel. Write the number down; the fix is proven when the number moves.

## Usual causes, in order of how often they bite
1. **N+1 queries**: one query per item in a list. Batch or join.
2. **Missing index** on a filtered or sorted column.
3. **Unbounded work**: a list without a limit, a loop over every row, a full table scan per request.
4. **Doing it on the request path** when it could be precomputed, cached or moved to a job.
5. **Shipping too much JavaScript**: a big library for a small job, no code splitting.
6. **Chatty clients**: many small requests where one would do.

## Caching rules
- Cache only what you can invalidate. Write down what clears each cache.
- Cache close to the reader: HTTP caching for public assets, a memoized query for hot reads, a CDN for static files.
- Never cache per-user private data in a shared cache without the user in the key.

## Budgets (defaults; the project's own beat these)
- API reads p95 < 300 ms, writes < 800 ms.
- Web pages: Largest Contentful Paint < 2.5 s on a mid-range phone, interaction delay < 200 ms, layout shift < 0.1.
- Background jobs: finish within their schedule interval, or they pile up.
