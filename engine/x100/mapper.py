"""Build a compact map of a project so Claude reads one page instead of crawling the repo.

Outputs, all inside <root>/.100x/:
  map.md     the human and Claude readable summary (kept short on purpose)
  index.tsv  symbol, kind, path:line rows used by `x100 find`
  cache.json per-file parse results, so a refresh only re-reads changed files
"""
import json
import os
import re
import subprocess
import time
from collections import Counter, defaultdict

from . import STATE_DIR, __version__

SKIP_DIRS = {
    ".git", "node_modules", ".next", ".nuxt", ".svelte-kit", "dist", "build", "out",
    ".venv", "venv", "env", "__pycache__", ".mypy_cache", ".pytest_cache", ".ruff_cache",
    "target", "vendor", ".turbo", ".cache", "coverage", ".idea", ".vscode", STATE_DIR,
    ".gradle", "Pods", ".expo", ".parcel-cache", "bower_components", ".terraform",
}
MAX_FILE_BYTES = 400_000
MAX_FILES = 25_000

LANG_BY_EXT = {
    ".ts": "TypeScript", ".tsx": "TypeScript", ".mts": "TypeScript", ".cts": "TypeScript",
    ".js": "JavaScript", ".jsx": "JavaScript", ".mjs": "JavaScript", ".cjs": "JavaScript",
    ".py": "Python", ".go": "Go", ".rs": "Rust", ".rb": "Ruby", ".php": "PHP",
    ".java": "Java", ".kt": "Kotlin", ".swift": "Swift", ".cs": "C#", ".scala": "Scala",
    ".vue": "Vue", ".svelte": "Svelte", ".dart": "Dart", ".ex": "Elixir", ".exs": "Elixir",
    ".c": "C", ".h": "C", ".cpp": "C++", ".hpp": "C++", ".sql": "SQL", ".prisma": "Prisma",
}
CODE_EXTS = set(LANG_BY_EXT)
TEXT_EXTS = CODE_EXTS | {
    ".json", ".toml", ".yaml", ".yml", ".md", ".html", ".css", ".scss", ".env", ".example",
    ".graphql", ".gql", ".sh", ".cfg", ".ini", ".txt", ".xml", ".gradle", ".rake",
}

FOLDER_HINTS = {
    "src": "application source", "app": "app routes / screens", "pages": "page routes",
    "components": "UI components", "ui": "UI building blocks", "lib": "shared helpers",
    "utils": "small helpers", "hooks": "UI hooks", "api": "API handlers", "routes": "route handlers",
    "controllers": "request handlers", "services": "business logic", "models": "data models",
    "schemas": "validation / data shapes", "db": "database access", "prisma": "database schema",
    "migrations": "database migrations", "tests": "tests", "test": "tests", "__tests__": "tests",
    "spec": "tests", "e2e": "end-to-end tests", "scripts": "dev / ops scripts", "docs": "documentation",
    "public": "static files served as-is", "static": "static files", "assets": "images / fonts / media",
    "styles": "stylesheets", "config": "configuration", "cmd": "program entry points",
    "internal": "private packages", "pkg": "shared packages", "middleware": "request middleware",
    "store": "client state", "types": "shared types", "server": "server code", "client": "client code",
    "workers": "background jobs", "jobs": "background jobs", "templates": "templates",
    "infra": "infrastructure", "deploy": "deployment", ".github": "CI workflows",
}

