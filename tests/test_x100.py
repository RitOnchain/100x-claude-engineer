"""Tests for the 100x engine. Run: python3 -m unittest discover -s tests -v"""
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.join(os.path.dirname(HERE), "engine")
sys.path.insert(0, ENGINE)

from x100 import mapper, proof, hooks, cli  # noqa: E402


def write(root, rel, text):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def read(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as fh:
        return fh.read()


def git(root, *args):
    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)


def git_init(root):
    git(root, "init", "-q")
    git(root, "config", "user.email", "t@example.com")
    git(root, "config", "user.name", "t")
    git(root, "add", "-A")
    git(root, "commit", "-qm", "init", "--allow-empty")


class Tmp(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp(prefix="x100-")

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)


def next_app(root):
    write(root, "package.json", json.dumps({
        "scripts": {"dev": "next dev", "test": "vitest run"},
        "dependencies": {"next": "15.0.0", "react": "19.0.0", "@prisma/client": "6.0.0", "zod": "3.0.0"},
        "devDependencies": {"typescript": "5.6.0", "vitest": "2.0.0", "prisma": "6.0.0"}}))
    write(root, "pnpm-lock.yaml", "lockfileVersion: 9\n")
    write(root, "tsconfig.json", json.dumps({"compilerOptions": {"strict": True}}))
    write(root, "prisma/schema.prisma", "model User {\n  id String @id\n}\nmodel Post {\n  id String @id\n}\n")
    write(root, "app/page.tsx", "export default function HomePage() { return null }\n")
    write(root, "app/(auth)/login/page.tsx", "export default function LoginPage() { return null }\n")
    write(root, "app/api/posts/route.ts", "export async function GET() { return Response.json([]) }\n")
    write(root, "lib/auth.ts", "export const sessionSecret = process.env.AUTH_SECRET\nexport function getSession() {}\n")
    write(root, ".env.example", "AUTH_SECRET=change-me\nDATABASE_URL=postgres://x\n")


class MapperTests(Tmp):
    def test_empty_folder_is_new(self):
        summary = mapper.build(self.root)
        self.assertEqual(summary["status"], "new")
        self.assertTrue(os.path.exists(os.path.join(self.root, ".100x", "map.md")))

    def test_next_prisma_app(self):
        next_app(self.root)
        s = mapper.build(self.root)
        text = read(self.root, ".100x/map.md")
        self.assertEqual(s["status"], "existing")
        for needle in ("Next.js", "Prisma", "Vitest", "pnpm", "TS strict mode", "`pnpm test`",
                       "PAGE `/login`", "API `/api/posts`", "`User` (prisma)", "`AUTH_SECRET`", "`DATABASE_URL`"):
            self.assertIn(needle, text)
        self.assertNotIn("(auth)", [line for line in text.splitlines() if line.startswith("- PAGE")][0])

    def test_express_and_fastapi_routes(self):
        write(self.root, "package.json", json.dumps({"dependencies": {"express": "4"}}))
        write(self.root, "server.js", "const app = require('express')()\napp.get('/health', (q, r) => r.send('ok'))\n"
                                      "router.post(\"/users/:id\", h)\n")
        write(self.root, "api/main.py", "from fastapi import FastAPI\napp = FastAPI()\n@app.get('/items/{id}')\n"
                                         "def read_item(id: int):\n    return {}\n")
        mapper.build(self.root)
        text = read(self.root, ".100x/map.md")
        self.assertIn("GET `/health`", text)
        self.assertIn("POST `/users/:id`", text)
        self.assertIn("GET `/items/{id}`", text)

    def test_monorepo_subprojects(self):
        write(self.root, "backend/pyproject.toml", "[project]\ndependencies = ['fastapi', 'sqlmodel']\n")
        write(self.root, "backend/app/main.py", "x = 1\n")
        write(self.root, "frontend/package.json", json.dumps({"scripts": {"dev": "vite"}, "dependencies": {"react": "19"}}))
        write(self.root, "frontend/src/main.tsx", "export const a = 1\n")
        files = mapper.list_files(self.root)
        stack = mapper.detect_stack(self.root, files)
        self.assertIn("FastAPI", stack["frameworks"])
        self.assertIn("React", stack["frameworks"])
        self.assertEqual(stack["workspaces"], ["backend", "frontend"])
        self.assertIn("cd frontend && npm run dev", stack["commands"])

    def test_refresh_only_rereads_changed_files(self):
        next_app(self.root)
        first = mapper.build(self.root)
        self.assertGreater(first["parsed"], 5)
        again = mapper.build(self.root)
        self.assertEqual(again["parsed"], 0)
        write(self.root, "lib/auth.ts", "export function getSession() {}\nexport function signOut() {}\n")
        third = mapper.build(self.root)
        self.assertEqual(third["parsed"], 1)
        self.assertEqual(mapper.changed_since_map(self.root), 0)

    def test_git_ignored_files_are_skipped(self):
        next_app(self.root)
        write(self.root, ".gitignore", "secret-dump/\n")
        write(self.root, "secret-dump/big.ts", "export const leaked = 1\n")
        git_init(self.root)
        self.assertNotIn("secret-dump/big.ts", mapper.list_files(self.root))

    def test_find_ranks_the_login_page_first(self):
        next_app(self.root)
        write(self.root, "app/blog/page.tsx", "export default function BlogPage() { return null }\n")
        write(self.root, "app/pricing/page.tsx", "export default function PricingPage() { return null }\n")
        mapper.build(self.root)
        results = mapper.find(self.root, "add a login page with password")
        self.assertEqual(results[0][1], "app/(auth)/login/page.tsx")
        paths = [r[1] for r in results]
        self.assertIn("lib/auth.ts", paths)  # reached through the login -> auth synonym

    def test_map_stays_small(self):
        next_app(self.root)
        for i in range(200):
            write(self.root, f"components/widget_{i}.tsx", f"export function Widget{i}() {{ return null }}\n")
        s = mapper.build(self.root)
        self.assertLess(s["map_bytes"], 12_000)


