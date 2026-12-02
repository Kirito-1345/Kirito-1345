#!/usr/bin/env python3
"""Generates the profile SVGs (dark = Catppuccin Mocha, light = Catppuccin Latte).

Run:  python3 scripts/generate.py   -> writes into ./assets
Edit PROJECTS / STACK below and re-run to update the cards.
"""
from pathlib import Path
from html import escape
import textwrap

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

THEMES = {
    "dark": dict(  # Catppuccin Mocha
        base="#1e1e2e", mantle="#181825", crust="#11111b", s0="#313244", s1="#45475a",
        ov="#6c7086", text="#cdd6f4", sub="#a6adc8", mauve="#cba6f7", pink="#f5c2e7",
        blue="#89b4fa", sapph="#74c7ec", teal="#94e2d5", green="#a6e3a1", yellow="#f9e2af",
        peach="#fab387", red="#f38ba8", lav="#b4befe", blob=0.35,
    ),
    "light": dict(  # Catppuccin Latte
        base="#eff1f5", mantle="#e6e9ef", crust="#dce0e8", s0="#ccd0da", s1="#bcc0cc",
        ov="#8c8fa1", text="#4c4f69", sub="#6c6f85", mauve="#8839ef", pink="#ea76cb",
        blue="#1e66f5", sapph="#209fb5", teal="#179299", green="#40a02b", yellow="#df8e1d",
        peach="#fe640b", red="#d20f39", lav="#7287fd", blob=0.22,
    ),
}

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Inter, Arial, sans-serif"
MONO = "'JetBrains Mono', 'Cascadia Code', 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"


def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}">\n<title>{escape(label)}</title>\n{body}\n</svg>\n')


