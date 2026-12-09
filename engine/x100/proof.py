"""Proof checks: every claim in a plan gets a real command, and every command leaves a receipt.

Files inside <root>/.100x/:
  plan.md     written by Claude from the plan template; its "## Checks" section is parsed here
  state.json  job state: active or paused, receipts, waivers, can-fail proofs
  report.md   written by `x100 done`
"""
import hashlib
import json
import os
import re
import subprocess
import time

from . import STATE_DIR

CHECK_LINE = re.compile(r"^\s*[-*]\s*\[(C\d+)\]\s*(.+?)\s*$")
RUN_LINE = re.compile(r"^\s+run:\s*`?(.+?)`?\s*$")
TAIL_LINES = 30


class ProofError(Exception):
    pass


def _paths(root):
    d = os.path.join(root, STATE_DIR)
    return d, os.path.join(d, "plan.md"), os.path.join(d, "state.json")


def parse_checks(plan_text):
    """Return an ordered list of {id, claim, run} from the plan's Checks section."""
    checks, current, in_section = [], None, False
    for line in plan_text.splitlines():
        if line.startswith("## "):
            in_section = line[3:].strip().lower().startswith("checks")
            current = None
            continue
        if not in_section:
            continue
        m = CHECK_LINE.match(line)
        if m:
            current = {"id": m.group(1), "claim": m.group(2), "run": None}
            checks.append(current)
            continue
        m = RUN_LINE.match(line)
        if m and current is not None and current["run"] is None:
            current["run"] = m.group(1).strip()
    ids = [c["id"] for c in checks]
    dupes = {i for i in ids if ids.count(i) > 1}
    if dupes:
        raise ProofError(f"duplicate check ids in plan: {', '.join(sorted(dupes))}")
    return checks


