# Playbook: CRUD resource (API plus optional UI)

Lenses: api, backend, data, security, testing (plus frontend if there is UI).

## Decisions to state
- Who owns a record (user, team, tenant) and who may read or change it.
- Hard delete (default for non-critical data) or soft delete (default for anything users might want back, or anything referenced by money or audit).
- Pagination: cursor (default) or offset for small admin tables.

## Build order
1. Schema and migration: fields, constraints, owner foreign key, indexes for list filters.
2. Validation schemas for create and update (update is partial).
3. Data functions: create, get by id (scoped to owner), list (scoped, paginated, filtered), update, delete.
4. Routes: thin, validate → authorize → call data function → shape response.
5. UI (if any): list with the five states, create/edit form, delete with confirmation.

## Must-haves
- Every query scoped to the owner or tenant. Another user's id returns 404.
- Unknown fields rejected on create and update. Server sets owner, timestamps and ids, never the client.
- List endpoints have a limit and a stable sort (created_at plus id).
- Delete confirms in the UI and is idempotent in the API (deleting twice is not an error).

## Checks to prove
- Create → read back the same values.
- List returns only the caller's records, paginated.
- Update changes only allowed fields.
- User B gets 404 on user A's record (read, update, delete).
- Invalid body gets 400 with the error shape.