# ---------------------------------------------------------------- header
def header(t):
    W, H = 1200, 340
    lines = [  # (prompt-command, output, output colour key)
        ("whoami", "kirito  // dev, tinkerer, ricer", "text"),
        ("cat interests.txt", "local AI · maps · desktop apps · win11", "teal"),
        ("ls ~/projects", "CivixX  NotaPerfecta  local-ai-chat", "blue"),
        ("echo $MOOD", "=^.^=  shipping things", "pink"),
    ]
    tx, ty = 650, 40  # terminal window origin
    tw, th = 500, 262
    term = []
    t0 = 0.6
    for i, (cmd, out, col) in enumerate(lines):
        y = ty + 68 + i * 40
        cw = (len(cmd) + 4) * 8.6
        dur = max(0.35, len(cmd) * 0.055)
        term.append(
            f'<clipPath id="c{i}"><rect x="{tx+24}" y="{y-16}" height="22" width="0">'
            f'<animate attributeName="width" from="0" to="{cw:.0f}" begin="{t0:.2f}s" dur="{dur:.2f}s" fill="freeze"/>'
            f'</rect></clipPath>'
            f'<text x="{tx+24}" y="{y}" clip-path="url(#c{i})" class="mono" font-size="14.5">'
            f'<tspan fill="{t["mauve"]}">~</tspan> <tspan fill="{t["green"]}">❯</tspan> '
            f'<tspan fill="{t["text"]}">{escape(cmd)}</tspan></text>'
            f'<text x="{tx+24}" y="{y+19}" class="mono" font-size="13.5" fill="{t[col]}" opacity="0">{escape(out)}'
            f'<animate attributeName="opacity" from="0" to="1" begin="{t0+dur+0.15:.2f}s" dur="0.25s" fill="freeze"/></text>'
        )
        t0 += dur + 0.75
    cy = ty + 68 + len(lines) * 40
    term.append(
        f'<text x="{tx+24}" y="{cy}" class="mono" font-size="14.5" opacity="0">'
        f'<tspan fill="{t["mauve"]}">~</tspan> <tspan fill="{t["green"]}">❯</tspan>'
        f'<animate attributeName="opacity" from="0" to="1" begin="{t0:.2f}s" dur="0.1s" fill="freeze"/></text>'
        f'<rect x="{tx+58}" y="{cy-13}" width="9" height="17" fill="{t["text"]}" opacity="0">'
        f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.01;0.5;0.51" dur="1.05s" begin="{t0:.2f}s" repeatCount="indefinite"/></rect>'
    )

    body = f'''<defs>
  <linearGradient id="name" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{t["mauve"]}"/><stop offset="0.5" stop-color="{t["pink"]}"/><stop offset="1" stop-color="{t["blue"]}"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="-0.25 0;0.25 0;-0.25 0" dur="9s" repeatCount="indefinite"/>
  </linearGradient>
  <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="55"/></filter>
  <filter id="shadow" x="-10%" y="-10%" width="120%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="{t["crust"]}" flood-opacity="0.55"/></filter>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="{t["s1"]}" opacity="0.55"/></pattern>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="22"/></clipPath>
  <style>
    .mono {{ font-family: {MONO}; }}
    .sans {{ font-family: {SANS}; }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
  </style>
</defs>
<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="{t["base"]}"/>
  <rect width="{W}" height="{H}" fill="url(#dots)"/>
  <g filter="url(#blur)" opacity="{t["blob"]}">
    <circle cx="180" cy="80" r="150" fill="{t["mauve"]}"><animate attributeName="cx" values="180;300;180" dur="14s" repeatCount="indefinite"/></circle>
    <circle cx="520" cy="300" r="130" fill="{t["blue"]}"><animate attributeName="cy" values="300;220;300" dur="11s" repeatCount="indefinite"/></circle>
    <circle cx="1050" cy="60" r="140" fill="{t["pink"]}"><animate attributeName="cx" values="1050;930;1050" dur="16s" repeatCount="indefinite"/></circle>
    <circle cx="900" cy="330" r="110" fill="{t["teal"]}"/>
  </g>

  <!-- left: identity -->
  <g class="sans">
    <rect x="70" y="66" width="168" height="30" rx="15" fill="{t["s0"]}" opacity="0.85"/>
    <circle cx="90" cy="81" r="5" fill="{t["green"]}"><animate attributeName="opacity" values="1;0.35;1" dur="2.4s" repeatCount="indefinite"/></circle>
    <text x="104" y="86" class="mono" font-size="13" fill="{t["sub"]}">@Kirito-1345</text>
    <text x="66" y="178" font-size="92" font-weight="800" letter-spacing="-3" fill="url(#name)">Kirito</text>
    <text x="72" y="222" font-size="22" fill="{t["text"]}">Building apps, maps &amp; local-AI tools.</text>
    <text x="72" y="254" font-size="16" fill="{t["sub"]}">Student dev · React · TypeScript · Rust/Tauri · Python</text>
    <g transform="translate(72 278)">
      <rect width="10" height="10" rx="2" fill="{t["mauve"]}"/><rect x="16" width="10" height="10" rx="2" fill="{t["pink"]}"/>
      <rect x="32" width="10" height="10" rx="2" fill="{t["peach"]}"/><rect x="48" width="10" height="10" rx="2" fill="{t["yellow"]}"/>
      <rect x="64" width="10" height="10" rx="2" fill="{t["green"]}"/><rect x="80" width="10" height="10" rx="2" fill="{t["teal"]}"/>
      <rect x="96" width="10" height="10" rx="2" fill="{t["blue"]}"/><rect x="112" width="10" height="10" rx="2" fill="{t["lav"]}"/>
    </g>
  </g>

  <!-- right: terminal -->
  <g filter="url(#shadow)">
    <rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="14" fill="{t["mantle"]}" stroke="{t["s0"]}"/>
  </g>
  <path d="M{tx} {ty+14} a14 14 0 0 1 14 -14 h{tw-28} a14 14 0 0 1 14 14 v20 h-{tw} z" fill="{t["crust"]}"/>
  <circle cx="{tx+22}" cy="{ty+17}" r="6" fill="{t["red"]}"/>
  <circle cx="{tx+42}" cy="{ty+17}" r="6" fill="{t["yellow"]}"/>
  <circle cx="{tx+62}" cy="{ty+17}" r="6" fill="{t["green"]}"/>
  <text x="{tx+tw/2}" y="{ty+22}" text-anchor="middle" class="mono" font-size="12" fill="{t["ov"]}">kirito@neko: ~</text>
  {"".join(term)}
</g>'''
    return svg(W, H, body, "Kirito: building apps, maps and local-AI tools")