def load_state(root):
    _, _, state_path = _paths(root)
    try:
        with open(state_path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def save_state(root, state):
    d, _, state_path = _paths(root)
    os.makedirs(d, exist_ok=True)
    tmp = state_path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(state, fh, indent=2)
    os.replace(tmp, state_path)


def read_plan(root):
    _, plan_path, _ = _paths(root)
    if not os.path.exists(plan_path):
        raise ProofError(f"no plan at {STATE_DIR}/plan.md. Write the plan first.")
    with open(plan_path, encoding="utf-8") as fh:
        return fh.read()


def fingerprint(root):
    """A hash of the working tree's content, so a receipt goes stale when the code changes.

    Uses git when possible (HEAD + diff + untracked file contents); otherwise hashes every file.
    The .100x folder is excluded so writing receipts never invalidates them.
    """
    h = hashlib.sha1()

    def git(*args):
        try:
            res = subprocess.run(["git", *args], cwd=root, capture_output=True, timeout=30)
            return res.stdout if res.returncode == 0 else None
        except (OSError, subprocess.SubprocessError):
            return None

    head = git("rev-parse", "HEAD")
    if head is not None:
        h.update(head)
        h.update(git("diff", "HEAD", "--binary", "--", ".", f":(exclude){STATE_DIR}") or b"")
        untracked = (git("ls-files", "-o", "--exclude-standard", "-z") or b"").split(b"\0")
        for rel in sorted(u for u in untracked if u and not u.startswith(STATE_DIR.encode() + b"/")):
            h.update(rel)
            try:
                with open(os.path.join(root, rel.decode("utf-8", "replace")), "rb") as fh:
                    h.update(hashlib.sha1(fh.read()).digest())
            except OSError:
                pass
        return h.hexdigest()[:12]
    from .mapper import list_files  # local import to avoid a cycle at load time
    for rel in list_files(root):
        if rel.startswith(STATE_DIR + "/"):
            continue
        try:
            with open(os.path.join(root, rel), "rb") as fh:
                h.update(rel.encode())
                h.update(hashlib.sha1(fh.read()).digest())
        except OSError:
            pass
    return h.hexdigest()[:12]


def _plan_hash(plan_text):
    return hashlib.sha1(plan_text.encode("utf-8")).hexdigest()[:12]


def start(root, task):
    plan_text = read_plan(root)
    previous = load_state(root)
    if previous and (previous.get("closed") or {}).get("how") == "proven" \
            and previous.get("plan_hash") == _plan_hash(plan_text):
        raise ProofError(f"{STATE_DIR}/plan.md is the plan already proven for \"{previous.get('task', '')}\". "
                         "Write the plan for the new task first.")
    checks = parse_checks(plan_text)
    if not checks:
        raise ProofError("the plan has no checks. Add a '## Checks' section with '- [C1] claim' and '  run: command' lines.")
    missing = [c["id"] for c in checks if not c["run"]]
    if missing:
        raise ProofError(f"these checks have no 'run:' command: {', '.join(missing)}")
    state = {"task": task, "active": True, "paused": None, "started": int(time.time()),
             "plan_hash": _plan_hash(plan_text), "receipts": {}, "waivers": {}, "can_fail": {}, "closed": None}
    save_state(root, state)
    return checks


def _require_state(root):
    state = load_state(root)
    if not state:
        raise ProofError("no 100x job in this folder. Start one with `x100 plan start \"<task>\"`.")
    return state


def run_check(root, check_id, expect_fail=False, timeout=900):
    state = _require_state(root)
    checks = {c["id"]: c for c in parse_checks(read_plan(root))}
    if check_id not in checks:
        raise ProofError(f"{check_id} is not in the plan. Known: {', '.join(checks) or 'none'}")
    check = checks[check_id]
    started = time.time()
    try:
        res = subprocess.run(check["run"], cwd=root, shell=True, capture_output=True, text=True,
                             timeout=timeout, errors="replace")
        code, output = res.returncode, (res.stdout or "") + (res.stderr or "")
    except subprocess.TimeoutExpired as exc:
        code = 124
        output = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
        output += f"\n[x100] timed out after {timeout}s"
    tail = "\n".join(output.rstrip().splitlines()[-TAIL_LINES:])
    receipt = {"claim": check["claim"], "run": check["run"], "exit": code, "seconds": round(time.time() - started, 2),
               "at": int(time.time()), "tree": fingerprint(root), "tail": tail}
    state["paused"] = None
    if expect_fail:
        receipt["expected_fail"] = True
        if code != 0:
            state.setdefault("can_fail", {})[check_id] = receipt
        _log(root, check_id, receipt)
        save_state(root, state)
        return receipt, code != 0
    state.setdefault("receipts", {})[check_id] = receipt
    _log(root, check_id, receipt)
    save_state(root, state)
    return receipt, code == 0


def _log(root, check_id, receipt):
    d, _, _ = _paths(root)
    with open(os.path.join(d, "receipts.log"), "a", encoding="utf-8") as fh:
        fh.write(json.dumps({"id": check_id, **{k: v for k, v in receipt.items() if k != "tail"}}) + "\n")


def waive(root, check_id, reason):
    state = _require_state(root)
    if len(reason.strip()) < 10:
        raise ProofError("a waiver needs a real reason (10+ characters): why can't this be checked by a command?")
    checks = {c["id"] for c in parse_checks(read_plan(root))}
    if check_id not in checks:
        raise ProofError(f"{check_id} is not in the plan")
    state.setdefault("waivers", {})[check_id] = {"reason": reason.strip(), "at": int(time.time())}
    save_state(root, state)


def status(root):
    """Rows of (id, claim, state, can_fail) plus the overall verdict."""
    state = _require_state(root)
    checks = parse_checks(read_plan(root))
    tree = fingerprint(root)
    rows = []
    for c in checks:
        cid = c["id"]
        rec = state.get("receipts", {}).get(cid)
        if cid in state.get("waivers", {}):
            st = "WAIVED"
        elif not rec:
            st = "NOT RUN"
        elif rec["exit"] != 0:
            st = "FAIL"
        elif rec["tree"] != tree:
            st = "STALE"
        else:
            st = "PASS"
        rows.append({"id": cid, "claim": c["claim"], "state": st,
                     "can_fail": cid in state.get("can_fail", {}), "receipt": rec,
                     "waiver": state.get("waivers", {}).get(cid)})
    ok = bool(rows) and all(r["state"] in ("PASS", "WAIVED") for r in rows)
    return state, rows, ok


def pause(root, why):
    state = _require_state(root)
    state["paused"] = {"why": why, "at": int(time.time())}
    save_state(root, state)


def close(root, reason):
    state = _require_state(root)
    state["active"] = False
    state["closed"] = {"how": "abandoned", "reason": reason, "at": int(time.time())}
    save_state(root, state)


def done(root):
    """Write report.md from receipts. Returns (ok, report_text, rows)."""
    state, rows, ok = status(root)
    lines = [f"# 100x report: {state.get('task', '')}", ""]
    passed = sum(r["state"] == "PASS" for r in rows)
    waived = sum(r["state"] == "WAIVED" for r in rows)
    lines.append(f"**Verdict:** {'PROVEN' if ok else 'NOT PROVEN'} · {passed} passed · {waived} waived · "
                 f"{len(rows) - passed - waived} open · {sum(r['can_fail'] for r in rows)} shown able to fail")
    lines.append("")
    lines.append("| Check | Claim | Result | Can fail? | Evidence |")
    lines.append("|---|---|---|---|---|")
    for r in rows:
        rec = r["receipt"]
        if r["state"] == "WAIVED":
            ev = "waived: " + r["waiver"]["reason"].replace("|", "/")
        elif rec:
            ev = f"`{rec['run'].replace('|', '/')}` → exit {rec['exit']} in {rec['seconds']}s"
        else:
            ev = "never run"
        lines.append(f"| {r['id']} | {r['claim'].replace('|', '/')} | {r['state']} | {'yes' if r['can_fail'] else '-'} | {ev} |")
    lines.append("")
    for r in rows:
        rec = r["receipt"]
        if rec and rec.get("tail"):
            lines.append(f"<details><summary>{r['id']} output (last lines)</summary>\n\n```text\n{rec['tail']}\n```\n</details>\n")
    text = "\n".join(lines) + "\n"
    d, _, _ = _paths(root)
    with open(os.path.join(d, "report.md"), "w", encoding="utf-8") as fh:
        fh.write(text)
    if ok:
        state["active"] = False
        state["closed"] = {"how": "proven", "at": int(time.time())}
        save_state(root, state)
        _archive(root, state, text)
    return ok, text, rows


def _archive(root, state, report_text):
    """Keep every proven job: .100x/jobs/<date>-<slug>/ holds its plan and report, so the next job can't erase them."""
    slug = re.sub(r"[^a-z0-9]+", "-", state.get("task", "job").lower()).strip("-")[:48] or "job"
    stamp = time.strftime("%Y%m%d-%H%M%S", time.gmtime(state["closed"]["at"]))
    folder = os.path.join(root, STATE_DIR, "jobs", f"{stamp}-{slug}")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "plan.md"), "w", encoding="utf-8") as fh:
        fh.write(read_plan(root))
    with open(os.path.join(folder, "report.md"), "w", encoding="utf-8") as fh:
        fh.write(report_text)
