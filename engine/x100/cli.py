"""Command line for the 100x engine."""
import json
import os
import subprocess
import sys

from . import __version__, STATE_DIR
from . import mapper, proof, hooks

HELP = f"""x100 {__version__}: the engine behind the 100x skills

Project map
  map [--force]            build or refresh .100x/map.md (only changed files are re-read)
  find <words...>          rank the files that matter for a task, using the map's index
  detect                   print new/existing, stack and size as JSON

Proof
  plan start "<task>"      start a job from .100x/plan.md (checks are read from it)
  check <id|all>           run a check's command and save a receipt
  check <id> --expect-fail run it against a planted bug: proves the check can fail
  waive <id> "<reason>"    record why a check cannot be run as a command
  status                   every check: PASS, FAIL, STALE, NOT RUN or WAIVED
  pause "<question>"       let Claude stop to ask the user without the guard blocking
  close "<reason>"         end a job the user called off
  done                     write .100x/report.md; exits 1 while anything is unproven

Hooks (called by Claude Code, not by people)
  hook session | hook stop

Options: --root <dir> (default: the git root, else the current folder)
"""


def _root(args):
    if "--root" in args:
        i = args.index("--root")
        root = args[i + 1]
        del args[i:i + 2]
        return os.path.abspath(root)
    try:
        res = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, timeout=10)
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        pass
    return os.getcwd()


def _kb(n):
    return f"{n / 1024:.1f} KB"


def cmd_map(root, args):
    s = mapper.build(root, force="--force" in args)
    est_map, est_src = s["map_bytes"] // 4, s["source_bytes"] // 4
    print(f"map: {STATE_DIR}/map.md ({s['status']} project, {s['files']} files, {s['routes']} routes, "
          f"{s['models']} models, {s['env']} env vars)")
    print(f"     read {s['parsed']} files, reused {s['reused']} from cache, {s['seconds']}s")
    print(f"     map {_kb(s['map_bytes'])} (~{est_map:,} tokens) vs source code {_kb(s['source_bytes'])} (~{est_src:,} tokens)")
    return 0


def cmd_find(root, args):
    query = " ".join(a for a in args if not a.startswith("--"))
    if not query:
        print("usage: x100 find <words describing the task>")
        return 2
    if not os.path.exists(os.path.join(root, STATE_DIR, "index.tsv")):
        mapper.build(root)
    results = mapper.find(root, query) or []
    if not results:
        print("no matches. Try other words, or read .100x/map.md.")
        return 1
    for score, path, hits in results:
        print(f"{score:>6}  {path}" + (f"   ← {'; '.join(hits)}" if hits else ""))
    return 0


def cmd_detect(root, args):
    files = mapper.list_files(root)
    stack = mapper.detect_stack(root, files)
    print(json.dumps({"root": root, "status": mapper.classify(files, stack), "files": len(files),
                      "has_map": os.path.exists(os.path.join(root, STATE_DIR, "map.md")), **stack}, indent=2))
    return 0


def _print_rows(rows):
    width = max([len(r["claim"]) for r in rows] + [10])
    width = min(width, 70)
    for r in rows:
        claim = r["claim"] if len(r["claim"]) <= width else r["claim"][:width - 1] + "…"
        extra = " (shown able to fail)" if r["can_fail"] else ""
        print(f"  {r['id']:<4} {r['state']:<8} {claim}{extra}")


def cmd_plan(root, args):
    if not args or args[0] not in ("start", "show"):
        print('usage: x100 plan start "<task>" | x100 plan show')
        return 2
    if args[0] == "show":
        for c in proof.parse_checks(proof.read_plan(root)):
            print(f"  {c['id']:<4} {c['claim']}\n       run: {c['run']}")
        return 0
    task = " ".join(args[1:]).strip() or "unnamed task"
    checks = proof.start(root, task)
    print(f"job started: {task}")
    print(f"{len(checks)} checks to prove. The stop guard is on until `x100 done` passes.")
    return 0


def cmd_check(root, args):
    if not args:
        print("usage: x100 check <id|all> [--expect-fail]")
        return 2
    expect_fail = "--expect-fail" in args
    target = args[0]
    ids = [c["id"] for c in proof.parse_checks(proof.read_plan(root))] if target == "all" else [target]
    worst = 0
    for cid in ids:
        receipt, good = proof.run_check(root, cid, expect_fail=expect_fail)
        if expect_fail:
            verdict = "CAUGHT the planted bug" if good else "MISSED the planted bug (this check cannot fail; strengthen it)"
        else:
            verdict = "PASS" if good else "FAIL"
        print(f"{cid}: {verdict} · exit {receipt['exit']} · {receipt['seconds']}s · {receipt['run']}")
        if not good:
            worst = 1
            tail = receipt["tail"].splitlines()[-12:]
            if tail:
                print("    " + "\n    ".join(tail))
    return worst


def cmd_status(root, args):
    state, rows, ok = proof.status(root)
    flag = "active" if state.get("active") else ("closed: " + (state.get("closed") or {}).get("how", ""))
    if state.get("paused"):
        flag += f" (paused: {state['paused']['why']})"
    print(f"job: {state.get('task', '')} · {flag}")
    _print_rows(rows)
    print("verdict: " + ("PROVEN" if ok else "NOT PROVEN"))
    return 0 if ok else 1


def cmd_done(root, args):
    ok, text, rows = proof.done(root)
    _print_rows(rows)
    print(f"report: {STATE_DIR}/report.md")
    if ok:
        print("PROVEN. The job is closed.")
        return 0
    print("NOT PROVEN. Run or fix the open checks, or waive one with a reason.")
    return 1


def main(argv):
    args = list(argv)
    if not args or args[0] in ("help", "-h", "--help"):
        print(HELP)
        return 0
    if args[0] in ("version", "--version"):
        print(__version__)
        return 0
    cmd, rest = args[0], args[1:]
    if cmd == "hook":
        if rest[:1] == ["session"]:
            return hooks.session()
        if rest[:1] == ["stop"]:
            return hooks.stop()
        print("usage: x100 hook session|stop")
        return 2
    root = _root(rest)
    handlers = {"map": cmd_map, "find": cmd_find, "detect": cmd_detect, "plan": cmd_plan,
                "check": cmd_check, "status": cmd_status, "done": cmd_done}
    try:
        if cmd in handlers:
            return handlers[cmd](root, rest)
        if cmd == "waive":
            if len(rest) < 2:
                print('usage: x100 waive <id> "<reason>"')
                return 2
            proof.waive(root, rest[0], " ".join(rest[1:]))
            print(f"{rest[0]} waived.")
            return 0
        if cmd == "pause":
            proof.pause(root, " ".join(rest) or "waiting for the user")
            print("paused: the stop guard will let you ask the user.")
            return 0
        if cmd == "close":
            proof.close(root, " ".join(rest) or "closed by the user")
            print("job closed without proof.")
            return 0
    except proof.ProofError as exc:
        print(f"x100: {exc}", file=sys.stderr)
        return 2
    print(f"unknown command: {cmd}\n")
    print(HELP)
    return 2
