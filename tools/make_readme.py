#!/usr/bin/env python3
"""Write README.md from README.template.md: fills {{ask:...}}, {{code:...}} and {{try:...}} with encoded Claude links
and {{count:...}} with numbers read from the repo. Usage: python3 tools/make_readme.py [--check]"""
import glob
import os
import re
import sys
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "RitOnchain/100x-claude-engineer"


def _prompt(text):
    text = " ".join(text.split())
    if len(text) > 1200:
        raise SystemExit(f"prompt over 1,200 characters: {text[:60]}...")
    return quote(text, safe="")


def ask(text):
    return (f"[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)]"
            f"(https://claude.ai/new?q={_prompt(text)})")


def try_(text):
    return (f"[![Try it in Claude](https://img.shields.io/badge/Try_it_in_Claude-no_install-D97757?style=for-the-badge&logo=claude&logoColor=white)]"
            f"(https://claude.ai/new?q={_prompt(text)})")


def code(text):
    return (f"[![Open in Claude Code](https://img.shields.io/badge/Open_in_Claude_Code-→-191919?style=for-the-badge&logo=claude&logoColor=white)]"
            f"(https://claude.ai/code/new?q={_prompt(text)}&repo={REPO})")


def counts():
    return {
        "skills": len(glob.glob(os.path.join(ROOT, "skills", "*", "SKILL.md"))),
        "lenses": len(glob.glob(os.path.join(ROOT, "engine", "lenses", "*.md"))),
        "playbooks": len(glob.glob(os.path.join(ROOT, "engine", "playbooks", "*.md"))),
        "tests": len(re.findall(r"^    def test_", open(os.path.join(ROOT, "tests", "test_x100.py")).read(), re.M)),
    }


def render(template):
    c = counts()
    template = re.sub(r"\{\{count:(\w+)\}\}", lambda m: str(c[m.group(1)]), template)
    template = re.sub(r"\{\{ask:(.+?)\}\}", lambda m: ask(m.group(1)), template, flags=re.S)
    template = re.sub(r"\{\{try:(.+?)\}\}", lambda m: try_(m.group(1)), template, flags=re.S)
    template = re.sub(r"\{\{code:(.+?)\}\}", lambda m: code(m.group(1)), template, flags=re.S)
    if "{{" in template:
        raise SystemExit("unreplaced token left in README")
    return template


def main(argv):
    with open(os.path.join(ROOT, "README.template.md"), encoding="utf-8") as fh:
        out = render(fh.read())
    target = os.path.join(ROOT, "README.md")
    if "--check" in argv:
        current = open(target, encoding="utf-8").read() if os.path.exists(target) else ""
        if current != out:
            print("README.md is out of date. Run: python3 tools/make_readme.py")
            return 1
        print("README.md is up to date")
        return 0
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(out)
    print("wrote README.md", counts())
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
