---
name: status
description: Show where the current 100x job stands, meaning which checks are proven, failing, stale or not run, and resume an unfinished job after a break or a usage limit. Use when the user asks "where are we", "what's left", "continue", "resume", or comes back to an unfinished job.
allowed-tools: Bash(python3 *x100.py *)
---

# 100x status

`X` means: `python3 "${CLAUDE_PLUGIN_ROOT}/engine/x100.py"`

1. Run `X status`. If there is no job, say so in one line and offer `/100x:build`.
2. Read `.100x/plan.md` to recall the goal and decisions.
3. Reply in at most 6 lines: the goal, proven/total, what is failing or stale and why (from the receipt output), and the next step.
4. If the user wants to continue: STALE checks need a re-run (`X check <id>`), FAIL checks need a fix, NOT RUN checks need running. Then `X done` and the build skill's hand-off.
