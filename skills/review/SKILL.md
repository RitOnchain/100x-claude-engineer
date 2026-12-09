---
name: review
description: Review code like a senior engineer before it ships, covering correctness, security, data safety, performance, reliability, tests and AI slop. Use when the user asks to review a diff, a branch, a PR, a file or a whole project ("review my changes", "is this ready to ship", "audit this repo"). Reports ranked findings with file and line and a concrete fix for each; changes nothing unless asked.
argument-hint: "[what to review: default is uncommitted changes]"
allowed-tools: Bash(python3 *x100.py *) Bash(git diff *) Bash(git log *) Bash(git status *)
---

# 100x review

`X` means: `python3 "${CLAUDE_PLUGIN_ROOT}/engine/x100.py"`

Scope: $ARGUMENTS (if empty: uncommitted changes, else the current branch against the default branch)

1. Read `.100x/map.md` (run `X map` if missing) so you judge the code against the project's own conventions.
2. Get the diff (`git diff`, `git diff <base>...HEAD`) or the named files. For a whole-project audit, start from the map's routes, models and entry points.
3. Hand the review to the `senior-reviewer` agent with the diff or file list and the map, so it reviews with fresh eyes. If agents are not available, review yourself with the same lens files.
4. Every finding needs: severity (**blocker**, **should fix**, **nit**), file and line, what goes wrong and for whom, and the fix. Drop anything you cannot back with a line of code.
5. Reply with blockers first, then should-fix, then at most 5 nits. End with one line: **Ship**, **Fix first** or **Rethink**, and why.
6. Offer to fix the blockers. Don't change code unasked.
