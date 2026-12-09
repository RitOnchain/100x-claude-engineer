# Lens: API design

Read for: new endpoints, public APIs, anything another app or team will call.

## Shape
- Resources are nouns, plural: `GET /projects`, `POST /projects`, `GET /projects/{id}`, `PATCH /projects/{id}`, `DELETE /projects/{id}`. Actions that aren't CRUD get a sub-path verb: `POST /projects/{id}/archive`.
- Use `PATCH` for partial updates; `PUT` only when the client sends the whole object.
- IDs are opaque strings to clients (UUIDs or prefixed ids like `prj_...`). Never expose sequential ids for private data; they invite enumeration.
- Timestamps in ISO 8601 UTC. Money as integer minor units plus a currency code, never floats.
- Consistent casing across the whole API (pick the one the project already uses).

## Lists
- Cursor pagination for anything that grows (`?cursor=...&limit=20`, response includes `next_cursor`). Offset pagination only for small admin tables.
- Filtering and sorting through explicit, allow-listed query params. Never pass a client string straight into ORDER BY or a column name.

## Change without breaking
- Adding a field is safe. Removing or renaming one is a breaking change: version it (`/v2`) or keep the old field until clients move.
- Document every endpoint where the project documents things (OpenAPI if the framework generates it, otherwise a short markdown table).

## Contract checks worth writing
- Unauthenticated request → 401. Another user's record → 404. Bad body → 400 with the error shape. Happy path → expected status and fields.