FRAMEWORK_DEPS = {
    "next": "Next.js", "react": "React", "vue": "Vue", "nuxt": "Nuxt", "svelte": "Svelte",
    "@sveltejs/kit": "SvelteKit", "astro": "Astro", "@remix-run/react": "Remix", "solid-js": "Solid",
    "@angular/core": "Angular", "express": "Express", "fastify": "Fastify", "@nestjs/core": "NestJS",
    "hono": "Hono", "koa": "Koa", "electron": "Electron", "react-native": "React Native", "expo": "Expo",
    "fastapi": "FastAPI", "django": "Django", "flask": "Flask", "starlette": "Starlette",
    "streamlit": "Streamlit", "gin-gonic/gin": "Gin", "labstack/echo": "Echo", "gofiber/fiber": "Fiber",
    "rails": "Rails", "sinatra": "Sinatra", "laravel/framework": "Laravel", "axum": "Axum",
    "actix-web": "Actix", "spring-boot": "Spring Boot",
}
DATA_DEPS = {
    "prisma": "Prisma", "@prisma/client": "Prisma", "drizzle-orm": "Drizzle", "typeorm": "TypeORM",
    "sequelize": "Sequelize", "mongoose": "Mongoose", "knex": "Knex", "kysely": "Kysely",
    "@supabase/supabase-js": "Supabase", "firebase": "Firebase", "sqlalchemy": "SQLAlchemy",
    "sqlmodel": "SQLModel", "alembic": "Alembic", "psycopg": "Postgres (psycopg)",
    "psycopg2": "Postgres (psycopg2)", "pymongo": "MongoDB", "redis": "Redis", "ioredis": "Redis",
    "pg": "Postgres (pg)", "mysql2": "MySQL", "better-sqlite3": "SQLite", "gorm.io/gorm": "GORM",
    "diesel": "Diesel", "sqlx": "SQLx",
}
TEST_DEPS = {
    "jest": "Jest", "vitest": "Vitest", "mocha": "Mocha", "@playwright/test": "Playwright",
    "cypress": "Cypress", "pytest": "pytest", "@testing-library/react": "Testing Library",
    "supertest": "Supertest", "rspec": "RSpec", "phpunit/phpunit": "PHPUnit",
}
TOOL_DEPS = {
    "typescript": "TypeScript", "eslint": "ESLint", "prettier": "Prettier", "@biomejs/biome": "Biome",
    "tailwindcss": "Tailwind CSS", "styled-components": "styled-components", "@emotion/react": "Emotion",
    "sass": "Sass", "@mui/material": "MUI", "@chakra-ui/react": "Chakra UI", "zustand": "Zustand",
    "@reduxjs/toolkit": "Redux Toolkit", "@tanstack/react-query": "TanStack Query", "swr": "SWR",
    "zod": "Zod", "yup": "Yup", "pydantic": "Pydantic", "ruff": "Ruff", "black": "Black",
    "mypy": "mypy", "next-auth": "NextAuth", "@auth/core": "Auth.js", "@clerk/nextjs": "Clerk",
    "passport": "Passport", "lucia": "Lucia", "better-auth": "Better Auth", "jsonwebtoken": "jsonwebtoken",
    "bcrypt": "bcrypt", "bcryptjs": "bcryptjs", "argon2": "argon2", "stripe": "Stripe",
    "trpc": "tRPC", "@trpc/server": "tRPC", "graphql": "GraphQL", "socket.io": "Socket.IO",
    "bullmq": "BullMQ", "celery": "Celery", "pino": "pino", "winston": "winston",
}

# --- symbol and route patterns, per language family ---------------------------------
JS_SYMBOLS = [
    (re.compile(r"^\s*export\s+(?:default\s+)?(?:async\s+)?function\s*\*?\s*([A-Za-z_$][\w$]*)"), "function"),
    (re.compile(r"^\s*export\s+(?:const|let|var)\s+([A-Za-z_$][\w$]*)"), "export"),
    (re.compile(r"^\s*export\s+(?:default\s+)?(?:abstract\s+)?class\s+([A-Za-z_$][\w$]*)"), "class"),
    (re.compile(r"^\s*export\s+(?:interface|type|enum)\s+([A-Za-z_$][\w$]*)"), "type"),
    (re.compile(r"^\s*(?:async\s+)?function\s+([A-Za-z_$][\w$]*)"), "function"),
    (re.compile(r"^\s*class\s+([A-Za-z_$][\w$]*)"), "class"),
]
PY_SYMBOLS = [
    (re.compile(r"^(?:async\s+)?def\s+([A-Za-z_]\w*)"), "function"),
    (re.compile(r"^class\s+([A-Za-z_]\w*)"), "class"),
    (re.compile(r"^    (?:async\s+)?def\s+([A-Za-z_]\w*)"), "method"),
]
GO_SYMBOLS = [
    (re.compile(r"^func\s+(?:\([^)]*\)\s*)?([A-Za-z_]\w*)"), "function"),
    (re.compile(r"^type\s+([A-Za-z_]\w*)\s+(?:struct|interface)"), "type"),
]
RB_SYMBOLS = [(re.compile(r"^\s*def\s+(?:self\.)?([A-Za-z_]\w*[?!]?)"), "function"),
              (re.compile(r"^\s*(?:class|module)\s+([A-Z]\w*)"), "class")]
PHP_SYMBOLS = [(re.compile(r"^\s*(?:public|private|protected|static|\s)*function\s+([A-Za-z_]\w*)"), "function"),
               (re.compile(r"^\s*(?:final\s+|abstract\s+)?class\s+([A-Za-z_]\w*)"), "class")]
