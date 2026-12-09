# Playbook: new project setup

Lenses: architecture, devops, testing, product (plus the lenses for the first feature).

## Pick the stack (state it; ask only if the user named a constraint)
- The user named a stack: use it.
- Web app with UI and a backend, no preference: Next.js (App Router) with TypeScript, Tailwind, and Postgres through Prisma or Drizzle (SQLite for local-only prototypes). Auth through the framework's standard library when needed.
- API only: FastAPI with Pydantic and SQLAlchemy/SQLModel, or the user's language's mainstream equivalent.
- Script or CLI: a single-language project with its standard packaging (pyproject, package.json with `bin`, Go module).
- Prefer the current stable versions; check the official docs for setup commands instead of recalling them.

## Set up, in order
1. Scaffold with the official generator when one exists (`create-next-app`, `npm create vite`, `uv init`, `cargo new`, etc.). Don't hand-write what the generator makes.
2. Git: `git init`, a `.gitignore` for the stack (env files, build output, dependencies, `.100x/` unless the team wants to share the map).
3. Strict settings: TypeScript `strict`, a linter and formatter the stack expects, with one command each.
4. Testing: the stack's runner with one real test that passes, wired to `test` script.
5. Config: `.env.example` with every variable; config read and validated once at startup.
6. README: what it is, how to run, test and deploy, in under 30 lines.
7. CI: a workflow that installs, lints, type checks, tests and builds on every push and pull request.
8. Folder layout that groups by feature once there is more than one (`features/<name>/...` or the framework's convention), not by file type alone.

## Then build the first feature
- Use the build skill's flow on the actual feature the user asked for. The project setup is not the deliverable; the working feature is.

## Checks to prove (typical)
- Install from a clean clone works with the documented command.
- Lint, type check and tests pass.
- The production build succeeds.
- The first feature's own checks.
