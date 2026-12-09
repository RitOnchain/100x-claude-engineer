#!/usr/bin/env python3
"""Render the README's animated demo (assets/demo.svg) and the team grid (assets/team-light.svg, team-dark.svg).

The demo replays example 1 (docs/examples/01-telegram-gtm-agent), condensed: every line is taken from that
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
    ("> /100x:build a Telegram agent that handles all my GTM", "p"),
    ("", "d"),
    ("● Map: new project · Size: large  →  phase 1: leads, outreach drafts, follow-ups, daily digest", "w"),
    ("● Seniors on it: product · security · backend · reliability · data · QA", "w"),
    ("● Decided before any code:", "a"),
    ("    the bot is public  →  only your chat can use it", "y"),
    ("    the webhook URL is public  →  verify Telegram's secret token", "y"),
    ("    Telegram re-sends updates  →  process each one exactly once", "y"),
    ("    the AI call can hang  →  20 s timeout, template fallback", "y"),
    ("● Review caught a real bug: a crash mid-update would silently lose the lead  →  fixed", "y"),
    ("", "d"),
    ("$ x100 check all", "p"),
    ("  C1 PASS  /lead saves the lead and replies with an outreach draft", "g"),
    ("  C2 PASS  wrong secret token gets 401 and changes nothing", "g"),
    ("  C3 PASS  strangers are ignored: nothing saved, nothing sent", "g"),
    ("  C4 PASS  a re-sent update creates the lead once", "g"),
    ("  C5 PASS  follow-ups show up on the day they are due", "g"),
    ("  C6 PASS  daily digest; long replies split under Telegram's limit", "g"),
    ("  C7 PASS  AI drafts time out safely and fall back to a template", "g"),
    ("  C9 PASS  a crash mid-update loses nothing", "g"),
    ("  C8 PASS  full test suite + lint", "g"),
    ("$ x100 check C3 --expect-fail      # planted bug: owner check removed", "p"),
    ("  C3 CAUGHT the planted bug", "a"),
    ("", "d"),
    ("✓ PROVEN · 9/9 checks · report: .100x/report.md", "G"),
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
 aria-label="Recorded run of /100x:build a Telegram agent that handles all my GTM: four risks handled before any code, a real bug caught in review, 9 of 9 checks pass, a planted bug is caught, PROVEN.">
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
<text x="{w / 2}" y="27" text-anchor="middle" fill="#8A847A" style="font-size:13px">claude · gtm-agent · recorded run, condensed</text>
<line x1="0" y1="40" x2="{w}" y2="40" stroke="#2E2C2A"/>
{"".join(rows)}
<rect class="cur" x="28" y="{cursor_y + line_h + 6}" width="9" height="16" fill="{ACCENT}"/>
</svg>
'''


# (role, what it never forgets, a real catch from the recorded runs in docs/examples or None)
TEAM = [
    ("Architect", "puts code where it belongs", None),
    ("Backend", "timeouts, retries, idempotent writes", "an AI call that could hang the bot"),
    ("API", "one error shape, cursor paging", None),
    ("Data", "constraints and safe migrations", "old leads stuck at a score of 0"),
    ("Security", "rate limits, no account leaks", "strangers talking to your public bot"),
    ("Frontend", "loading, empty and error states", None),
    ("Accessibility", "keyboard, contrast, labels", None),
    ("Performance", "measure first, kill N+1 queries", None),
    ("Reliability", "retries that never lose data", "a crash that silently lost leads"),
    ("QA", "tests that can actually fail", "2 planted bugs, both caught"),
    ("DevOps", "five-command setup, CI on PRs", None),
    ("Product", "the first five minutes first", "\u201call my GTM\u201d \u2192 a shippable phase 1"),
]

PALETTES = {
    "light": {"bg": "#F5F1E9", "card": "#FFFDF8", "ink": "#1F1E1D", "muted": "#5E5A53", "line": "#DDD6C8"},
    "dark": {"bg": "#1F1E1D", "card": "#2A2927", "ink": "#F4F1EA", "muted": "#B8B2A7", "line": "#3A3835"},
}


def team_svg(mode):
    p = PALETTES[mode]
    cols, cw, ch, gap, pad = 4, 290, 132, 16, 24
    rows = (len(TEAM) + cols - 1) // cols
    w = pad * 2 + cols * cw + (cols - 1) * gap
    h = pad * 2 + rows * ch + (rows - 1) * gap
    cards = []
    for i, (role, duty, catch) in enumerate(TEAM):
        x = pad + (i % cols) * (cw + gap)
        y = pad + (i // cols) * (ch + gap)
        border = ACCENT if catch else p["line"]
        tag = ""
        if catch:
            tag = (f'<rect x="{cw - 104}" y="16" width="88" height="22" rx="11" fill="{ACCENT}" opacity="0.15"/>'
                   f'<text x="{cw - 60}" y="31" text-anchor="middle" fill="{ACCENT}" '
                   f'style="font-family:{SANS};font-size:11px;font-weight:700;letter-spacing:1px">REAL CATCH</text>'
                   f'<text x="18" y="104" fill="{ACCENT}" style="font-family:{SANS};font-size:13.5px;font-weight:600">'
                   f'\u2713 {escape(catch)}</text>')
        cards.append(f'''<g transform="translate({x},{y})">
<rect width="{cw}" height="{ch}" rx="14" fill="{p['card']}" stroke="{border}" stroke-width="{1.5 if catch else 1}"/>
<rect x="18" y="22" width="22" height="4" rx="2" fill="{ACCENT}"/>
<text x="18" y="54" fill="{p['ink']}" style="font-family:{SANS};font-size:20px;font-weight:700">{escape(role)}</text>
<text x="18" y="80" fill="{p['muted']}" style="font-family:{SANS};font-size:14px">{escape(duty)}</text>
{tag}
</g>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"
 aria-label="Your 100x team: 12 specialists. Six show real catches from the recorded runs.">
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
