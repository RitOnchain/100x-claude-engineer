# Playbook: file uploads

Lenses: security, backend, frontend, reliability.

## Decisions to state
- Storage: object storage (S3, R2, GCS, Supabase Storage, whatever the map lists) with direct browser upload through a short-lived pre-signed URL (default). Local disk only for prototypes, and say so.
- Allowed types and max size (default: images up to 10 MB; documents up to 25 MB).
- Public or private files. Private (default) are served through short-lived signed URLs after an authorization check.

## Must-haves
- Check type by content (magic bytes) on the server or in a post-upload step, not by extension or the client's content type.
- Enforce size limits on the server and in the pre-signed policy.
- Generate the storage key yourself (random id plus a safe extension). Never use the user's file name as a path.
- Strip EXIF location data from user photos if they become public.
- Images: create resized variants; never serve a 12 MB original in a list.
- Record each file in the database with owner, size, type and status (pending, ready, failed).
- UI: progress bar, cancel, clear error on wrong type or size, retry.

## Checks to prove
- An allowed file uploads and is retrievable by its owner.
- A file over the size limit is rejected.
- A renamed executable with an image extension is rejected.
- Another user cannot fetch a private file.
