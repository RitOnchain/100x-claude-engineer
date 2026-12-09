# Changelog

## 0.1.1 (2026-12-09)

- `x100 done` now keeps each proven job's plan and report in `.100x/jobs/`, so the next job never overwrites them.
- `x100 plan start` refuses a plan that was already proven for an earlier task, so a new job can't start on an old plan by mistake.
- New recorded runs: a Telegram GTM agent built from one prompt, then lead scoring added to it.

## 0.1.0 (2026-12-09)

First release.

- Skills: `build`, `plan`, `fix`, `review`, `map`, `unslop`, `status`.
- Agent: `senior-reviewer`.
- Hooks: SessionStart (points Claude at the project map), Stop (blocks finishing while checks are unproven, once per turn).
- Engine: project map with incremental refresh and sub-project detection, `find`, checks with stale detection, planted-bug proofs, waivers, reports.
- 12 lenses, 10 playbooks, the unslop guide, a plan template.
- Claude app edition: `dist/100x-engineer.zip`.
- Three recorded example runs and map benchmarks on five real repos.
