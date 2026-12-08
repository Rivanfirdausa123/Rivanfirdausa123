#!/usr/bin/env python3
"""Build assets/header-dark.svg and assets/header-light.svg.

The name uses a subset of Space Grotesk Bold embedded as base64, so it looks
the same everywhere. The LEDs blink with SMIL: a quick sweep right, a quick
sweep back, then a slow sweep, and a short pause.
Run: python3 scripts/header.py path/to/space-grotesk-subset.woff2
"""
import base64
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONT = base64.b64encode(pathlib.Path(sys.argv[1]).read_bytes()).decode()

THEMES = {
    "dark": dict(text="#e6edf3", name="#3fb950", leds=("#3fb950", "#58a6ff")),
    "light": dict(text="#1f2328", name="#1a7f37", leds=("#1f9e45", "#1f7ae0")),
}

N = 7          # LEDs
GAP = 30       # spacing
T = 7.0        # cycle length, seconds
OFF = 0.15     # opacity when off


def flashes(i):
    """(start, duration) of every flash of LED i within one cycle."""
    out = []
    out.append((0.20 + i * 0.08, 0.20))                 # fast sweep right
    out.append((0.95 + (N - 1 - i) * 0.08, 0.20))       # fast sweep back
    out.append((2.30 + i * 0.55, 0.90))                 # slow sweep right
    return out


def keyframes(i, low, high):
    pts = [(0.0, low)]
    for start, dur in flashes(i):
        pts += [(start, low), (start + dur * 0.35, high), (start + dur, low)]
    pts.append((T, low))
    times = ";".join(f"{t / T:.4f}" for t, _ in pts)
    values = ";".join(f"{v:g}" for _, v in pts)
    return times, values


def svg(c):
    w, h = 640, 124
    leds = []
    x0 = w / 2 - GAP * (N - 1) / 2
    for i in range(N):
        col = c["leds"][i % 2]
        x = x0 + i * GAP
        kt, kv = keyframes(i, OFF, 1)
        gt, gv = keyframes(i, 0, 1)
        leds.append(
            f'<circle cx="{x:.1f}" cy="100" r="15" fill="{col}" filter="url(#blur)" opacity="0">'
            f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" keyTimes="{gt}" values="{gv}"/></circle>'
            f'<circle cx="{x:.1f}" cy="100" r="6" fill="{col}" opacity="{OFF}">'
            f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" keyTimes="{kt}" values="{kv}"/></circle>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Hi, I'm Rivan">
<defs>
<style>
@font-face {{ font-family: 'SG'; font-weight: 700; src: url(data:font/woff2;base64,{FONT}) format('woff2'); }}
.name {{ font-family: 'SG', 'Segoe UI', Helvetica, Arial, sans-serif; font-weight: 700; font-size: 52px; letter-spacing: -1px; }}
</style>
<filter id="blur" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="4.5"/></filter>
</defs>
<text x="{w / 2}" y="64" text-anchor="middle" class="name"><tspan fill="{c['text']}">Hi, I'm </tspan><tspan fill="{c['name']}">Rivan</tspan></text>
{''.join(leds)}
</svg>
"""


for theme, c in THEMES.items():
    (ROOT / "assets" / f"header-{theme}.svg").write_text(svg(c))
print("header written")