PLAN = """# Plan: demo

## Checks
- [C1] The flag file exists
  run: test -f flag.txt
- [C2] Always true
  run: `true`

## Notes
- [C9] not a check, outside the section
  run: false
"""


class ProofTests(Tmp):
    def setUp(self):
        super().setUp()
        write(self.root, "app.py", "print('hi')\n")
        write(self.root, ".100x/plan.md", PLAN)

    def test_parse_checks_reads_only_the_checks_section(self):
        checks = proof.parse_checks(PLAN)
        self.assertEqual([c["id"] for c in checks], ["C1", "C2"])
        self.assertEqual(checks[1]["run"], "true")

    def test_start_requires_runnable_checks(self):
        write(self.root, ".100x/plan.md", "## Checks\n- [C1] no command\n")
        with self.assertRaises(proof.ProofError):
            proof.start(self.root, "x")

    def test_duplicate_ids_rejected(self):
        with self.assertRaises(proof.ProofError):
            proof.parse_checks("## Checks\n- [C1] a\n  run: true\n- [C1] b\n  run: true\n")

    def test_fail_then_pass_then_stale(self):
        proof.start(self.root, "demo")
        _, ok = proof.run_check(self.root, "C1")
        self.assertFalse(ok)
        write(self.root, "flag.txt", "x")
        _, ok = proof.run_check(self.root, "C1")
        self.assertTrue(ok)
        proof.run_check(self.root, "C2")
        _, rows, ok = proof.status(self.root)
        self.assertTrue(ok)
        write(self.root, "app.py", "print('changed')\n")
        _, rows, ok = proof.status(self.root)
        self.assertFalse(ok)
        self.assertEqual({r["state"] for r in rows}, {"STALE"})

    def test_stale_detection_with_git(self):
        git_init(self.root)
        write(self.root, "flag.txt", "x")
        proof.start(self.root, "demo")
        proof.run_check(self.root, "C1")
        proof.run_check(self.root, "C2")
        self.assertTrue(proof.status(self.root)[2])
        write(self.root, "new_untracked.py", "x = 2\n")
        self.assertFalse(proof.status(self.root)[2])

    def test_expect_fail_records_can_fail(self):
        proof.start(self.root, "demo")
        _, caught = proof.run_check(self.root, "C1", expect_fail=True)
        self.assertTrue(caught)
        _, rows, _ = proof.status(self.root)
        self.assertTrue(rows[0]["can_fail"])
        self.assertEqual(rows[0]["state"], "NOT RUN")  # an expected failure is not a pass

    def test_waiver_needs_a_reason(self):
        proof.start(self.root, "demo")
        with self.assertRaises(proof.ProofError):
            proof.waive(self.root, "C1", "nah")
        proof.waive(self.root, "C1", "needs a real phone to check the camera")
        proof.run_check(self.root, "C2")
        self.assertTrue(proof.status(self.root)[2])

    def test_done_writes_report_and_closes(self):
        proof.start(self.root, "demo")
        ok, text, _ = proof.done(self.root)
        self.assertFalse(ok)
        self.assertIn("NOT PROVEN", text)
        write(self.root, "flag.txt", "x")
        proof.run_check(self.root, "C1")
        proof.run_check(self.root, "C2")
        ok, text, _ = proof.done(self.root)
        self.assertTrue(ok)
        self.assertIn("PROVEN", text)
        self.assertFalse(proof.load_state(self.root)["active"])