JVM_SYMBOLS = [(re.compile(r"^\s*(?:public|private|protected|internal|data|open|abstract|final|sealed|\s)*(?:class|interface|object|enum)\s+([A-Za-z_]\w*)"), "class")]
RS_SYMBOLS = [(re.compile(r"^\s*(?:pub(?:\([^)]*\))?\s+)?(?:async\s+)?fn\s+([A-Za-z_]\w*)"), "function"),
              (re.compile(r"^\s*(?:pub(?:\([^)]*\))?\s+)?(?:struct|enum|trait)\s+([A-Za-z_]\w*)"), "type")]

ROUTE_PATTERNS = [
    re.compile(r"\b(?:app|router|server|api|route|r)\.(get|post|put|patch|delete|all)\(\s*['\"`]([^'\"`]+)"),
    re.compile(r"@(?:app|router|api|bp|blueprint|\w+_router)\.(get|post|put|patch|delete|route)\(\s*['\"]([^'\"]*)"),
    re.compile(r"\.(GET|POST|PUT|PATCH|DELETE|HandleFunc|Handle)\(\s*\"([^\"]+)"),
    re.compile(r"Route::(get|post|put|patch|delete|resource|apiResource)\(\s*['\"]([^'\"]+)"),
    re.compile(r"@(Get|Post|Put|Patch|Delete|Request)Mapping\(\s*(?:value\s*=\s*|path\s*=\s*)?\"([^\"]*)"),
    re.compile(r"@(Get|Post|Put|Patch|Delete)\(\s*['\"]([^'\"]*)['\"]"),
    re.compile(r"\.route\(\s*\"([^\"]+)\"()"),
    re.compile(r"^\s*(get|post|put|patch|delete|resources|resource)\s+['\":]([\w/:\-]+)"),
    re.compile(r"\bpath\(\s*['\"]([^'\"]*)['\"]()"),
]
MODEL_PATTERNS = [
    (re.compile(r"^model\s+(\w+)\s*\{"), "prisma"),
    (re.compile(r"^class\s+(\w+)\(.*\btable\s*=\s*True"), "table"),
    (re.compile(r"^class\s+(\w+)\((?:[\w.]*\s*,\s*)*(?:Base|db\.Model|models\.Model|SQLModel|DeclarativeBase)\b"), "orm"),
    (re.compile(r"(?:mongoose\.)?model\(\s*['\"](\w+)['\"]"), "mongoose"),
    (re.compile(r"(?:pgTable|mysqlTable|sqliteTable)\(\s*['\"](\w+)['\"]"), "drizzle"),
    (re.compile(r"^class\s+(\w+)\s*<\s*(?:ApplicationRecord|ActiveRecord::Base)"), "activerecord"),
    (re.compile(r"CREATE\s+TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?[`\"]?(\w+)", re.I), "sql"),
    (re.compile(r"^type\s+(\w+)\s+struct\s*\{.*gorm", re.I), "gorm"),
]
ENV_PATTERNS = [
    re.compile(r"process\.env\.([A-Z][A-Z0-9_]+)"),
    re.compile(r"process\.env\[\s*['\"]([A-Z][A-Z0-9_]+)"),
    re.compile(r"import\.meta\.env\.([A-Z][A-Z0-9_]+)"),
    re.compile(r"os\.environ(?:\.get)?[\[(]\s*['\"]([A-Z][A-Z0-9_]+)"),
    re.compile(r"os\.getenv\(\s*['\"]([A-Z][A-Z0-9_]+)"),
    re.compile(r"ENV\[\s*['\"]([A-Z][A-Z0-9_]+)"),
    re.compile(r"\benv\(\s*['\"]([A-Z][A-Z0-9_]+)"),
    re.compile(r"os\.Getenv\(\s*\"([A-Z][A-Z0-9_]+)"),
    re.compile(r"std::env::var\(\s*\"([A-Z][A-Z0-9_]+)"),
]
WORD_SPLIT = re.compile(r"[A-Z]?[a-z]+|[A-Z]+(?![a-z])|\d+")


def _symbols_for(ext):
    if ext in (".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".mts", ".cts", ".vue", ".svelte"):
        return JS_SYMBOLS
    return {".py": PY_SYMBOLS, ".go": GO_SYMBOLS, ".rb": RB_SYMBOLS, ".php": PHP_SYMBOLS,
            ".java": JVM_SYMBOLS, ".kt": JVM_SYMBOLS, ".scala": JVM_SYMBOLS, ".cs": JVM_SYMBOLS,
            ".rs": RS_SYMBOLS}.get(ext, [])


def _run(cmd, cwd):
    try:
        out = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=20)
        return out.stdout if out.returncode == 0 else None
    except (OSError, subprocess.SubprocessError):
        return None


