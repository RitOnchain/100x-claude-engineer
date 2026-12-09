"""Claude Code hooks. Both stay silent in folders that never used 100x, so they cost nothing there.

session: on SessionStart, points Claude at the project map and any unfinished job.
stop:    on Stop, blocks a finish while an active job still has unproven checks (once per turn).
"""
import json
import os
import sys

from . import STATE_DIR
from . import proof
from .mapper import changed_since_map


def _input():
    try:
        raw = sys.stdin.read()
        return json.loads(raw) if raw.strip() else {}
    except ValueError:
        return {}


def _root(data):
    return os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd()


def session(stream=sys.stdout):
    data = _input()
    root = _root(data)
    if not os.path.isdir(os.path.join(root, STATE_DIR)):
        return 0
    notes = []
    if os.path.exists(os.path.join(root, STATE_DIR, "map.md")):
        changed = changed_since_map(root)
        fresh = "up to date" if not changed else f"{changed} files changed since it was built; refresh it before relying on it"
        notes.append(f"100x: a project map exists at {STATE_DIR}/map.md ({fresh}). "
                     "Read it before exploring the repo, and use `x100 find <words>` to locate files.")
    state = proof.load_state(root)
    if state and state.get("active"):
        try:
            _, rows, _ = proof.status(root)
            done = sum(r["state"] in ("PASS", "WAIVED") for r in rows)
            notes.append(f"100x: unfinished job \"{state.get('task', '')}\": {done}/{len(rows)} checks proven. "
                         "If the user wants to continue, run /100x:status first.")
        except proof.ProofError:
            pass
    if notes:
        stream.write("\n".join(notes) + "\n")
    return 0


def stop(stream=sys.stdout):
    data = _input()
    root = _root(data)
    if data.get("stop_hook_active"):
        return 0  # already continued once this turn: never loop
    state = proof.load_state(root)
    if not state or not state.get("active") or state.get("paused"):
        return 0
    try:
        _, rows, ok = proof.status(root)
    except proof.ProofError:
        return 0
    if ok:
        return 0
    open_rows = [r for r in rows if r["state"] not in ("PASS", "WAIVED")]
    listed = ", ".join(f"{r['id']} {r['state']}" for r in open_rows)
    reason = (f"100x guard: the job \"{state.get('task', '')}\" is not proven yet ({listed}). "
              "Run the open checks with `x100 check <id>` (or `x100 check all`), fix what fails, or waive a check "
              "that truly cannot be run with `x100 waive <id> \"reason\"`. If you need the user's input, run "
              "`x100 pause \"question\"` and ask. If the user called the job off, run `x100 close \"reason\"`.")
    stream.write(json.dumps({"decision": "block", "reason": reason}))
    return 0