# ---------------------------------------------------------------- stack
STACK = [
    ("Frontend", "mauve", ["React", "TypeScript", "JavaScript", "Vite", "Tailwind CSS", "Leaflet", "HTML/CSS"]),
    ("Desktop & Runtime", "peach", ["Rust", "Tauri", "Bun", "Node.js", "Express", "Convex"]),
    ("Local AI", "teal", ["Python", "Ollama", "LM Studio", "Whisper", "Gradio", "MCP"]),
    ("Tinkering", "blue", ["Windows 11 ricing", "Windhawk", "YASB", "Android / Samsung", "Bash", "GitHub Actions"]),
]


def stack(t):
    W = 1200
    rowh, top = 58, 26
    H = top + len(STACK) * rowh + 10
    parts = []
    for r, (label, col, items) in enumerate(STACK):
        y = top + r * rowh
        parts.append(f'<rect x="24" y="{y}" width="4" height="34" rx="2" fill="{t[col]}"/>')
        parts.append(f'<text x="40" y="{y+22}" class="sans" font-size="15" font-weight="700" fill="{t["text"]}">{escape(label)}</text>')
        x = 230
        for j, it in enumerate(items):
            w = len(it) * 7.9 + 40
            parts.append(
                f'<g>'
                f'<rect x="{x}" y="{y}" width="{w:.0f}" height="34" rx="17" fill="{t["mantle"]}" stroke="{t["s0"]}"/>'
                f'<circle cx="{x+17}" cy="{y+17}" r="4.5" fill="{t[col]}"/>'
                f'<text x="{x+29}" y="{y+22}" class="mono" font-size="13" fill="{t["sub"]}">{escape(it)}</text></g>'
            )
            x += w + 10
    body = f'''<style>.mono {{ font-family: {MONO}; }} .sans {{ font-family: {SANS}; }}</style>
<rect width="{W}" height="{H}" rx="18" fill="{t["base"]}" stroke="{t["s0"]}"/>
{"".join(parts)}'''
    return svg(W, H, body, "Tech stack: " + ", ".join(i for _, _, its in STACK for i in its))


# ---------------------------------------------------------------- project cards
PROJECTS = [
    dict(slug="civixx", name="CivixX", repo="Kirito-1345/CivixX", col="blue", glyph="map",
         desc="Interactive map of schools, universities, libraries and daycares around Leipzig: search, filters, routing, favourites, shareable URL state. No tracking, no cookies.",
         tags=["React", "Leaflet", "OSRM"], lang=("JavaScript", "yellow")),
    dict(slug="notaperfecta", name="NotaPerfecta", repo="Gerda-Hilft/NotaPerfecta", col="mauve", glyph="ai",
         desc="Desktop app that proofreads Saxon school reports: rule-based form checks plus a local AI spell check via Ollama, with in-PDF highlights and corrected export.",
         tags=["Tauri", "Rust", "Ollama"], lang=("TypeScript", "blue")),
    dict(slug="local-ai-chat", name="local-ai-chat", repo="Kirito-1345/local-ai-chat", col="teal", glyph="chat",
         desc="Multimodal chat frontend for LM Studio: streaming replies, image uploads and local speech-to-text with Whisper. Runs fully on your own machine.",
         tags=["Gradio", "Whisper", "LM Studio"], lang=("Python", "sapph")),
    dict(slug="win11-config", name="win11-config", repo="Kirito-1345/win11-config", col="pink", glyph="win",
         desc="A glass-style Windows 11 rice in Catppuccin Mocha: Windhawk mods, YASB status bar, Fluent Flyout, fastfetch, cursors and wallpapers.",
         tags=["Catppuccin", "Windhawk", "YASB"], lang=("Config", "pink")),
    dict(slug="final-grade-hacked", name="Final Grade: Hacked", repo="Neko-Game-Studios/FinalGradeHacked", col="green", glyph="term",
         desc="Branching text adventure about a student trying to fix their grades, from studying to breaking into the school system, with a fake hacking terminal.",
         tags=["React", "Tailwind", "Game"], lang=("TypeScript", "blue")),
    dict(slug="kizuna", name="Kizuna", repo="Neko-Game-Studios/Kizuna", col="peach", glyph="agent",
         desc="Personal AI agent you can text: an interaction agent dispatches tasks to execution agents that use MCP integrations. Contributor at Neko Game Studios.",
         tags=["Agents", "MCP", "Bun"], lang=("TypeScript", "blue")),
]