def git_head(root):
    out = _run(["git", "rev-parse", "--short", "HEAD"], root)
    return out.strip() if out else None


def list_files(root):
    """Project files relative to root. Uses git when available so .gitignore is respected."""
    out = _run(["git", "ls-files", "-co", "--exclude-standard", "-z"], root)
    files = []
    if out is not None:
        for rel in out.split("\0"):
            if not rel:
                continue
            parts = rel.split("/")
            if any(p in SKIP_DIRS for p in parts[:-1]):
                continue
            files.append(rel)
    else:
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".") or d == ".github"]
            for name in filenames:
                files.append(os.path.relpath(os.path.join(dirpath, name), root).replace(os.sep, "/"))
            if len(files) > MAX_FILES:
                break
    files.sort()
    return files[:MAX_FILES]


def _read(path):
    try:
        if os.path.getsize(path) > MAX_FILE_BYTES:
            return None
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            return fh.read()
    except OSError:
        return None


def parse_file(root, rel):
    """Return the facts we keep about one file: symbols, routes, models, env vars."""
    ext = os.path.splitext(rel)[1].lower()
    base = os.path.basename(rel)
    record = {"symbols": [], "routes": [], "models": [], "env": [], "lines": 0}
    if ext not in TEXT_EXTS and not base.startswith(".env") and base not in ("Gemfile", "Makefile", "Dockerfile"):
        return record
    text = _read(os.path.join(root, rel))
    if text is None:
        return record
    lines = text.splitlines()
    record["lines"] = len(lines)
    if base.startswith(".env"):
        for line in lines:
            m = re.match(r"^\s*(?:export\s+)?([A-Z][A-Z0-9_]+)\s*=", line)
            if m:
                record["env"].append(m.group(1))
        return record
    sym_patterns = _symbols_for(ext)
    for i, line in enumerate(lines, 1):
        if len(line) > 400:
            continue
        for pat, kind in sym_patterns:
            m = pat.match(line)
            if m:
                record["symbols"].append([m.group(1), kind, i])
                break
        if ext in CODE_EXTS:
            for pat in ROUTE_PATTERNS:
                m = pat.search(line)
                if m:
                    groups = [g for g in m.groups()]
                    if len(groups) == 2 and groups[1] != "" and groups[0] and not groups[0].startswith("/"):
                        method, path = groups[0].upper(), groups[1]
                    else:
                        method, path = "ANY", groups[0]
                    if path.startswith("/") or method != "ANY" or pat.pattern.startswith("\\bpath"):
                        record["routes"].append([method, path, i])
                    break
            for pat, kind in MODEL_PATTERNS:
                m = pat.search(line)
                if m:
                    record["models"].append([m.group(1), kind, i])
                    break
            for pat in ENV_PATTERNS:
                for m in pat.finditer(line):
                    record["env"].append(m.group(1))
    record["env"] = sorted(set(record["env"]))
    return record


def _file_routes(rel):
    """Routes implied by file-system routing (Next.js, SvelteKit, Nuxt, Remix, Astro)."""
    parts = rel.split("/")
    name = parts[-1]
    stem, ext = os.path.splitext(name)
    if ext not in (".ts", ".tsx", ".js", ".jsx", ".vue", ".svelte", ".astro", ".mdx"):
        return []
    try:
        if "app" in parts and stem in ("page", "route", "+page", "+server"):
            seg = parts[parts.index("app") + 1:-1]
            kind = "API" if stem in ("route", "+server") else "PAGE"
        elif "routes" in parts and stem.startswith("+"):
            seg = parts[parts.index("routes") + 1:-1]
            kind = "API" if stem == "+server" else "PAGE"
        elif "pages" in parts and not stem.startswith("_"):
            seg = parts[parts.index("pages") + 1:-1] + ([] if stem == "index" else [stem])
            kind = "API" if seg[:1] == ["api"] else "PAGE"
        else:
            return []
    except ValueError:
        return []
    seg = [s for s in seg if not (s.startswith("(") and s.endswith(")")) and not s.startswith("@")]
    return [[kind, "/" + "/".join(seg), rel]]


