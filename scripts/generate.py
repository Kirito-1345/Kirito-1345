#!/usr/bin/env python3
"""Builds the profile README images, matching kirito-1345.github.io.

    pip install fonttools brotli
    python3 scripts/generate.py      -> writes assets/*.svg

The header is a fastfetch window: the braille cat from scripts/src/ascii.txt
becomes real dots, and a small subset of the Recursive font (Casual Mono) is
embedded so the header looks the same on every machine.
Edit INFO below to change the lines in the header.
"""
from base64 import b64encode
from html import escape
from io import BytesIO
from pathlib import Path

from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parent / "assets"
OUT.mkdir(exist_ok=True)

FLAVORS = {
    "dark": dict(  # Catppuccin Mocha
        base="#1e1e2e", mantle="#181825", crust="#11111b", s0="#313244", s1="#45475a",
        text="#cdd6f4", sub="#a6adc8", rosewater="#f5e0dc", pink="#f5c2e7", mauve="#cba6f7",
        red="#f38ba8", peach="#fab387", yellow="#f9e2af", green="#a6e3a1", sky="#89dceb",
        lavender="#b4befe", glow_a=("#cba6f7", .30), glow_b=("#89b4fa", .20),
    ),
    "light": dict(  # Catppuccin Latte, word colors deepened for contrast
        base="#eff1f5", mantle="#e6e9ef", crust="#dce0e8", s0="#ccd0da", s1="#bcc0cc",
        text="#4c4f69", sub="#5c5f77", rosewater="#dc8a78", pink="#c4479f", mauve="#8839ef",
        red="#d20f39", peach="#d2500a", yellow="#df8e1d", green="#358a24", sky="#0383b5",
        lavender="#5a6fe0", glow_a=("#8839ef", .16), glow_b=("#1e66f5", .12),
    ),
}

TITLE = ("kiri", "@", "neko")
INFO = [  # (key, key colour, value)
    ("about", "sky", "I build tools that keep your data on your machine."),
    ("now", "pink", "CivixX, a map of every place to learn in Leipzig"),
    ("stack", "lavender", "React, TypeScript, Rust with Tauri, Python"),
    ("crews", "peach", "Gerda Hilft, Neko Game Studios"),
    ("web", "mauve", "kirito-1345.github.io"),
    ("mail", "green", "juliusbruckner44@gmail.com"),
]
SQUARE_HEX = {"blue": "#89b4fa", "teal": "#94e2d5", "pink": "#f5c2e7",
              "mauve": "#cba6f7", "green": "#a6e3a1", "peach": "#fab387"}


def font_data_uri():
    """Casual Mono instance of Recursive, subset to the characters the header uses."""
    font = TTFont(ROOT / "src" / "recursive.woff2", lazy=False)
    font = instancer.instantiateVariableFont(font, {"MONO": 1, "CASL": 1, "slnt": 0, "CRSV": 0.5, "wght": (400, 800)})
    tmp = BytesIO()
    font.save(tmp)
    tmp.seek(0)
    font = TTFont(tmp)  # reload: subsetting an in-memory instance trips over lazy tables
    text = "".join(TITLE) + "".join(k + v for k, _, v in INFO) + "~fastfetchTerminal"
    opts = Options()
    opts.flavor = "woff2"
    opts.layout_features = ["kern", "liga", "calt"]
    sub = Subsetter(opts)
    sub.populate(text=text)
    sub.subset(font)
    buf = BytesIO()
    font.flavor = "woff2"
    font.save(buf)
    return "data:font/woff2;base64," + b64encode(buf.getvalue()).decode()


def braille_rows():
    """Returns dot rows [(y, [x, ...]), ...] from the fastfetch braille logo."""
    bits = [(0x01, 0, 0), (0x02, 0, 1), (0x04, 0, 2), (0x40, 0, 3),
            (0x08, 1, 0), (0x10, 1, 1), (0x20, 1, 2), (0x80, 1, 3)]
    dots = []
    for row, line in enumerate((ROOT / "src" / "ascii.txt").read_text(encoding="utf-8").splitlines()):
        for col, ch in enumerate(line.replace("$3", "")):
            if 0x2800 <= ord(ch) <= 0x28FF:
                v = ord(ch) - 0x2800
                dots += [(col * 2 + dx, row * 4 + dy) for bit, dx, dy in bits if v & bit]
    mx, my = min(x for x, _ in dots), min(y for _, y in dots)
    rows = {}
    for x, y in dots:
        rows.setdefault(y - my, []).append(x - mx)
    return sorted(rows.items())


