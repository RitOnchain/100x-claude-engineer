#!/usr/bin/env python3
"""Render the README's animated demo (assets/demo.svg) and the team grid (assets/team-light.svg, team-dark.svg).

The demo replays example 2 (docs/examples/02-existing-project-login), condensed: every line is taken from that
recorded run. Usage: python3 tools/visuals.py
"""
import os
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACCENT = "#D97757"
MONO = "ui-monospace, 'SF Mono', Menlo, Consolas, 'DejaVu Sans Mono', monospace"
SANS = "-apple-system, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"

# (text, colour key). Colour keys: p prompt, d dim, w white, a accent, g green, r red, y yellow
DEMO = [
    ("> /100x:build add user accounts and login", "p"),
    ("", "d"),
    ("● Read .100x/map.md (~290 tokens): FastAPI · SQLModel · pytest · 4 routes", "w"),
    ("● Size: medium · playbook: auth-login · lenses: security, backend, data, testing", "w"),
    ("● Caught in the plan, before any code:", "a"),
    ("    GET /{code} would swallow the new /me routes  →  declare them first", "y"),
    ("    create_all() never alters tables  →  safe upgrade for old databases", "y"),
    ("● Tests first. One fails: login reused signup rules (422, limiter skipped)  →  fixed", "y"),
    ("", "d"),
    ("$ x100 check all", "p"),
    ("  C1 PASS  signup + login set an HttpOnly, Secure, SameSite session cookie", "g"),
    ("  C2 PASS  wrong password and unknown email get the identical 401", "g"),
    ("  C3 PASS  the 6th failed login in 15 minutes gets 429", "g"),
    ("  C4 PASS  logout kills the session on the server", "g"),
    ("  C5 PASS  databases from the old version upgrade; old links still redirect", "g"),
    ("  C6 PASS  /me/links lists your links; anonymous links still work", "g"),
    ("  C7 PASS  full test suite + lint", "g"),
    ("$ x100 check C4 --expect-fail      # planted bug: logout forgets the session", "p"),
    ("  C4 CAUGHT the planted bug", "a"),
    ("", "d"),
    ("✓ PROVEN · 7/7 checks · report: .100x/report.md", "G"),
]

COLOURS = {"p": "#F4F1EA", "d": "#8A847A", "w": "#D9D4CB", "a": ACCENT, "g": "#8BC79A", "y": "#E6C07B",
           "r": "#E07A6F", "G": "#8BC79A"}


def demo_svg():
    w, line_h, top = 1000, 22, 64
    h = top + line_h * len(DEMO) + 34
    cycle = 22.0  # seconds per loop
    step = 0.55   # seconds between lines
    styles, rows = [], []
    for i, (text, key) in enumerate(DEMO):
        start = 0.6 + i * step
        a = start / cycle * 100
        b = (start + 0.25) / cycle * 100
        styles.append(f"@keyframes l{i}{{0%,{a:.2f}%{{opacity:0}}{b:.2f}%,94%{{opacity:1}}98%,100%{{opacity:0}}}}"
                      f".l{i}{{animation:l{i} {cycle}s linear infinite}}")
        if not text:
            continue
        weight = ' font-weight="700"' if key in ("p", "G") else ""
        rows.append(f'<text xml:space="preserve" class="l{i}" x="28" y="{top + i * line_h}" fill="{COLOURS[key]}"{weight}>'
                    f'{escape(text)}</text>')
    cursor_y = top + (len(DEMO) - 1) * line_h - 15
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"
 aria-label="Recorded run of /100x:build add user accounts and login: the plan catches two traps, tests catch a bug, 7 of 7 checks pass, a planted bug is caught, PROVEN.">