def _load_json(path):
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def _detect_one(root, files):
    fileset = set(files)
    stack = {"languages": [], "frameworks": [], "data": [], "tests": [], "tools": [],
             "package_manager": None, "commands": [], "manifests": []}
    deps = set()
    pkg = _load_json(os.path.join(root, "package.json")) if "package.json" in fileset else None
    if pkg:
        stack["manifests"].append("package.json")
        for key in ("dependencies", "devDependencies", "peerDependencies"):
            deps.update((pkg.get(key) or {}).keys())
        pm = "npm"
        for lock, name in (("pnpm-lock.yaml", "pnpm"), ("yarn.lock", "yarn"), ("bun.lockb", "bun"), ("bun.lock", "bun")):
            if lock in fileset:
                pm = name
        stack["package_manager"] = pm
        run = "npm run" if pm == "npm" else pm
        for script in (pkg.get("scripts") or {}):
            stack["commands"].append(f"{run} {script}")
        install = {"npm": "npm install", "pnpm": "pnpm install", "yarn": "yarn", "bun": "bun install"}[pm]
        stack["commands"].insert(0, install)
    py_text = ""
    for name in ("pyproject.toml", "requirements.txt", "requirements-dev.txt", "Pipfile", "setup.py", "setup.cfg"):
        if name in fileset:
            stack["manifests"].append(name)
            py_text += (_read(os.path.join(root, name)) or "").lower() + "\n"
    if py_text:
        for token in re.findall(r"[a-z0-9_.\-]+", py_text):
            deps.add(token)
        if "uv.lock" in fileset:
            stack["package_manager"] = stack["package_manager"] or "uv"
        elif "poetry.lock" in fileset:
            stack["package_manager"] = stack["package_manager"] or "poetry"
        else:
            stack["package_manager"] = stack["package_manager"] or "pip"
    for name, label in (("go.mod", "Go modules"), ("Cargo.toml", "Cargo"), ("Gemfile", "Bundler"),
                        ("composer.json", "Composer"), ("pom.xml", "Maven"), ("build.gradle", "Gradle"),
                        ("build.gradle.kts", "Gradle"), ("pubspec.yaml", "pub"), ("mix.exs", "Mix")):
        if name in fileset:
            stack["manifests"].append(name)
            text = (_read(os.path.join(root, name)) or "").lower()
            for token in re.findall(r"[a-z0-9_.\-/@]+", text):
                deps.add(token)
            stack["package_manager"] = stack["package_manager"] or label
    for dep in list(deps):
        if "/" in dep and not dep.startswith("@"):
            deps.add(dep.split("/", 1)[1])
            deps.add("/".join(dep.split("/")[-2:]))
    for table, slot in ((FRAMEWORK_DEPS, "frameworks"), (DATA_DEPS, "data"), (TEST_DEPS, "tests"), (TOOL_DEPS, "tools")):
        found = []
        for dep, label in table.items():
            if dep in deps and label not in found:
                found.append(label)
        stack[slot] = found
    if "schema.prisma" in {os.path.basename(f) for f in files} and "Prisma" not in stack["data"]:
        stack["data"].append("Prisma")
    if any(f.endswith("_test.go") for f in files):
        stack["tests"].append("go test")
        stack["commands"].append("go test ./...")
    if py_text and "pytest" not in [t.lower() for t in stack["tests"]] and any(
            os.path.basename(f).startswith("test_") and f.endswith(".py") for f in files):
        stack["tests"].append("pytest")
    if "pytest" in stack["tests"]:
        stack["commands"].append("pytest")
    if "Makefile" in fileset:
        text = _read(os.path.join(root, "Makefile")) or ""
        for target in re.findall(r"^([A-Za-z][\w\-]*):(?!=)", text, re.M)[:12]:
            stack["commands"].append(f"make {target}")
    if "Cargo.toml" in fileset:
        stack["commands"] += ["cargo build", "cargo test"]
    tsconfig = _load_json(os.path.join(root, "tsconfig.json")) if "tsconfig.json" in fileset else None
    if tsconfig and (tsconfig.get("compilerOptions") or {}).get("strict"):
        stack["tools"].append("TS strict mode")
    if "components.json" in fileset:
        stack["tools"].append("shadcn/ui")
    if any(os.path.basename(f) in ("Dockerfile", "docker-compose.yml", "compose.yaml", "docker-compose.yaml") for f in files):
        stack["tools"].append("Docker")
    if any(f.startswith(".github/workflows/") for f in files):
        stack["tools"].append("GitHub Actions")
    langs = Counter()
    for f in files:
        lang = LANG_BY_EXT.get(os.path.splitext(f)[1].lower())
        if lang and lang not in ("SQL", "Prisma"):
            langs[lang] += 1
    stack["languages"] = [f"{lang} ({n})" for lang, n in langs.most_common(5)]
    stack["commands"] = list(dict.fromkeys(stack["commands"]))[:20]
    return stack


