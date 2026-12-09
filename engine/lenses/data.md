# Lens: data and database

Read for: new tables or fields, migrations, queries on hot paths, anything that deletes or changes stored data.

## Schema
- Every table: primary key, `created_at`, `updated_at`. Add `deleted_at` only if soft delete is a real requirement.
- Constraints in the database, not only in code: `NOT NULL`, `UNIQUE` (e.g. lower-cased email), foreign keys with a deliberate `ON DELETE` behaviour.
- Index every column you filter, join or sort on in a hot query. Composite index order follows the query (equality columns first, then range or sort).
- Store money as integer minor units with a currency column. Store time in UTC.
- Enums the business might extend: a lookup table or a text column with a check constraint, chosen deliberately.

## Migrations
- One migration per change, generated with the project's tool (Prisma, Alembic, Drizzle, Rails, etc. from the map). Never edit a migration that already ran elsewhere.
- **Expand, then contract.** To rename or change a column on live data: add the new one, write to both, backfill, switch reads, then drop the old one in a later release.
- Adding a NOT NULL column to a big table: add it nullable or with a default, backfill in batches, then add the constraint.
- Every migration has a tested way back (a down migration, or a written rollback note if the tool doesn't do downs).

## Queries
- No N+1: load relations with a join or a batched `IN` query.
- Every list query has a `LIMIT`.
- User input only reaches SQL through parameters, never string building.
- Long-running reports go to a read replica or a background job, not the request path.

## Dangerous operations
- Deleting or overwriting user data needs an explicit confirmation from the user in chat, a backup or a soft delete, and a check that proves only the intended rows changed.
- Seed and fixture data is clearly fake and never runs against production.