def glyph(kind, x, y, c, t):
    """Tiny line icons, 28x28 box."""
    s = f'fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
    g = {
        "map": f'<path d="M{x+4} {y+7} l7 -3 l7 3 l7 -3 v17 l-7 3 l-7 -3 l-7 3 z M{x+11} {y+4} v17 M{x+18} {y+7} v17" {s}/>',
        "ai": f'<rect x="{x+6}" y="{y+6}" width="16" height="16" rx="3" {s}/><path d="M{x+11} {y+2} v4 M{x+17} {y+2} v4 M{x+11} {y+22} v4 M{x+17} {y+22} v4 M{x+2} {y+11} h4 M{x+2} {y+17} h4 M{x+22} {y+11} h4 M{x+22} {y+17} h4" {s}/><circle cx="{x+14}" cy="{y+14}" r="3" fill="{c}"/>',
        "chat": f'<path d="M{x+4} {y+6} h20 a2 2 0 0 1 2 2 v11 a2 2 0 0 1 -2 2 h-12 l-6 5 v-5 h-2 a2 2 0 0 1 -2 -2 v-11 a2 2 0 0 1 2 -2 z" {s}/><path d="M{x+9} {y+13} h0 M{x+14} {y+13} h0 M{x+19} {y+13} h0" stroke="{c}" stroke-width="3" stroke-linecap="round"/>',
        "win": f'<rect x="{x+4}" y="{y+4}" width="9" height="9" rx="1.5" {s}/><rect x="{x+16}" y="{y+4}" width="9" height="9" rx="1.5" {s}/><rect x="{x+4}" y="{y+16}" width="9" height="9" rx="1.5" {s}/><rect x="{x+16}" y="{y+16}" width="9" height="9" rx="1.5" {s}/>',
        "term": f'<rect x="{x+3}" y="{y+5}" width="22" height="18" rx="3" {s}/><path d="M{x+8} {y+11} l4 3 l-4 3 M{x+14} {y+18} h6" {s}/>',
        "agent": f'<circle cx="{x+14}" cy="{y+7}" r="3.5" {s}/><circle cx="{x+6}" cy="{y+21}" r="3.5" {s}/><circle cx="{x+22}" cy="{y+21}" r="3.5" {s}/><path d="M{x+12} {y+10} l-4 8 M{x+16} {y+10} l4 8 M{x+10} {y+21} h8" {s}/>',
    }
    return g[kind]