MANIFEST_NAMES = ("package.json", "pyproject.toml", "requirements.txt", "go.mod", "Cargo.toml", "Gemfile",
                  "composer.json", "pom.xml", "build.gradle", "build.gradle.kts", "pubspec.yaml", "mix.exs")


def detect_stack(root, files):
    """Stack for the root, plus any sub-projects (monorepo packages) up to two folders deep."""
    stack = _detect_one(root, files)
    subdirs = sorted({f.rsplit("/", 1)[0] for f in files
                      if "/" in f and f.count("/") <= 2 and f.rsplit("/", 1)[1] in MANIFEST_NAMES})
    workspaces = []
    for sub in subdirs:
        prefix = sub + "/"
        sub_files = [f[len(prefix):] for f in files if f.startswith(prefix)]
        sub_stack = _detect_one(os.path.join(root, sub), sub_files)
        if not sub_stack["manifests"]:
            continue
        workspaces.append(sub)
        for key in ("frameworks", "data", "tests", "tools"):
            for item in sub_stack[key]:
                if item not in stack[key]:
                    stack[key].append(item)
        stack["manifests"] += [f"{sub}/{m}" for m in sub_stack["manifests"]]
        stack["commands"] += [f"cd {sub} && {c}" for c in sub_stack["commands"][:8]]
    stack["workspaces"] = workspaces
    stack["commands"] = list(dict.fromkeys(stack["commands"]))[:28]
    return stack


def classify(files, stack):
    """'new' when there is basically nothing to respect yet, otherwise 'existing'."""
    code = [f for f in files if os.path.splitext(f)[1].lower() in CODE_EXTS]
    if len(code) <= 3 and not stack["manifests"]:
        return "new"
    return "existing"


def _folders(files):
    counts = defaultdict(Counter)
    for f in files:
        parts = f.split("/")
        if len(parts) == 1:
            continue
        top = parts[0]
        key = top if len(parts) == 2 else top + "/" + parts[1]
        ext = os.path.splitext(f)[1].lower() or "(none)"
        counts[top][ext] += 1
        if len(parts) > 2:
            counts[key][ext] += 1
    rows = []
    for key in sorted(counts):
        total = sum(counts[key].values())
        name = key.split("/")[-1]
        hint = FOLDER_HINTS.get(name, "")
        main_ext = ", ".join(e for e, _ in counts[key].most_common(2))
        rows.append((key, total, main_ext, hint))
    tops = [r for r in rows if "/" not in r[0]]
    subs = sorted([r for r in rows if "/" in r[0]], key=lambda r: -r[1])[:max(0, 30 - len(tops))]
    return sorted(tops + subs)


def _entry_points(files):
    names = {"main.py", "app.py", "manage.py", "server.py", "wsgi.py", "asgi.py", "index.ts", "index.js",
             "main.ts", "main.tsx", "main.js", "server.ts", "server.js", "app.ts", "app.js", "main.go",
             "main.rs", "layout.tsx", "middleware.ts", "middleware.js", "Program.cs"}
    out = [f for f in files if os.path.basename(f) in names and f.count("/") <= 3]
    return out[:15]


def build(root, force=False):
    """Build or refresh the map. Returns a summary dict."""
    started = time.time()
    root = os.path.abspath(root)
    state_dir = os.path.join(root, STATE_DIR)
    os.makedirs(state_dir, exist_ok=True)
    cache_path = os.path.join(state_dir, "cache.json")
    cache = {} if force else (_load_json(cache_path) or {})
    if cache.get("version") != __version__:
        cache = {}
    old = cache.get("files", {})
    files = list_files(root)
    parsed, reused, records = 0, 0, {}
    for rel in files:
        full = os.path.join(root, rel)
        try:
            st = os.stat(full)
        except OSError:
            continue
        sig = [st.st_mtime_ns, st.st_size]
        prev = old.get(rel)
        if prev and prev.get("sig") == sig:
            records[rel] = prev
            reused += 1
            continue
        rec = parse_file(root, rel)
        rec["sig"] = sig
        records[rel] = rec
        parsed += 1
    stack = detect_stack(root, files)
    status = classify(files, stack)
    head = git_head(root)
    with open(cache_path, "w", encoding="utf-8") as fh:
        json.dump({"version": __version__, "head": head, "built": int(time.time()), "files": records}, fh)
    _write_index(state_dir, records)
    summary = _write_map(root, state_dir, files, records, stack, status, head)
    summary.update({"parsed": parsed, "reused": reused, "seconds": round(time.time() - started, 2)})
    return summary


