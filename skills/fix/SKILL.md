---
name: fix
description: Find the real cause of a bug and fix it the way a senior engineer would, with a test that fails before the fix and passes after. Use when something is broken, erroring, slow, flaky or wrong ("this throws", "login fails on Safari", "the total is off by one", a pasted stack trace). Not for new features (use build).
argument-hint: "[what is broken]"
allowed-tools: Bash(python3 *x100.py *)
---

# 100x fix

`X` means: `python3 "${CLAUDE_PLUGIN_ROOT}/engine/x100.py"`

Problem: $ARGUMENTS

1. **Locate.** Read `.100x/map.md` (run `X map` if missing). Use the error text, route or function names with `X find <words>` to get to the right files fast.
2. **Reproduce.** Get the failure to happen on demand: a failing test, a curl, a script. If you cannot reproduce it, say what you tried and what you need (logs, steps, data); do not guess-fix.
3. **Find the cause, not the symptom.** Read the code path end to end. State the cause in one sentence, with the file and line. Check whether the same mistake exists elsewhere (`X find`, grep).
4. **Lock it in.** Write `.100x/plan.md` from `${CLAUDE_PLUGIN_ROOT}/engine/templates/plan.md` with at least: C1 the reproduction (must fail now), C2 the existing test suite. Run `X plan start "fix: <problem>"`, then `X check C1 --expect-fail` to record that it fails before the fix.
5. **Fix** the cause with the smallest change that is correct. No drive-by refactors.
6. **Prove.** `X check all`, then `X done`.
7. **Report** in 4 lines: cause, fix, proof, and whether the same bug class can appear elsewhere.

If the cause touches security, money or data, read `${CLAUDE_PLUGIN_ROOT}/engine/lenses/security.md` or `data.md` before fixing.
