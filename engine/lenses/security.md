# Lens: security

Read for: auth, sessions, permissions, user input, file handling, payments, secrets, anything public.

## Identity and sessions
- Passwords: hash with argon2id (or bcrypt cost 12+ if that is what the stack has). Never store, log or email a password.
- Same response and similar timing for "wrong email" and "wrong password", on login, signup and password reset. Don't reveal which accounts exist.
- Rate limit login, signup, reset and any OTP endpoint per IP and per account (default: 5 attempts per 15 minutes, then a cooldown).
- Session cookies: `HttpOnly`, `Secure`, `SameSite=Lax` (or `Strict`), sensible expiry, rotated on login and privilege change, destroyed on logout server-side.
- Prefer server sessions or the framework's auth library over hand-rolled JWTs. If JWTs: short expiry, rotate refresh tokens, verify algorithm and audience.
- Reset and magic-link tokens: random 32+ bytes, stored hashed, single use, expire within an hour.

## Authorization
- Check ownership or role on **every** read and write of a private resource, on the server. Hiding a button is not authorization.
- Default deny: new routes are private unless marked public.
- Multi-tenant data: every query is scoped by tenant id; add a test that user A cannot read user B's record.

## Input and output
- Validate all input with a schema. Escape output by default (framework templating); never `dangerouslySetInnerHTML` / `v-html` with user content without a sanitizer.
- SQL and shell: parameters only. No user input in `exec`, `eval`, file paths or redirects without an allow-list.
- CSRF protection on cookie-authenticated state-changing requests (framework built-in, or SameSite plus an origin check).
- Uploads: see the file-upload playbook. Never trust the extension or the client's content type.

## Secrets
- Secrets live in environment variables or a secret manager, never in code, git history, client bundles or logs.
- Anything prefixed for the browser (`NEXT_PUBLIC_`, `VITE_`) is public. Never put a secret there.
- `.env` is gitignored; `.env.example` lists every variable with a fake value.

## Headers and transport
- HTTPS only in production. Set `Strict-Transport-Security`, a Content-Security-Policy that fits the app, `X-Content-Type-Options: nosniff`, and `Referrer-Policy`.
- CORS: an explicit allow-list of origins. Never `*` with credentials.

## Dependencies
- Use the lockfile. Don't add a package for something a few lines can do. Check new packages are maintained and widely used.
