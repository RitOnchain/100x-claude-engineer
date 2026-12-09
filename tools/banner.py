#!/usr/bin/env python3
"""Render the README banners, social preview and plugin icon. Counts are read from the repo.

Usage: python3 tools/banner.py   (needs rsvg-convert, and the Lora, Inter and DejaVu Sans Mono fonts)
"""
import base64
import glob
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACCENT = "#D97757"
PALETTES = {
    "light": {"bg": "#F5F1E9", "ink": "#1F1E1D", "muted": "#5E5A53", "line": "#DDD6C8", "chip": "#FFFDF8"},
    "dark": {"bg": "#1F1E1D", "ink": "#F4F1EA", "muted": "#B8B2A7", "line": "#3A3835", "chip": "#2A2927"},
}


def counts():
    skills = len(glob.glob(os.path.join(ROOT, "skills", "*", "SKILL.md")))
    lenses = len(glob.glob(os.path.join(ROOT, "engine", "lenses", "*.md")))
    playbooks = len(glob.glob(os.path.join(ROOT, "engine", "playbooks", "*.md")))
    return skills, lenses, playbooks


def motif(x0, width, height, p):
    """A faint project tree that resolves into one highlighted path: the map finding the right files."""
    out = []
    rows = [(0, 0), (1, 1), (2, 1), (2, 2), (1, 3), (2, 4), (3, 5), (3, 6), (2, 7), (1, 8), (2, 9)]
    step = (height - 120) / len(rows)
    for i, (depth, _) in enumerate(rows):
        y = 70 + i * step
        x = x0 + depth * 34
        opacity = 0.10 + 0.55 * (i / len(rows))
        hot = i in (4, 5, 6)
        colour = ACCENT if hot else p["muted"]
        if depth:
            out.append(f'<path d="M{x - 26} {y - step + 10} V{y} H{x - 6}" stroke="{colour}" '
                       f'stroke-width="2" fill="none" opacity="{opacity:.2f}"/>')
        bar = 60 - depth * 10 + (i * 37) % 25
        out.append(f'<rect x="{x}" y="{y - 7}" width="14" height="14" rx="3" fill="{colour}" opacity="{opacity:.2f}"/>')
        out.append(f'<rect x="{x + 24}" y="{y - 4}" width="{bar}" height="8" rx="4" fill="{colour}" '
                   f'opacity="{opacity * (1.0 if hot else 0.7):.2f}"/>')
    return "\n".join(out)


def symbol_href():
    """The symbol the owner supplied (assets/claude-symbol.png), embedded so rsvg can render it."""
    path = os.path.join(ROOT, "assets", "claude-symbol.png")
    with open(path, "rb") as fh:
        return "data:image/png;base64," + base64.b64encode(fh.read()).decode()


def svg(mode, height):
    p = PALETTES[mode]
    tx = 330  # text column starts right of the symbol
    skills, lenses, playbooks = counts()
    w = 1280
    grid = "\n".join(f'<line x1="0" y1="{y}" x2="{w}" y2="{y}" stroke="{p["line"]}" stroke-width="1" opacity="0.6"/>'
                     for y in range(40, height, 40))
    chips = [f"{skills} skills", f"{lenses} specialist lenses", f"{playbooks} playbooks", "proof before done"]
    chip_svg, cx = [], tx
    chip_y = height - 130 if height > 400 else height - 118
    for text in chips:
        cw = 22 + len(text) * 10.6
        chip_svg.append(f'<rect x="{cx}" y="{chip_y}" width="{cw:.0f}" height="38" rx="19" fill="{p["chip"]}" '
                        f'stroke="{p["line"]}"/><text x="{cx + cw / 2:.0f}" y="{chip_y + 25}" text-anchor="middle" '
                        f'font-family="DejaVu Sans Mono" font-size="17" fill="{p["ink"]}">{text}</text>')
        cx += cw + 12
    title_y = 168 if height <= 400 else 250
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{height}" viewBox="0 0 {w} {height}">
<defs>
  <clipPath id="c"><rect width="{w}" height="{height}" rx="28"/></clipPath>
</defs>
<g clip-path="url(#c)">
<rect width="{w}" height="{height}" fill="{p['bg']}"/>
{grid}
<g transform="translate(0,{(height - 400) // 2})">{motif(1095, 160, 400, p)}</g>
<image href="{symbol_href()}" x="72" y="{(height - 210) // 2 - (12 if height <= 400 else 0)}" width="210" height="210"/>
<text x="{tx + 2}" y="{title_y - 78}" font-family="Inter" font-weight="600" font-size="17" letter-spacing="4" fill="{ACCENT}">CLAUDE CODE PLUGIN</text>
<text x="{tx - 2}" y="{title_y}" font-family="Lora" font-weight="600" font-size="72" fill="{p['ink']}">100x Claude Engineer</text>
<text x="{tx + 2}" y="{title_y + 48}" font-family="Inter" font-size="23" fill="{p['muted']}">One prompt. A senior team's plan, build and proof.</text>
{"".join(chip_svg)}
<text x="{w - 48}" y="{height - 34}" text-anchor="end" font-family="Inter" font-size="16" fill="{p['muted']}">by @RitOnchain · hft.md · quants.md</text>
</g>
<rect x="0.5" y="0.5" width="{w - 1}" height="{height - 1}" rx="28" fill="none" stroke="{p['line']}"/>
</svg>'''


def icon():
    p = PALETTES["dark"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
<rect width="512" height="512" rx="96" fill="{p['bg']}"/>
<text x="256" y="300" text-anchor="middle" font-family="Lora" font-weight="600" font-size="180" fill="{p['ink']}">100x</text>
<rect x="156" y="350" width="200" height="12" rx="6" fill="{ACCENT}"/>
</svg>'''


def render(svg_text, out_png, scale=2):
    svg_path = out_png[:-4] + ".svg"
    with open(svg_path, "w", encoding="utf-8") as fh:
        fh.write(svg_text)
    subprocess.run(["rsvg-convert", "-z", str(scale), "-o", out_png, svg_path], check=True)
    os.remove(svg_path)
    print("wrote", os.path.relpath(out_png, ROOT))


def main():
    assets = os.path.join(ROOT, "assets")
    os.makedirs(assets, exist_ok=True)
    render(svg("light", 400), os.path.join(assets, "banner-light.png"))
    render(svg("dark", 400), os.path.join(assets, "banner-dark.png"))
    render(svg("light", 640), os.path.join(assets, "social-preview.png"), scale=1)
    render(icon(), os.path.join(ROOT, ".claude-plugin", "icon.png"), scale=2)


if __name__ == "__main__":
    main()
