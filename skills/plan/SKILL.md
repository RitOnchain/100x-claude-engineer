---
name: plan
description: Write a senior-level plan for a software task without changing any code. Use when the user wants to see the approach, the decisions, the risks and the files before anything is built ("plan this", "how would you build X", "what would it take to add Y"). Produces a one-screen plan with defaults the user can override and the checks that will prove it.
argument-hint: "[what to plan]"
allowed-tools: Bash(python3 *x100.py *)
---

# 100x plan

`X` means: `python3 "${CLAUDE_PLUGIN_ROOT}/engine/x100.py"`

Task to plan: $ARGUMENTS

1. Know the project: read `.100x/map.md` (run `X map` first if it is missing or stale), then `X find <words from the task>`. Open only the files that come back and matter.
2. Size the job (tiny, small, medium, large) using the table in `${CLAUDE_PLUGIN_ROOT}/skills/build/SKILL.md`. For tiny and small tasks, say so and give a three-line plan; don't inflate it.
3. For medium and large tasks, read the matching playbook in `${CLAUDE_PLUGIN_ROOT}/engine/playbooks/` and only the lenses the task touches in `${CLAUDE_PLUGIN_ROOT}/engine/lenses/`.
4. Write `.100x/plan.md` from `${CLAUDE_PLUGIN_ROOT}/engine/templates/plan.md` and show it in chat. One screen. Decisions get a default and a one-line reason. Checks are real commands.
5. Ask at most one question, with your default in it. Change no code. Do not start a job.

When the user says go, continue with the build skill from step 3.6 (`X plan start`).
