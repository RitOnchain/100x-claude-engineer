#!/usr/bin/env python3
"""Render the README banners, social preview and plugin icon.

Design: one engineer (the symbol) with a whole specialist team in orbit around it, a giant "100x",
and three short lines. Colours follow Claude's palette: slate, ivory, Claude orange, warm grey.
Usage: python3 tools/banner.py   (needs rsvg-convert and the Lora and Inter fonts)
"""
import base64
import math
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORANGE = "#D97757"
PALETTES = {
    "dark": {"bg": "#141413", "bg2": "#1F1E1D", "ink": "#F4F3EE", "muted": "#B1ADA1", "line": "#3A3835",
             "node": "#1F1E1D", "glow": 0.55},
    "light": {"bg": "#F4F3EE", "bg2": "#E8E6DC", "ink": "#141413", "muted": "#6B675F", "line": "#D6D1C4",
              "node": "#FFFDF8", "glow": 0.35},
}
TEAM = ["Architect", "Backend", "API", "Data", "Security", "Frontend",
        "Accessibility", "Performance", "Reliability", "QA", "DevOps", "Product"]


def symbol_href():
    """The symbol the owner supplied (assets/claude-symbol.png), embedded so the SVG is self-contained."""
    with open(os.path.join(ROOT, "assets", "claude-symbol.png"), "rb") as fh:
        return "data:image/png;base64," + base64.b64encode(fh.read()).decode()


def orbit(cx, cy, rx, ry, p):
    parts = [f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{p["line"]}" '
             f'stroke-width="1.5" stroke-dasharray="2 7"/>',
             f'<ellipse cx="{cx}" cy="{cy}" rx="{rx * 0.62:.0f}" ry="{ry * 0.62:.0f}" fill="none" '
             f'stroke="{p["line"]}" stroke-width="1"/>']
    for i, name in enumerate(TEAM):
        a = -math.pi / 2 + i * 2 * math.pi / len(TEAM)
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        hot = name in ("Security", "QA", "Architect")
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{ORANGE}" '
                     f'stroke-width="1" opacity="{0.55 if hot else 0.18}"/>')
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{ORANGE if hot else p["node"]}" '
                     f'stroke="{ORANGE}" stroke-width="2"/>')
        right = math.cos(a) > 0.2
        left = math.cos(a) < -0.2
        anchor = "start" if right else ("end" if left else "middle")
        dx = 14 if right else (-14 if left else 0)
        dy = 5 if (right or left) else (-16 if math.sin(a) < 0 else 26)
        parts.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anchor}" font-family="Inter" '
                     f'font-size="16" font-weight="700" fill="{p["ink"]}">{name}</text>')
    return "\n".join(parts)


def svg(mode, w, h):
    p = PALETTES[mode]
    compact = h <= 420  # README banner, same 1280x400 shape as the other repos
    cx, cy = (300, h / 2) if compact else (330, h / 2 + 6)
    rx, ry = (200, h * 0.355) if compact else (225, h * 0.36)
    sym = 140 if compact else 190
    big, sub = (190, 62) if compact else (230, 76)
    gap = 0.43 * big  # baseline of "Claude Engineer" below "100x"
    mx = (cx + rx + 110 + w - 40) / 2  # centre of the space right of the orbit
    b1 = h / 2 + 0.09 * big  # centres the two-line block vertically
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="1.2" fill="{p["line"]}"/>'
                   for x in range(20, w, 40) for y in range(20, h, 40))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs>
  <clipPath id="c"><rect width="{w}" height="{h}" rx="28"/></clipPath>
  <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="{ORANGE}" stop-opacity="{p['glow']}"/>
    <stop offset="0.45" stop-color="{ORANGE}" stop-opacity="{p['glow'] * 0.25:.3f}"/>
    <stop offset="1" stop-color="{ORANGE}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{p['bg']}"/><stop offset="1" stop-color="{p['bg2']}"/>
  </linearGradient>
</defs>
<g clip-path="url(#c)">
<rect width="{w}" height="{h}" fill="url(#bg)"/>
{dots}
<circle cx="{cx}" cy="{cy}" r="{ry * 1.25:.0f}" fill="url(#glow)"/>
{orbit(cx, cy, rx, ry, p)}
<image href="{symbol_href()}" x="{cx - sym / 2}" y="{cy - sym / 2}" width="{sym}" height="{sym}"/>
<text x="{mx}" y="{b1:.0f}" text-anchor="middle" font-family="Lora" font-weight="700" font-size="{big}" fill="{ORANGE}" letter-spacing="-4">100x</text>
<text x="{mx}" y="{b1 + gap:.0f}" text-anchor="middle" font-family="Lora" font-weight="600" font-size="{sub}" fill="{p['ink']}">Claude Engineer</text>
<text x="{w - 44}" y="{h - 30}" text-anchor="end" font-family="Inter" font-size="15" fill="{p['muted']}"><tspan font-family="DejaVu Sans" font-weight="700" fill="{p['ink']}">𝕏</tspan> @RitOnchain</text>
</g>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="28" fill="none" stroke="{p['line']}"/>
</svg>'''


def icon():
    p = PALETTES["dark"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
<rect width="512" height="512" rx="96" fill="{p['bg']}"/>
<text x="256" y="300" text-anchor="middle" font-family="Lora" font-weight="700" font-size="180" fill="{ORANGE}">100x</text>
</svg>'''


def render(svg_text, out_png, scale=2):
    svg_path = out_png[:-4] + ".tmp.svg"
    with open(svg_path, "w", encoding="utf-8") as fh:
        fh.write(svg_text)
    subprocess.run(["rsvg-convert", "-z", str(scale), "-o", out_png, svg_path], check=True)
    os.remove(svg_path)
    print("wrote", os.path.relpath(out_png, ROOT))


def main():
    assets = os.path.join(ROOT, "assets")
    render(svg("light", 1280, 400), os.path.join(assets, "banner-light.png"))
    render(svg("dark", 1280, 400), os.path.join(assets, "banner-dark.png"))
    render(svg("dark", 1280, 640), os.path.join(assets, "social-preview.png"), scale=1)
    render(icon(), os.path.join(ROOT, ".claude-plugin", "icon.png"), scale=2)


if __name__ == "__main__":
    main()