def chevron(x, y, color):
    return (f'<path d="M{x} {y-6} l6 5.5 l-6 5.5" fill="none" stroke="{color}" stroke-width="2.4" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def header(t, font_uri, rows):
    W, H = 1200, 540
    tx, ty, tw, th = 40, 36, 1120, 468
    bx = tx + 44
    type_start, type_dur = 0.3, 0.45
    out_start = type_start + type_dur + 0.15
    done = out_start + 0.6

    S = 6.4  # dot pitch of the logo
    lx, ly = bx, 150
    logo = []
    for y, xs in rows:
        d = out_start + y * 0.012
        circles = "".join(f'<circle cx="{lx + x*S + S/2:.1f}" cy="{ly + y*S + S/2:.1f}" r="2.35"/>' for x in xs)
        logo.append(f'<g opacity="0">{circles}<animate attributeName="opacity" to="1" begin="{d:.2f}s" dur="0.2s" fill="freeze"/></g>')

    ix = 390
    info = []
    for i, (k, col, v) in enumerate(INFO):
        y = 284 + i * 30
        d = out_start + 0.1 + i * 0.07
        info.append(f'<g opacity="0"><text x="{ix}" y="{y}" font-size="18.5"><tspan fill="{t[col]}" font-weight="700">{k}</tspan>'
                    f'<tspan x="{ix + 78}" fill="{t["text"]}">{escape(v)}</tspan></text>'
                    f'<animate attributeName="opacity" to="1" begin="{d:.2f}s" dur="0.01s" fill="freeze"/></g>')

    sy = 284 + len(INFO) * 30 - 6
    swatches = "".join(f'<rect x="{ix + i*34}" y="{sy}" width="28" height="15" rx="3" fill="{t[c]}"/>'
                       for i, c in enumerate(["rosewater", "pink", "mauve", "red", "peach", "yellow", "green", "sky"]))
    ga, gb = t["glow_a"], t["glow_b"]
    label = "kiri@neko: I build tools that keep your data on your machine."
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{label}">
<title>{label}</title>
<defs>
  <style>
    @font-face {{ font-family: "RecCasual"; src: url({font_uri}) format("woff2"); font-weight: 400 800; }}
    text {{ font-family: "RecCasual", "Cascadia Code", Consolas, Menlo, monospace; }}
  </style>
  <radialGradient id="ga"><stop offset="0" stop-color="{ga[0]}" stop-opacity="{ga[1]}"/><stop offset="1" stop-color="{ga[0]}" stop-opacity="0"/></radialGradient>
  <radialGradient id="gb"><stop offset="0" stop-color="{gb[0]}" stop-opacity="{gb[1]}"/><stop offset="1" stop-color="{gb[0]}" stop-opacity="0"/></radialGradient>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="20"/></clipPath>
  <clipPath id="typed"><rect x="{bx + 36}" y="{ty + 58}" height="32" width="0"><animate attributeName="width" to="130" begin="{type_start}s" dur="{type_dur}s" fill="freeze"/></rect></clipPath>
  <filter id="sh" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="18" stdDeviation="22" flood-color="#11111b" flood-opacity="0.35"/></filter>
</defs>
<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="{t["base"]}"/>
  <ellipse cx="150" cy="60" rx="520" ry="360" fill="url(#ga)"/>
  <ellipse cx="1120" cy="200" rx="460" ry="340" fill="url(#gb)"/>

  <g filter="url(#sh)"><rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="14" fill="{t["mantle"]}" fill-opacity="0.86" stroke="{t["s1"]}" stroke-opacity="0.7"/></g>
  <path d="M{tx} {ty+14} a14 14 0 0 1 14 -14 h{tw-28} a14 14 0 0 1 14 14 v26 h-{tw} z" fill="{t["crust"]}" fill-opacity="0.75"/>
  <path d="M{tx} {ty+14} a14 14 0 0 1 14 -14 h106 v40 h-120 z" fill="{t["mantle"]}"/>
  <text x="{tx+20}" y="{ty+26}" font-size="14" fill="{t["sub"]}">Terminal</text>
  <g stroke="{t["sub"]}" stroke-width="1.4" fill="none">
    <path d="M{tx+tw-128} {ty+20} h11"/><rect x="{tx+tw-82}" y="{ty+14}" width="11" height="11"/>
    <path d="M{tx+tw-36} {ty+14} l11 11 M{tx+tw-25} {ty+14} l-11 11"/>
  </g>

  <text x="{bx}" y="{ty+82}" font-size="18.5" fill="{t["mauve"]}">~</text>
  {chevron(bx + 20, ty + 76, t["green"])}
  <text x="{bx + 38}" y="{ty+82}" font-size="18.5" fill="{t["text"]}" clip-path="url(#typed)">fastfetch</text>

  <g fill="{t["pink"]}">{"".join(logo)}</g>

  <g opacity="0">
    <text x="{ix - 4}" y="226" font-size="78" font-weight="800" letter-spacing="-1"><tspan fill="{t["pink"]}">{TITLE[0]}</tspan><tspan fill="{t["text"]}">{TITLE[1]}</tspan><tspan fill="{t["sky"]}">{TITLE[2]}</tspan></text>
    <path d="M{ix} 248 h{9*46}" stroke="{t["s1"]}" stroke-width="2.5" stroke-dasharray="28 18"/>
    <animate attributeName="opacity" to="1" begin="{out_start:.2f}s" dur="0.01s" fill="freeze"/>
  </g>
  {"".join(info)}
  <g opacity="0">{swatches}<animate attributeName="opacity" to="1" begin="{out_start + 0.55:.2f}s" dur="0.01s" fill="freeze"/></g>

  <g opacity="0">
    <text x="{bx}" y="{ty+th-32}" font-size="18.5" fill="{t["mauve"]}">~</text>
    {chevron(bx + 20, ty + th - 38, t["green"])}
    <rect x="{bx + 38}" y="{ty+th-50}" width="11" height="22" fill="{t["text"]}">
      <animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1.05s" begin="{done:.2f}s" repeatCount="indefinite"/>
    </rect>
    <animate attributeName="opacity" to="1" begin="{done:.2f}s" dur="0.01s" fill="freeze"/>
  </g>
</g>
</svg>
'''


def square(color):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 14 14">'
            f'<rect x="1" y="1" width="12" height="12" rx="3" fill="{color}"/></svg>\n')


if __name__ == "__main__":
    for old in OUT.glob("*.svg"):
        old.unlink()
    uri, rows = font_data_uri(), braille_rows()
    for name, t in FLAVORS.items():
        (OUT / f"header-{name}.svg").write_text(header(t, uri, rows), encoding="utf-8")
    for c, hexv in SQUARE_HEX.items():
        (OUT / f"sq-{c}.svg").write_text(square(hexv), encoding="utf-8")
    for f in sorted(OUT.glob("*.svg")):
        print(f"{f.name:22} {f.stat().st_size // 1024:>4} KB")
