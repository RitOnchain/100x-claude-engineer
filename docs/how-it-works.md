# How it works

100x has three parts: a **map** that saves reading, **routing** that decides how much thinking a task gets, and **proof** that decides when a task is done. The instructions live in skills; the parts that must be exact (parsing a project, running checks, blocking a stop) are a small standard-library Python program, `engine/x100.py`.

## 1. The project map

`x100 map` lists the project's files (through `git ls-files` when possible, so `.gitignore` is respected), skips dependency and build folders, and reads each text file once with fast patterns. No AI is involved. It writes three files to `.100x/`:

| File | What's in it |
|---|---|
| `map.md` | One page: new or existing project, languages, frameworks, data layer, test runner, tooling, commands, folders with what they're for, entry points, routes, data models, environment variables. Capped so it stays around 1–3k tokens even on large repos. |
| `index.tsv` | Every function, class, route and model with its `file:line`. Used by `x100 find`. |
| `cache.json` | Each file's size and modification time plus what was found in it. A refresh re-reads only files that changed. |

**Sub-projects.** Manifests up to two folders deep (`backend/pyproject.toml`, `frontend/package.json`) are read too, and their commands are listed as `cd backend && pytest`.

**`x100 find <words>`** ranks files for a task. Matches in file paths, symbol names, routes and model names all count; rare words weigh more than common ones; a few synonyms bridge the gap between how people ask and how code is named (`login` also finds `auth`, `session`); generated files are pushed down.

**Fresh at every session.** The SessionStart hook adds one line to Claude's context when a map exists, saying whether files changed since it was built. In folders without `.100x/` it prints nothing and costs nothing.

## 2. Routing

The build skill sizes each task before doing anything:

| Size | Example | Treatment |
|---|---|---|
| Tiny | rename, colour, copy | do it, run the nearest check |
| Small | one behaviour in 1–3 files | three-line plan, build, related tests |
| Medium | a feature across layers | playbook + lenses → plan with checks → build → prove |
| Large | an app, a service, several features | phases, each planned and proven |

Auth, payments, personal data, permissions and deletes are always at least Medium.

**Lenses** (`engine/lenses/`) are short checklists from one specialist's point of view: what that person asks first, the defaults they'd pick, and the red flags they'd catch. A task loads only the lenses it touches.

**Playbooks** (`engine/playbooks/`) are ready plans for the jobs that come up again and again: the decisions to state (with defaults), the must-haves, and the checks that prove them.

**Unslop** (`engine/unslop.md`) lists the generic patterns that make UI, code and copy look machine-made, and what to do instead. Choices the user made on purpose (their brand colour, their font) always win.

## 3. Proof

A plan's `## Checks` section is a list of claims, each with a command:

```markdown
- [C1] Wrong password and unknown email get the identical 401 response
  run: pytest -q tests/test_auth.py -k "same_error"
```

| Command | What it does |
|---|---|
| `x100 plan start "<goal>"` | Starts a job. The stop guard is on from now. |
| `x100 check <id>` / `check all` | Runs the command in the project root and saves a receipt: exit code, duration, last 30 lines of output, and a fingerprint of the code it ran against. |
| `x100 check <id> --expect-fail` | Records that the check failed on a planted bug, which shows it can fail at all. |
| `x100 waive <id> "<reason>"` | For a claim that truly can't be a command. Needs a real reason. |
| `x100 status` | PASS, FAIL, STALE, NOT RUN or WAIVED for every check. |
| `x100 pause "<question>"` | Lets Claude stop to ask you something without the guard blocking. |
| `x100 close "<reason>"` | Ends a job you called off. |
| `x100 done` | Writes `.100x/report.md`. Passes only when every check passed on the current code. |

**Stale receipts.** The fingerprint covers the content of every tracked and untracked file (minus `.100x/`). Change any file after a check passed and that receipt turns STALE until it runs again, so "done" always means "proven on the code as it is now".

**The stop guard.** When Claude tries to end its turn, Claude Code runs the Stop hook. If a job is active, not paused, and not proven, the hook answers `{"decision": "block", "reason": "..."}` listing the open checks, and Claude keeps working. It blocks at most once per turn (Claude Code marks the follow-up with `stop_hook_active`), so a check that genuinely can't pass never traps a session: Claude stops and explains instead.

## The `.100x/` folder

| File | Written by |
|---|---|
| `map.md`, `index.tsv`, `cache.json` | `x100 map` |
| `plan.md` | Claude, from `engine/templates/plan.md` |
| `state.json`, `receipts.log` | `x100 plan/check/waive/pause/close` |
| `report.md` | `x100 done` |
| `jobs/<date>-<task>/` | `x100 done` keeps each proven job's plan and report here, so the next job never overwrites them |

It is safe to delete at any time. Add it to `.gitignore`, or commit it to share the map.

## What it never does

- No network calls from the engine. No telemetry.
- No writes outside `.100x/` (checks run your own commands, which do what you wrote).
- No changes to your Claude Code settings.


---

<div align="center">

<a href="../README.md">Home</a> · <a href="install.md">Install</a> · <a href="how-it-works.md">How it works</a> · <a href="benchmarks.md">Benchmarks</a>

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · <a href="https://quants.md">quants.md</a> · <a href="https://hft.md">hft.md</a></sub>

</div>
