# Lens: DevOps and release

Read for: new projects, deploys, CI, environment setup, Docker, anything that changes how the app is built or shipped.

## Every project should have
- A README with: what it is, how to run it locally in under five commands, how to test it, the environment variables it needs.
- `.env.example` with every variable and a fake value. `.env` in `.gitignore`.
- A lockfile committed. Pinned runtime version (`.nvmrc`, `engines`, `.python-version`, `go` directive).
- A single command for each of: install, dev, test, lint, build. Put them where the stack expects (package.json scripts, Makefile, pyproject).
- CI on every pull request: install, lint, type check, test, build. Fast (under ~10 minutes), and required before merging.

## Deploys
- Build once, promote the same artifact through environments.
- Run database migrations as a separate, explicit step before the new code serves traffic, and make them backward compatible with the previous release.
- Health check endpoint for the platform.
- Secrets come from the platform's secret store, never from files in the image.

## Docker (when the project uses it)
- Multi-stage build, small base image, non-root user, `.dockerignore` that excludes `.git`, `node_modules`, `.env`.
- One process per container.
