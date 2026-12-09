# Playbook: login and accounts

Lenses to read with it: security, backend, frontend, data, testing.

## First, look at the map
- Auth library already listed (NextAuth/Auth.js, Clerk, Lucia, Better Auth, Passport, Django auth, Devise, Supabase, Firebase)? **Use it.** Extend its config; don't build a second auth system.
- No library: use the framework's standard choice before hand-rolling. Hand-rolled auth is the last resort and needs every item below.

## Decisions to state in the plan (defaults)
- Method: email + password (default) | magic link | OAuth provider. Ask only if the user hinted at one.
- Session: server-side session in an `HttpOnly` cookie (default) over JWT in local storage (never).
- Signup open to anyone (default) or invite-only.
- Email verification: required before sensitive actions (default), not before first login.

## Must-haves
- Password hashing with argon2id or bcrypt; minimum length 8, check against common passwords if cheap.
- Same error for unknown email and wrong password: "Email or password is incorrect."
- Rate limit login, signup and reset per IP and per email.
- Password reset: single-use hashed token, 1 hour expiry, all sessions revoked after reset.
- Logout destroys the session on the server.
- Protected routes redirect to login and come back to where the user was (allow-listed internal paths only, no open redirect).
- Unique index on lower-cased email.
- Login form: labels, `autocomplete="email"` / `current-password`, show/hide password, disabled button while submitting, error shown without clearing the email.

## Checks to prove
- Right password signs in and sets a session cookie with HttpOnly and Secure.
- Wrong password and unknown email return the same message and status.
- A protected page redirects a signed-out user to login.
- Too many attempts get rate limited.
- Logout ends the session (the old cookie no longer works).
- Existing test suite still passes.

## Hand the user
- The secret to set (e.g. `AUTH_SECRET`) and how to generate it (`openssl rand -base64 32`).
- OAuth: the exact callback URL to register with the provider.