class JobHistoryTests(Tmp):
    def setUp(self):
        super().setUp()
        write(self.root, "flag.txt", "x")
        write(self.root, ".100x/plan.md", PLAN)
        proof.start(self.root, "first job")
        proof.run_check(self.root, "C1")
        proof.run_check(self.root, "C2")
        self.assertTrue(proof.done(self.root)[0])

    def test_done_archives_plan_and_report(self):
        jobs = os.listdir(os.path.join(self.root, ".100x", "jobs"))
        self.assertEqual(len(jobs), 1)
        self.assertTrue(jobs[0].endswith("-first-job"))
        self.assertIn("PROVEN", read(self.root, f".100x/jobs/{jobs[0]}/report.md"))
        self.assertEqual(read(self.root, f".100x/jobs/{jobs[0]}/plan.md"), PLAN)

    def test_start_refuses_an_already_proven_plan(self):
        with self.assertRaises(proof.ProofError) as ctx:
            proof.start(self.root, "second job")
        self.assertIn("already proven", str(ctx.exception))
        write(self.root, ".100x/plan.md", PLAN.replace("# Plan: demo", "# Plan: second"))
        self.assertEqual(len(proof.start(self.root, "second job")), 2)


class HookTests(Tmp):
    def run_hook(self, fn, payload):
        out = io.StringIO()
        with mock.patch("sys.stdin", io.StringIO(json.dumps(payload))), \
                mock.patch.dict(os.environ, {"CLAUDE_PROJECT_DIR": self.root}):
            code = fn(stream=out)
        return code, out.getvalue()

    def test_silent_in_projects_without_100x(self):
        self.assertEqual(self.run_hook(hooks.session, {})[1], "")
        self.assertEqual(self.run_hook(hooks.stop, {})[1], "")

    def test_session_points_at_the_map(self):
        next_app(self.root)
        mapper.build(self.root)
        _, out = self.run_hook(hooks.session, {"source": "startup"})
        self.assertIn(".100x/map.md (up to date)", out)
        write(self.root, "lib/auth.ts", "export function changed() {}\n")
        _, out = self.run_hook(hooks.session, {"source": "startup"})
        self.assertIn("1 files changed", out)

    def test_stop_blocks_unproven_job_once(self):
        write(self.root, ".100x/plan.md", PLAN)
        proof.start(self.root, "demo")
        code, out = self.run_hook(hooks.stop, {"stop_hook_active": False})
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertEqual(data["decision"], "block")
        self.assertIn("C1 NOT RUN", data["reason"])
        self.assertEqual(self.run_hook(hooks.stop, {"stop_hook_active": True})[1], "")

    def test_stop_allows_when_paused_proven_or_closed(self):
        write(self.root, ".100x/plan.md", PLAN)
        proof.start(self.root, "demo")
        proof.pause(self.root, "which provider?")
        self.assertEqual(self.run_hook(hooks.stop, {})[1], "")
        write(self.root, "flag.txt", "x")
        proof.run_check(self.root, "C1")  # running a check un-pauses
        self.assertIn("block", self.run_hook(hooks.stop, {})[1])
        proof.run_check(self.root, "C2")
        self.assertEqual(self.run_hook(hooks.stop, {})[1], "")
        write(self.root, "app.py", "changed\n")
        self.assertIn("STALE", self.run_hook(hooks.stop, {})[1])
        proof.close(self.root, "user stopped")
        self.assertEqual(self.run_hook(hooks.stop, {})[1], "")


class CliTests(Tmp):
    def call(self, *args):
        out = io.StringIO()
        with redirect_stdout(out):
            code = cli.main(list(args) + ["--root", self.root])
        return code, out.getvalue()

    def test_map_find_and_job_flow(self):
        next_app(self.root)
        code, out = self.call("map")
        self.assertEqual(code, 0)
        self.assertIn("existing project", out)
        code, out = self.call("find", "login")
        self.assertIn("login/page.tsx", out)
        write(self.root, ".100x/plan.md", PLAN)
        self.assertEqual(self.call("plan", "start", "demo")[0], 0)
        self.assertEqual(self.call("check", "all")[0], 1)
        self.assertEqual(self.call("done")[0], 1)
        write(self.root, "flag.txt", "x")
        self.assertEqual(self.call("check", "all")[0], 0)
        code, out = self.call("done")
        self.assertEqual(code, 0)
        self.assertIn("PROVEN", out)

    def test_help_and_unknown(self):
        with redirect_stdout(io.StringIO()):
            self.assertEqual(cli.main(["help"]), 0)
            self.assertEqual(cli.main(["nope", "--root", self.root]), 2)


if __name__ == "__main__":
    unittest.main()
