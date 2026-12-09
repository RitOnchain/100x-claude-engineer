# Lens: architecture

Read for: new projects, new services, anything that adds a layer or crosses module boundaries.

## Questions a senior architect asks first
- Where does this belong? Put code next to the code it changes with. A feature's route, logic, types and tests live close together.
- What is the smallest design that handles the next 10x of usage? Not 1000x. Build for the load you can see coming.
- Which parts will change often (UI, pricing rules, copy) and which rarely (data model, auth)? Keep the often-changing parts cheap to change.
- What happens when each dependency is down or slow?

## Defaults
- One deployable until there is a real reason for two. A monolith with clear modules beats microservices for a small team.
- Layers: edge (routes/controllers: parse, validate, auth) → domain (business rules, no HTTP or SQL in it) → data (queries, external APIs). Each layer only calls the one below.
- Business rules are plain functions you can test without a server or a database.
- Configuration comes from environment variables, read once at startup and validated. Fail fast on missing config.
- Shared types for anything that crosses the network (request and response shapes), generated or declared once.

## Red flags
- A "utils" or "helpers" file that becomes a dumping ground.
- An abstraction with one implementation and no second one in sight.
- Business logic inside UI components or SQL inside route handlers.
- Two sources of truth for the same data (a cache nobody invalidates, a copied table).
- Circular imports between modules.

## Record the decision
When you make a choice that is costly to reverse (database, auth approach, framework, sync vs async), write one line for it in the plan's "Decisions made for you". In larger projects, add a short `docs/decisions/NNNN-title.md` with context, decision and consequences.