<style>
text{{font-family:{MONO};font-size:14.5px;white-space:pre}}
{"".join(styles)}
@keyframes blink{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}}
.cur{{animation:blink 1s step-end infinite}}
@media (prefers-reduced-motion: reduce){{[class^=l]{{animation:none!important;opacity:1}}}}
</style>
<rect width="{w}" height="{h}" rx="14" fill="#1A1918"/>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="none" stroke="#3A3835"/>
<circle cx="26" cy="22" r="6" fill="#E07A6F"/><circle cx="46" cy="22" r="6" fill="#E6C07B"/><circle cx="66" cy="22" r="6" fill="#8BC79A"/>
<text x="{w / 2}" y="27" text-anchor="middle" fill="#8A847A" style="font-size:13px">claude · shortlink (FastAPI) · recorded run, condensed</text>
<line x1="0" y1="40" x2="{w}" y2="40" stroke="#2E2C2A"/>
{"".join(rows)}
<rect class="cur" x="28" y="{cursor_y + line_h + 6}" width="9" height="16" fill="{ACCENT}"/>
</svg>
'''


TEAM = [
    ("Architect", "puts code where it belongs", "one deployable until you need two"),
    ("Backend", "timeouts, retries, idempotent writes", "a latency budget per endpoint"),
    ("API", "one error shape, cursor paging", "no silent breaking changes"),
    ("Data", "constraints in the database", "migrations that roll back"),
    ("Security", "rate limits, no account leaks", "authorization on every request"),
    ("Frontend", "loading, empty and error states", "forms that keep your input"),
    ("Accessibility", "keyboard, contrast, labels", "focus that lands somewhere"),
    ("Performance", "measure first, kill N+1 queries", "every list has a limit"),
    ("Reliability", "webhooks verified and deduped", "degrade instead of crash"),
    ("QA", "tests that can actually fail", "the riskiest path first"),
    ("DevOps", "five-command setup, CI on PRs", "secrets never in code"),
    ("Product", "the first five minutes first", "defaults instead of questions"),
]

PALETTES = {
    "light": {"bg": "#F5F1E9", "card": "#FFFDF8", "ink": "#1F1E1D", "muted": "#5E5A53", "line": "#DDD6C8"},
    "dark": {"bg": "#1F1E1D", "card": "#2A2927", "ink": "#F4F1EA", "muted": "#B8B2A7", "line": "#3A3835"},
}


def team_svg(mode):
    p = PALETTES[mode]
    cols, cw, ch, gap, pad = 4, 290, 118, 16, 24
    rows = (len(TEAM) + cols - 1) // cols
    w = pad * 2 + cols * cw + (cols - 1) * gap
    h = pad * 2 + rows * ch + (rows - 1) * gap
    cards = []
    for i, (role, one, two) in enumerate(TEAM):
        x = pad + (i % cols) * (cw + gap)
        y = pad + (i // cols) * (ch + gap)
        cards.append(f'''<g transform="translate({x},{y})">
<rect width="{cw}" height="{ch}" rx="14" fill="{p['card']}" stroke="{p['line']}"/>
<rect x="18" y="20" width="22" height="4" rx="2" fill="{ACCENT}"/>
<text x="18" y="50" fill="{p['ink']}" style="font-family:{SANS};font-size:19px;font-weight:700">{escape(role)}</text>
<text x="18" y="78" fill="{p['muted']}" style="font-family:{SANS};font-size:14px">{escape(one)}</text>
<text x="18" y="98" fill="{p['muted']}" style="font-family:{SANS};font-size:14px">{escape(two)}</text>
</g>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"
 aria-label="The 12 specialist lenses: {', '.join(t[0] for t in TEAM)}">
<rect width="{w}" height="{h}" rx="20" fill="{p['bg']}"/>
{"".join(cards)}
</svg>
'''


def main():
    out = os.path.join(ROOT, "assets")
    with open(os.path.join(out, "demo.svg"), "w", encoding="utf-8") as fh:
        fh.write(demo_svg())
    for mode in PALETTES:
        with open(os.path.join(out, f"team-{mode}.svg"), "w", encoding="utf-8") as fh:
            fh.write(team_svg(mode))
    print("wrote assets/demo.svg, assets/team-light.svg, assets/team-dark.svg")


if __name__ == "__main__":
    main()
