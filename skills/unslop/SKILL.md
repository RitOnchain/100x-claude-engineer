---
name: unslop
description: Find and remove AI slop from code, UI and text, meaning the generic patterns that make work look machine-made and unreviewed (purple gradients, emoji icons, fake metrics, filler comments, over-abstracted code, hype copy). Use when the user says something looks AI-made, generic or vibe-coded, asks to clean up or polish generated work, or before shipping a landing page, README or UI.
argument-hint: "[files or area: default is the whole project]"
allowed-tools: Bash(python3 *x100.py *)
---

# 100x unslop

Scope: $ARGUMENTS

1. Read `${CLAUDE_PLUGIN_ROOT}/engine/unslop.md`.
2. Use `.100x/map.md` (run `python3 "${CLAUDE_PLUGIN_ROOT}/engine/x100.py" map` if missing) to find the UI, copy and docs files in scope.
3. List what you find in three groups: **UI**, **code**, **words**. Each item: file and line, the tell, the replacement.
4. Respect choices the user made on purpose. A brand colour or a font they chose is not slop, even if it is on the list.
5. Ask once whether to apply the fixes, then apply them in small commits' worth of changes and run the project's checks after.
