#!/usr/bin/env python3
"""Draw the schematic-style SVGs used in README.md.

Each drawing is written twice, assets/<name>-dark.svg and assets/<name>-light.svg,
and README.md picks one with <picture> based on the GitHub theme.
Run: python3 scripts/draw.py
"""
import pathlib
from html import escape

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
W = 860
MONO = "'JetBrains Mono','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"

THEMES = {
    "dark": dict(line="#8b949e", faint="#30363d", text="#e6edf3", muted="#8b949e", accent="#f0883e"),
    "light": dict(line="#57606a", faint="#d0d7de", text="#1f2328", muted="#57606a", accent="#bc4c00"),
}


def svg(w, h, body, c, title):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">
<style>
text {{ font-family: {MONO}; fill: {c['text']}; }}
.m {{ fill: {c['muted']}; }}
.a {{ fill: {c['accent']}; }}
.ln {{ stroke: {c['line']}; fill: none; }}
.fn {{ stroke: {c['faint']}; fill: none; }}
.ac {{ stroke: {c['accent']}; fill: none; }}
</style>
{body}
</svg>
"""


def t(x, y, s, size=12, cls="", anchor="start", weight=400, spacing=0):
    extra = ""
    if cls:
        extra += f' class="{cls}"'
    if spacing:
        extra += f' letter-spacing="{spacing}"'
    return (
        f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
        f'text-anchor="{anchor}"{extra}>{escape(s)}</text>'
    )


# --- title block -----------------------------------------------------------

def title_block(c):
    h = 214
    fx, fy, fw, fh = 20, 22, W - 40, h - 44  # inner frame
    b = [f'<rect x="4" y="4" width="{W - 8}" height="{h - 8}" class="fn"/>']
    # zone markers around the frame, like a drawing sheet
    for i in range(8):
        x = fx + fw * (i + 0.5) / 8
        b.append(t(x, 17, str(i + 1), 9, "m", "middle"))
        b.append(t(x, h - 9, str(i + 1), 9, "m", "middle"))
        if i:
            xx = fx + fw * i / 8
            b.append(f'<line x1="{xx}" y1="4" x2="{xx}" y2="{fy}" class="fn"/>')
            b.append(f'<line x1="{xx}" y1="{fy + fh}" x2="{xx}" y2="{h - 4}" class="fn"/>')
    for i, z in enumerate("AB"):
        y = fy + fh * (i + 0.5) / 2
        b.append(t(12, y + 3, z, 9, "m", "middle"))
        b.append(t(W - 12, y + 3, z, 9, "m", "middle"))
    b.append(f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" class="ln" stroke-width="1.5"/>')

    # top row: name + drawing number
    split = fx + fw - 230
    row = fy + 92
    b.append(f'<line x1="{fx}" y1="{row}" x2="{fx + fw}" y2="{row}" class="ln"/>')
    b.append(f'<line x1="{split}" y1="{fy}" x2="{split}" y2="{row}" class="ln"/>')
    b.append(t(fx + 18, fy + 20, "TITLE", 9, "m", spacing=1))
    b.append(t(fx + 18, fy + 54, "RIVAN MUHAMMAD FIRDAUSA", 28, weight=700))
    b.append(t(fx + 18, fy + 77, "EMBEDDED ENGINEER", 13, "a", weight=600, spacing=3))
    b.append(t(split + 16, fy + 20, "DWG NO.", 9, "m", spacing=1))
    b.append(t(split + 16, fy + 48, "RMF-001", 20, weight=700))
    b.append(t(split + 16, fy + 74, "github.com/Rivanfirdausa123", 10, "m"))

    # bottom row: cells
    cells = [
        ("FOCUS", "MCU · RTOS · EMBEDDED LINUX", 250),
        ("CURRENTLY", "BAO ON VERDIN iMX8M PLUS", 230),
        ("EDUCATION", "PENS · COMPUTER ENG.", 190),
        ("SHEET", "1 OF 1", 0),
    ]
    x = fx
    for i, (label, value, w) in enumerate(cells):
        w = w or (fx + fw - x)
        if i:
            b.append(f'<line x1="{x}" y1="{row}" x2="{x}" y2="{fy + fh}" class="ln"/>')
        b.append(t(x + 14, row + 20, label, 9, "m", spacing=1))
        b.append(t(x + 14, row + 48, value, 12, weight=600))
        x += w
    return svg(W, h, "\n".join(b), c, "Rivan Muhammad Firdausa, embedded engineer")


# --- connector / net label section header ----------------------------------

def section(c, ref, name, note):
    h = 54
    y = 31
    b = []
    # connector body with two pins
    b.append(f'<rect x="2" y="{y - 14}" width="34" height="28" class="ln" stroke-width="1.5"/>')
    b.append(f'<circle cx="28" cy="{y - 6}" r="2.2" class="ln"/><circle cx="28" cy="{y + 6}" r="2.2" class="ln"/>')
    b.append(t(19, y - 18, ref, 9, "m", "middle"))
    b.append(f'<line x1="36" y1="{y}" x2="70" y2="{y}" class="ln" stroke-width="1.5"/>')
    # net label flag
    lw = 22 + len(name) * 10
    b.append(
        f'<path d="M70 {y} L82 {y - 13} H{82 + lw} V{y + 13} H82 Z" class="ac" stroke-width="1.5"/>'
    )
    b.append(t(82 + lw / 2, y + 5, name, 14, "a", "middle", 700, 2))
    x0 = 82 + lw
    nw = len(note) * 7.3
    b.append(f'<line x1="{x0}" y1="{y}" x2="{W - 24 - nw - 12}" y2="{y}" class="ln"/>')
    b.append(t(W - 24, y + 4, note, 11, "m", "end"))
    b.append(f'<circle cx="{W - 24 - nw - 12}" cy="{y}" r="3.2" fill="{c["line"]}"/>')
    return svg(W, h, "\n".join(b), c, name.title())


# --- IC pinout for the tool list ---------------------------------------------

def pinout(c):
    left = ["C", "C++", "STM32", "FREERTOS", "ZEPHYR", "EMBEDDED LINUX", "YOCTO"]
    right = ["BUILDROOT", "ARM", "QT / QML", "CAN", "CMAKE", "GIT", "BASH"]
    pitch = 28
    bx, bw = 300, 260
    by = 30
    bh = pitch * (len(left) + 1)
    h = by + bh + 70
    b = [f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" class="ln" stroke-width="1.8"/>']
    b.append(f'<path d="M{bx + bw / 2 - 14} {by} A14 14 0 0 0 {bx + bw / 2 + 14} {by}" class="ln" stroke-width="1.5"/>')
    b.append(f'<circle cx="{bx + 16}" cy="{by + 16}" r="3.5" fill="{c["line"]}"/>')
    b.append(t(bx + bw / 2, by + bh / 2 - 6, "U1", 12, "m", "middle"))
    b.append(t(bx + bw / 2, by + bh / 2 + 16, "RMF-01", 20, "", "middle", 700, 2))
    b.append(t(bx + bw / 2, by + bh / 2 + 36, "TOOLCHAIN", 10, "a", "middle", 600, 3))
    n = len(left)
    for i, name in enumerate(left):
        y = by + pitch * (i + 1)
        b.append(f'<line x1="{bx - 70}" y1="{y}" x2="{bx}" y2="{y}" class="ln" stroke-width="1.5"/>')
        b.append(t(bx - 8, y - 5, str(i + 1), 9, "m", "end"))
        b.append(t(bx - 80, y + 4, name, 12, "", "end", 600))
    for i, name in enumerate(right):
        y = by + pitch * (i + 1)
        b.append(f'<line x1="{bx + bw}" y1="{y}" x2="{bx + bw + 70}" y2="{y}" class="ln" stroke-width="1.5"/>')
        b.append(t(bx + bw + 8, y - 5, str(2 * n - i), 9, "m"))
        b.append(t(bx + bw + 80, y + 4, name, 12, "", "start", 600))
    ny = by + bh + 34
    b.append(t(40, ny, "NOTES:", 10, "m", spacing=1))
    b.append(t(40, ny + 18, "1. ALSO INTERESTED IN PCB DESIGN, ROBOTICS AND IOT.", 11, "m"))
    return svg(W, h, "\n".join(b), c, "Tools: " + ", ".join(left + right))


# --- block diagrams for the Bao repos ---------------------------------------

def box(x, y, w, h, title, sub="", cls="ln", c=None, size=13):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" class="{cls}" stroke-width="1.5"/>']
    cy = y + h / 2 + (-2 if sub else 5)
    out.append(t(x + w / 2, cy, title, size, "", "middle", 700))
    if sub:
        out.append(t(x + w / 2, cy + 17, sub, 10, "m", "middle"))
    return "\n".join(out)


def bao_workspace(c):
    w, h = 420, 250
    b = [
        box(20, 20, 180, 70, "LINUX", "guest VM"),
        box(220, 20, 180, 70, "FREERTOS", "guest VM"),
        f'<line x1="110" y1="90" x2="110" y2="118" class="ln"/><line x1="310" y1="90" x2="310" y2="118" class="ln"/>',
        box(20, 118, 380, 50, "BAO HYPERVISOR", "", "ac"),
        f'<line x1="210" y1="168" x2="210" y2="186" class="ln"/>',
        box(20, 186, 380, 50, "VERDIN iMX8M PLUS", "Toradex · Arm Cortex-A53"),
    ]
    return svg(w, h, "\n".join(b), c, "Linux and FreeRTOS guests on Bao on Verdin iMX8M Plus")


def bao_demos(c):
    w, h = 420, 250
    cfgs = [("BAREMETAL", ""), ("LINUX", "+ FREERTOS"), ("LINUX", "+ ZEPHYR"), ("TORIZON OS", "+ FREERTOS")]
    b = []
    for i, (a, s) in enumerate(cfgs):
        x = 20 + (i % 2) * 195
        y = 20 + (i // 2) * 78
        b.append(box(x, y, 185, 66, a, s, size=12))
    b.append(f'<line x1="210" y1="164" x2="210" y2="186" class="ln"/>')
    b.append(box(20, 186, 380, 50, "BAO HYPERVISOR", "", "ac"))
    return svg(w, h, "\n".join(b), c, "Four Bao demo configurations")


def main():
    OUT.mkdir(exist_ok=True)
    sections = {
        "sec-hypervisor": ("J1", "HYPERVISOR", "2 repos"),
        "sec-automotive": ("J2", "AUTOMOTIVE", "2 repos · Qt 6 · CAN"),
        "sec-tools": ("J3", "C / C++", "1 repo"),
        "sec-games": ("J4", "GAMES", "2 repos · SDL2"),
        "sec-stack": ("J5", "TOOLCHAIN", "what I work with"),
        "sec-contact": ("J6", "CONTACT", ""),
    }
    for theme, c in THEMES.items():
        files = {
            "title": title_block(c),
            "pinout": pinout(c),
            "bao-workspace": bao_workspace(c),
            "bao-demos": bao_demos(c),
        }
        for k, args in sections.items():
            files[k] = section(c, *args)
        for name, data in files.items():
            (OUT / f"{name}-{theme}.svg").write_text(data)
    print("written to", OUT)


if __name__ == "__main__":
    main()
