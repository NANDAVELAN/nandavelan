"""Shared drawing kit: colours, embedded fonts and small SVG helpers. Standard library only."""

import base64
import colorsys
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

BG, STRIP, CARD, LINE, LINE2 = "#06080b", "#0b0e13", "#0c1118", "#1d2633", "#33415a"
INK, TEXT, MUTED = "#f2efe9", "#c3cad4", "#8b95a3"
COPPER, BLUE, GREEN, GOLD, RED = "#f4a97f", "#89aacc", "#2fb866", "#e0c96a", "#fb7185"


def b64(path):
    return base64.b64encode(path.read_bytes()).decode()


_FONTS = ROOT / "scripts" / "fonts"
# GitHub shows SVGs as images, which cannot load web fonts, so both fonts are embedded.
STYLE = (
    "<style>"
    f"@font-face{{font-family:S;src:url(data:font/woff2;base64,{b64(_FONTS / 'serif-italic.woff2')})}}"
    f"@font-face{{font-family:M;src:url(data:font/woff2;base64,{b64(_FONTS / 'mono.woff2')})}}"
    ".s{font-family:S,Georgia,serif;font-style:italic}.m{font-family:M,Consolas,monospace}"
    "@media (prefers-reduced-motion:reduce){.mv{display:none}}"
    "</style>"
)


def t(x, y, text, size=12, fill=TEXT, cls="m", anchor="start", extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" fill="{fill}"{a} {extra}>{escape(text)}</text>'


def wrap(text, width):
    lines, line = [], ""
    for word in text.split():
        if line and len(line) + 1 + len(word) > width:
            lines.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    return lines + [line]


def para(x, y, text, width_px, size=12, fill=MUTED, leading=1.5):
    """Wrapped monospace paragraph. JetBrains Mono is 0.6 em wide per character."""
    lines = wrap(text, int(width_px / (size * 0.6)))
    return "".join(t(x, round(y + i * size * leading, 1), ln, size, fill) for i, ln in enumerate(lines)), len(lines)


def tags(x, y, items, max_w, size=11):
    """Outlined labels that wrap. Returns (svg, height)."""
    out, cx, cy = [], x, y
    for item in items:
        w = round(len(item) * size * 0.6 + 14, 1)
        if cx + w > x + max_w:
            cx, cy = x, cy + 26
        out.append(f'<rect x="{cx}" y="{cy}" width="{w}" height="20" rx="4" fill="none" stroke="{LINE2}"/>')
        out.append(t(round(cx + 7, 1), cy + 14, item, size, TEXT))
        cx = round(cx + w + 6, 1)
    return "".join(out), cy + 20 - y


def packet(path_id, colour, dur, begin=0, r=3.5):
    """A glowing dot travelling along a path. Invisible until its animation begins."""
    return (
        f'<circle class="mv" r="{r}" fill="{colour}" opacity="0">'
        f'<set attributeName="opacity" to="1" begin="{begin}s"/>'
        f'<animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite"><mpath href="#{path_id}"/></animateMotion></circle>'
    )


def pulse(attr, values, dur, begin=0):
    return f'<animate attributeName="{attr}" values="{values}" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>'


def light(hex_colour):
    """Light-theme twin of a colour: neutrals flip dark and light, bright accents darken so they stay readable on white."""
    r, g, b = (int(hex_colour[i:i + 2], 16) / 255 for i in (1, 3, 5))
    h, lum, s = colorsys.rgb_to_hls(r, g, b)
    if s > .35 and lum > .45:
        lum = .32 if .1 < h < .2 else .40  # yellows look lighter than they are, so go darker
    else:
        lum = 1 - lum * .94
    return "#%02x%02x%02x" % tuple(round(v * 255) for v in colorsys.hls_to_rgb(h, lum, s))


def svg(name, w, h, body, label, bg=BG, radius=12, gap=0, side=9, border="#33415a", night=False):
    """Write a bordered card. `gap` and `side` add empty space around it, because README images cannot have margins."""
    ASSETS.mkdir(exist_ok=True)
    full_w, full_h = w + 2 * side, h + gap
    doc = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-side} 0 {full_w} {full_h}" width="{full_w}" height="{full_h}" role="img" aria-label="{escape(label, quote=True)}">'
        f'{STYLE}<clipPath id="card"><rect width="{w}" height="{h}" rx="{radius}"/></clipPath>'
        f'<g clip-path="url(#card)"><rect width="{w}" height="{h}" fill="{bg}"/>{body}</g>'
        f'<rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="{radius-.75}" fill="none" stroke="{border}" stroke-width="1.5"/></svg>\n'
    )
    (ASSETS / name).write_text(doc, encoding="utf-8", newline="\n")
    # Night scenes stay dark in light mode; every other card gets a light twin. The embedded fonts are base64, so no #hex inside them.
    if not night:
        twin = re.sub(r"#[0-9a-fA-F]{6}\b", lambda m: light(m.group(0)), doc)
        (ASSETS / name.replace(".svg", "-light.svg")).write_text(twin, encoding="utf-8", newline="\n")
