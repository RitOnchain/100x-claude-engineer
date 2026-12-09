# Playbook: search and filtering

Lenses: data, performance, frontend, security.

## Decisions to state
- Engine: the database first (Postgres full-text or trigram, SQLite FTS5, MySQL full-text). A dedicated engine (Meilisearch, Typesense, Elasticsearch) only when the data or features need it; say why.
- What is searchable (fields), what is filterable (allow-listed), how results sort (relevance, then recency).

## Must-haves
- Query input is length-limited and passed as a parameter. Filters come from an allow-list, never raw column names.
- An index that serves the search (full-text index, trigram index) checked with the query plan.
- Results scoped to what the user may see.
- Pagination on results.
- UI: debounce typing (about 250 ms), show "searching", show "no results for X" with a way to clear filters, keep the query in the URL so results can be shared and survive a refresh.

## Checks to prove
- A known record is found by a word in its title.
- A record the user may not see is never returned.
- Filters combine correctly (AND), and an unknown filter is rejected or ignored as documented.