def card(p, t):
    W, H = 600, 230
    c = t[p["col"]]
    lines = textwrap.wrap(p["desc"], 64)[:3]
    desc = "".join(f'<tspan x="32" dy="{0 if i == 0 else 22}">{escape(l)}</tspan>' for i, l in enumerate(lines))
    chips, x = [], 32
    for tag in p["tags"]:
        w = len(tag) * 7.6 + 24
        chips.append(f'<rect x="{x}" y="182" width="{w:.0f}" height="26" rx="13" fill="{c}" fill-opacity="0.14" stroke="{c}" stroke-opacity="0.45"/>'
                     f'<text x="{x + w/2:.0f}" y="199.5" text-anchor="middle" class="mono" font-size="12.5" fill="{c}">{escape(tag)}</text>')
        x += w + 8
    lname, lcol = p["lang"]
    body = f'''<defs>
  <linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c}" stop-opacity="0.18"/><stop offset="0.55" stop-color="{c}" stop-opacity="0"/></linearGradient>
  <style>.mono {{ font-family: {MONO}; }} .sans {{ font-family: {SANS}; }}</style>
</defs>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="{t["mantle"]}" stroke="{t["s0"]}" stroke-width="1.5"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="url(#g)"/>
<rect x="32" y="1" width="64" height="4" rx="2" fill="{c}"/>
<rect x="32" y="30" width="44" height="44" rx="12" fill="{c}" fill-opacity="0.14"/>
{glyph(p["glyph"], 40, 38, c, t)}
<text x="92" y="52" class="sans" font-size="23" font-weight="700" fill="{t["text"]}">{escape(p["name"])}</text>
<text x="92" y="72" class="mono" font-size="12.5" fill="{t["ov"]}">{escape(p["repo"])}</text>
<path d="M{W-48} 46 l10 -10 M{W-46} 36 h8 v8" fill="none" stroke="{t["ov"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<text x="32" y="110" class="sans" font-size="15" fill="{t["sub"]}">{desc}</text>
{"".join(chips)}
<circle cx="{W-118}" cy="195" r="6" fill="{t[lcol]}"/>
<text x="{W-106}" y="200" class="sans" font-size="13.5" fill="{t["sub"]}">{escape(lname)}</text>'''
    return svg(W, H, body, f'{p["name"]}: {p["desc"]}')


# ---------------------------------------------------------------- section titles & footer
def title(text, sub, t, col):
    W, H = 1200, 70
    body = f'''<style>.mono {{ font-family: {MONO}; }} .sans {{ font-family: {SANS}; }}</style>
<text x="4" y="40" class="mono" font-size="20" fill="{t[col]}">❯</text>
<text x="30" y="40"><tspan class="sans" font-size="26" font-weight="800" fill="{t["text"]}">{escape(text)}</tspan><tspan class="mono" font-size="14" fill="{t["ov"]}" dx="16">{escape(sub)}</tspan></text>
<rect x="4" y="56" width="1192" height="2" rx="1" fill="{t["s0"]}"/>
<rect x="4" y="56" width="0" height="2" rx="1" fill="{t[col]}"><animate attributeName="width" from="0" to="140" begin="0.2s" dur="0.9s" fill="freeze"/></rect>'''
    return svg(W, H, body, text)


def footer(t):
    W, H = 1200, 120
    body = f'''<style>.mono {{ font-family: {MONO}; }}</style>
<path d="M0 50 C 200 10, 400 90, 600 50 S 1000 10, 1200 50 V120 H0 Z" fill="{t["mauve"]}" opacity="0.12">
  <animate attributeName="d" dur="10s" repeatCount="indefinite"
    values="M0 50 C 200 10, 400 90, 600 50 S 1000 10, 1200 50 V120 H0 Z;M0 50 C 200 90, 400 10, 600 50 S 1000 90, 1200 50 V120 H0 Z;M0 50 C 200 10, 400 90, 600 50 S 1000 10, 1200 50 V120 H0 Z"/>
</path>
<path d="M0 70 C 250 40, 450 100, 700 70 S 1050 40, 1200 70 V120 H0 Z" fill="{t["blue"]}" opacity="0.10"/>
<text x="600" y="100" text-anchor="middle" class="mono" font-size="15" fill="{t["sub"]}">=^.^=  thanks for stopping by</text>'''
    return svg(W, H, body, "Thanks for stopping by")


SECTIONS = [("projects", "Featured projects", "~/projects", "mauve"),
            ("stack", "Tech stack", "what I build with", "teal"),
            ("orgs", "Crews", "where I build with others", "peach"),
            ("activity", "Activity", "contribution graph, eaten by a snake", "green")]

for name, t in THEMES.items():
    (OUT / f"header-{name}.svg").write_text(header(t))
    (OUT / f"stack-{name}.svg").write_text(stack(t))
    (OUT / f"footer-{name}.svg").write_text(footer(t))
    for slug, text, sub, col in SECTIONS:
        (OUT / f"title-{slug}-{name}.svg").write_text(title(text, sub, t, col))
    for p in PROJECTS:
        (OUT / f"card-{p['slug']}-{name}.svg").write_text(card(p, t))
print("wrote", len(list(OUT.glob("*.svg"))), "SVGs to", OUT)
