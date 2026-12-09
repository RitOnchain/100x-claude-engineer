# Lens: testing

Read for: every Medium or Large task, and any bug fix.

## What to test
- Test behaviour a user or caller cares about, not implementation details. A test should survive a refactor that keeps behaviour.
- The **riskiest path first**: money, permissions, data loss, the thing that would be embarrassing in production.
- For each feature: the happy path, one invalid input, one unauthorized access, one edge (empty, max size, duplicate, concurrent).
- For a bug: a test that reproduces it, seen failing before the fix.

## Which kind
- **Unit**: pure business rules. Fast, many.
- **Integration**: a route plus its database, using the project's test database or a transaction rolled back per test. Most value per test for web apps.
- **End-to-end**: one or two critical user journeys (sign up, checkout) in a real browser with Playwright or what the project has. Few, because they are slow.

## Rules
- Use the test runner and patterns already in the project (see the map). If there are no tests, add the runner the stack expects (Vitest for Vite/Next, pytest for Python, `go test` for Go) with one passing test, and say so in the plan.
- Tests are deterministic: fixed clocks, seeded randomness, no reliance on test order or real third-party services (mock at the module boundary).
- A test that cannot fail is worthless. For the riskiest check, break the code on purpose once and see the test go red.
- Never delete, skip or loosen a failing test to make the suite pass.
