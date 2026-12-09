---
name: map
description: Build or refresh the 100x project map, a one-page summary of the stack, commands, folders, routes, data models and environment variables, so Claude reads one short file instead of crawling the repo. Use when the user asks to map, index or explain the structure of a project, when starting work in an unfamiliar repo, or when the map is stale.
allowed-tools: Bash(python3 *x100.py *)
---

# 100x map

`X` means: `python3 "${CLAUDE_PLUGIN_ROOT}/engine/x100.py"`

1. Run `X map`. It reads only files that changed since the last run, and skips ignored and generated folders.
2. Read `.100x/map.md`.
3. Reply in at most 8 lines: new or existing, the stack, how to run it, how it is tested (or that it isn't), the 2 or 3 things a newcomer should know first, and anything that looks risky (no tests, secrets committed, no lockfile).
4. Tell the user `.100x/` can go in `.gitignore`, or be committed if the team wants a shared map. Offer to add it to `.gitignore`; don't do it unasked.

To locate code for a task later: `X find <words>`.