def _write_index(state_dir, records):
    rows = []
    for rel, rec in records.items():
        for name, kind, line in rec.get("symbols", []):
            rows.append(f"{name}\t{kind}\t{rel}:{line}")
        for method, path, line in rec.get("routes", []):
            rows.append(f"{method} {path}\troute\t{rel}:{line}")
        for name, kind, line in rec.get("models", []):
            rows.append(f"{name}\tmodel:{kind}\t{rel}:{line}")
    with open(os.path.join(state_dir, "index.tsv"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(rows) + ("\n" if rows else ""))


def _write_map(root, state_dir, files, records, stack, status, head):
    routes, models, env = [], [], set()
    for rel, rec in records.items():
        for method, path, line in rec.get("routes", []):
            routes.append((method, path, f"{rel}:{line}"))
        for name, kind, line in rec.get("models", []):
            models.append((name, kind, f"{rel}:{line}"))
        env.update(rec.get("env", []))
        for kind, path, where in _file_routes(rel):
            routes.append((kind, path, where))
    routes = sorted(set(routes), key=lambda r: (r[1], r[0]))
    models = sorted({(m[0], m[1]): m for m in models}.values())
    total_lines = sum(rec.get("lines", 0) for rec in records.values())
    source_bytes = 0
    for rel in files:
        if os.path.splitext(rel)[1].lower() in CODE_EXTS:
            try:
                source_bytes += os.path.getsize(os.path.join(root, rel))
            except OSError:
                pass

    def join(items, empty="none found"):
        return ", ".join(items) if items else empty

    out = []
    out.append(f"# Project map: {os.path.basename(root)}")
    out.append("")
    out.append(f"<!-- built by 100x {__version__} from commit {head or 'no-git'}; refresh: x100 map -->")
    out.append("")
    out.append(f"**Status:** {status} project · {len(files)} files · {total_lines:,} lines read")
    out.append("")
    out.append("## Stack")
    out.append(f"- Languages: {join(stack['languages'])}")
    out.append(f"- Frameworks: {join(stack['frameworks'])}")
    out.append(f"- Data: {join(stack['data'])}")
    out.append(f"- Tests: {join(stack['tests'], 'none found (add them)')}")
    out.append(f"- Tooling: {join(stack['tools'])}")
    out.append(f"- Package manager: {stack['package_manager'] or 'none'} · manifests: {join(stack['manifests'])}")
    if stack.get("workspaces"):
        out.append(f"- Sub-projects: {join([f'`{w}/`' for w in stack['workspaces']])}")
    out.append("")
    out.append("## Commands")
    if stack["commands"]:
        out += [f"- `{c}`" for c in stack["commands"]]
    else:
        out.append("- none found")
    out.append("")
    out.append("## Folders")
    for key, total, exts, hint in _folders(files):
        out.append(f"- `{key}/` {total} files ({exts})" + (f": {hint}" if hint else ""))
    if not files:
        out.append("- empty")
    out.append("")
    entries = _entry_points(files)
    out.append("## Entry points")
    out += [f"- `{e}`" for e in entries] or ["- none found"]
    out.append("")
    out.append(f"## Routes ({len(routes)})")
    for method, path, where in routes[:60]:
        out.append(f"- {method} `{path}` → `{where}`")
    if len(routes) > 60:
        out.append(f"- … {len(routes) - 60} more: run `x100 find <word>`")
    if not routes:
        out.append("- none found")
    out.append("")
    out.append(f"## Data models ({len(models)})")
    for name, kind, where in models[:50]:
        out.append(f"- `{name}` ({kind}) → `{where}`")
    if not models:
        out.append("- none found")
    out.append("")
    out.append(f"## Environment variables ({len(env)})")
    out.append(join([f"`{e}`" for e in sorted(env)[:60]]))
    out.append("")
    out.append("## How to use this map")
    out.append("- Read this file instead of exploring the repo. Open only the files a task needs.")
    out.append("- Find files for a task with `x100 find <words>` (searches symbols, routes, models and paths).")
    out.append("- Follow the stack and tooling above. Do not add a library that duplicates one already listed.")
    text = "\n".join(out) + "\n"
    with open(os.path.join(state_dir, "map.md"), "w", encoding="utf-8") as fh:
        fh.write(text)
    return {"status": status, "files": len(files), "routes": len(routes), "models": len(models),
            "env": len(env), "map_bytes": len(text.encode("utf-8")), "source_bytes": source_bytes,
            "head": head}


def changed_since_map(root):
    """How many files changed since the map was built (by size/mtime). None if there is no map."""
    cache = _load_json(os.path.join(root, STATE_DIR, "cache.json"))
    if not cache:
        return None
    old = cache.get("files", {})
    files = list_files(root)
    changed = 0
    for rel in files:
        prev = old.get(rel)
        try:
            st = os.stat(os.path.join(root, rel))
        except OSError:
            continue
        if not prev or prev.get("sig") != [st.st_mtime_ns, st.st_size]:
            changed += 1
    changed += len(set(old) - set(files))
    return changed


SYNONYMS = {
    "login": ["auth", "signin", "session", "password", "credential"],
    "signin": ["login", "auth", "session"], "signup": ["register", "auth", "user"],
    "auth": ["login", "session", "token", "jwt", "middleware"], "user": ["account", "profile", "member"],
    "pay": ["payment", "checkout", "stripe", "billing", "invoice"], "payment": ["checkout", "stripe", "billing"],
    "upload": ["file", "storage", "s3", "blob"], "email": ["mail", "notify", "smtp", "resend"],
    "search": ["query", "filter", "index"], "dashboard": ["admin", "stats", "chart", "overview"],
    "job": ["queue", "worker", "cron", "task"], "db": ["database", "model", "schema", "migration"],
}


STOPWORDS = {"add", "with", "the", "and", "for", "new", "make", "create", "build", "fix", "update", "use",
             "using", "into", "from", "that", "this", "some", "all", "get", "set", "please", "want", "need"}
GENERATED = re.compile(r"(\.gen\.|\.generated\.|\.min\.|-lock\.|\.lock$|/generated/|_pb2\.py$|\.d\.ts$)")


def _words(text):
    return [w.lower() for w in WORD_SPLIT.findall(text)]


def find(root, query, limit=15):
    """Rank files for a task description using the index. Returns [(score, path, [hits])].

    Rare words count more than common ones (a word found in 2 files says more than one found in 200).
    """
    import math
    index_path = os.path.join(root, STATE_DIR, "index.tsv")
    if not os.path.exists(index_path):
        return None
    terms = {}
    for w in _words(query):
        if len(w) < 3 or w in STOPWORDS:
            continue
        terms[w] = max(terms.get(w, 0), 3)
        for syn in SYNONYMS.get(w, []):
            terms[syn] = max(terms.get(syn, 0), 1)
    entries = []
    with open(index_path, encoding="utf-8") as fh:
        for row in fh:
            parts = row.rstrip("\n").split("\t")
            if len(parts) == 3:
                entries.append(parts)
    all_files = list_files(root)
    path_words = {rel: set(_words(rel)) for rel in all_files}
    sym_words = defaultdict(set)
    for name, kind, where in entries:
        sym_words[where.rsplit(":", 1)[0]].update(_words(name) + [name.lower()])
    n_files = max(len(all_files), 1)
    df = {}
    for term in terms:
        df[term] = sum(1 for rel in all_files
                       if any(w.startswith(term) for w in path_words[rel] | sym_words.get(rel, set()))) or 1
    idf = {t: math.log(1 + n_files / df[t]) for t in terms}
    scores, hits, seen = Counter(), defaultdict(list), set()
    for name, kind, where in entries:
        path = where.rsplit(":", 1)[0]
        name_words = set(_words(name)) | {name.lower()}
        for term, weight in terms.items():
            if any(nw.startswith(term) for nw in name_words):
                bonus = 2 if kind == "route" or kind.startswith("model") else 1
                if (path, term) not in seen or bonus == 2:
                    scores[path] += weight * bonus * idf[term]
                    seen.add((path, term))
                if len(hits[path]) < 4:
                    hits[path].append(f"{name} ({kind}) :{where.rsplit(':', 1)[1]}")
                break
    for rel, words in path_words.items():
        for term, weight in terms.items():
            if any(pw.startswith(term) for pw in words):
                scores[rel] += weight * 2 * idf[term]
    for path in list(scores):
        if GENERATED.search(path):
            scores[path] *= 0.2
    ranked = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))[:limit]
    return [(round(score, 1), path, hits.get(path, [])) for path, score in ranked]
