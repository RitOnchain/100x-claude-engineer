#!/usr/bin/env python3
"""Check every relative link and #anchor in every Markdown file. Exit 1 on any broken one.

Anchors follow GitHub's rule: lowercase, punctuation and emoji dropped, spaces become hyphens,
repeated headings get -1, -2. A heading that starts with an emoji keeps a leading hyphen.
"""
import os
import re
import sys
import unicodedata
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", "node_modules", ".100x", "__pycache__"}
MD_LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HTML_LINK = re.compile(r"(?:href|src|srcset)=\"([^\"]+)\"")
FENCE = re.compile(r"^\s*(```|~~~)")


def slug(heading):
    text = re.sub(r"<[^>]+>", "", heading).strip().lower()
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    out = []
    for ch in text:
        cat = unicodedata.category(ch)
        if ch in (" ", "-"):
            out.append("-")
        elif ch == "_" or cat[0] in ("L", "N"):
            out.append(ch)
    return "".join(out)


def anchors_of(path, cache={}):
    if path in cache:
        return cache[path]
    found, seen, in_code = set(), {}, False
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if FENCE.match(line):
                in_code = not in_code
                continue
            if in_code:
                continue
            m = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", line)
            if not m:
                continue
            base = slug(m.group(2))
            n = seen.get(base, 0)
            found.add(base if n == 0 else f"{base}-{n}")
            seen[base] = n + 1
    cache[path] = found
    return found


def links_in(path):
    in_code = False
    with open(path, encoding="utf-8") as fh:
        for no, line in enumerate(fh, 1):
            if FENCE.match(line):
                in_code = not in_code
                continue
            if in_code:
                continue
            line = re.sub(r"`[^`]*`", "", line)
            for m in list(MD_LINK.finditer(line)) + list(HTML_LINK.finditer(line)):
                yield no, m.group(1)


def main():
    errors, checked = [], 0
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if not name.endswith(".md"):
                continue
            path = os.path.join(dirpath, name)
            for no, target in links_in(path):
                if re.match(r"^[a-z][a-z0-9+.-]*:", target) or target.startswith("//"):
                    continue
                checked += 1
                file_part, _, anchor = target.partition("#")
                dest = path if not file_part else os.path.normpath(os.path.join(dirpath, unquote(file_part)))
                rel = os.path.relpath(path, ROOT)
                if not os.path.exists(dest):
                    errors.append(f"{rel}:{no}: missing file {target}")
                    continue
                if anchor and dest.endswith(".md") and anchor not in anchors_of(dest):
                    errors.append(f"{rel}:{no}: missing anchor #{anchor} in {os.path.relpath(dest, ROOT)}")
    for e in errors:
        print(e)
    print(f"checked {checked} relative links: {len(errors)} broken")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
