# Security

## What the plugin runs on your machine

- **Two hooks**, both `python3 "${CLAUDE_PLUGIN_ROOT}/engine/x100.py" hook ...`:
  - `SessionStart` reads `.100x/` in the current project and prints at most two lines of context. It prints nothing in projects that never used 100x.
  - `Stop` reads `.100x/state.json` and may print a JSON "block" decision. It never runs commands.
- **The engine** (`engine/x100.py`, standard library only). It reads project files to build the map, and runs the check commands written in `.100x/plan.md` when Claude calls `x100 check`. Those are your project's own commands (tests, lint, curl), visible in the plan before they run.
- It makes **no network calls** and sends no telemetry. It writes only inside `.100x/` in your project.

Claude Code asks your permission before Claude runs any `python3 .../x100.py` command, unless you allow it.

## Reporting a problem

Please don't open a public issue for a security problem. Use GitHub's **Report a vulnerability** button on the Security tab of this repo (private advisory), or send a DM to [@RitOnchain](https://x.com/RitOnchain) on X. Expect a first reply within a few days.

## Supported versions

Only the latest release gets fixes.
