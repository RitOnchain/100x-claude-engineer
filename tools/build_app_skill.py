#!/usr/bin/env python3
"""Package the Claude app edition: dist/100x-engineer.zip, built from the same engine files as the plugin.

Usage: python3 tools/build_app_skill.py [--check]
  --check  exit 1 if the committed zip is out of date (used in CI)
"""
import io
import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "100x-engineer"
OUT = os.path.join(ROOT, "dist", f"{NAME}.zip")
FIXED_TIME = (2026, 1, 1, 0, 0, 0)  # constant timestamps keep the zip byte-identical between builds


def entries():
    yield f"{NAME}/SKILL.md", os.path.join(ROOT, "claude-app", "SKILL.md")
    yield f"{NAME}/references/unslop.md", os.path.join(ROOT, "engine", "unslop.md")
    yield f"{NAME}/references/plan-template.md", os.path.join(ROOT, "engine", "templates", "plan.md")
    for sub in ("lenses", "playbooks"):
        folder = os.path.join(ROOT, "engine", sub)
        for name in sorted(os.listdir(folder)):
            if name.endswith(".md"):
                yield f"{NAME}/references/{sub}/{name}", os.path.join(folder, name)
    yield f"{NAME}/scripts/x100.py", os.path.join(ROOT, "engine", "x100.py")
    pkg = os.path.join(ROOT, "engine", "x100")
    for name in sorted(os.listdir(pkg)):
        if name.endswith(".py"):
            yield f"{NAME}/scripts/x100/{name}", os.path.join(pkg, name)


def build_bytes():
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for arc, src in entries():
            with open(src, "rb") as fh:
                data = fh.read()
            if arc.endswith(".md"):
                # Plugin paths become paths relative to the skill folder.
                data = data.replace(b"${CLAUDE_PLUGIN_ROOT}/engine/unslop.md", b"references/unslop.md")
                data = data.replace(b"${CLAUDE_PLUGIN_ROOT}/engine/", b"references/")
            info = zipfile.ZipInfo(arc, date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, data)
    return buf.getvalue()


def contents(data):
    """File names and uncompressed bytes. Compressed bytes differ between zlib builds, so compare these."""
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as zf:
            return [(i.filename, zf.read(i)) for i in zf.infolist()]
    except zipfile.BadZipFile:
        return None


def main(argv):
    data = build_bytes()
    if "--check" in argv:
        try:
            with open(OUT, "rb") as fh:
                current = fh.read()
        except OSError:
            current = b""
        if contents(current) != contents(data):
            print(f"{os.path.relpath(OUT, ROOT)} is out of date. Run: python3 tools/build_app_skill.py")
            return 1
        print("app skill zip is up to date")
        return 0
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as fh:
        fh.write(data)
    with zipfile.ZipFile(OUT) as zf:
        names = zf.namelist()
    print(f"wrote {os.path.relpath(OUT, ROOT)}: {len(names)} files, {len(data) / 1024:.1f} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
