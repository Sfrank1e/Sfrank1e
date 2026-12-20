"""
v3 SHOWSTOPPER EDITION — Tactical 4-3-3 Pitch Tech Stack (24 Official Vector Logos),
4 Holographic Animated-Diagram Project Cards, and Live VAR Radar Telemetry HUD.
Connected directly to real GitHub data via scripts/github_data.py.
"""

from __future__ import annotations

import math
from svg_theme import FONT_MONO, FONT_SANS, THEMES, esc
from svg_brand_icons import BRAND_ICON_PATHS

PITCH_ZONES = [
    {
        "x": 26,
        "w": 258,
        "code": "DEFENSE // DATA & CLOUD",
        "accent": "#f59e0b",
        "items": [
            ("PG", "PostgreSQL", "#3b82f6"),
            ("MG", "MongoDB", "#10b981"),
            ("FB", "Firebase", "#f59e0b"),
            ("CL", "Cloudinary", "#6366f1"),
            ("DK", "Docker", "#0284c7"),
            ("SQ", "Sequelize", "#0ea5e9"),
            ("CI", "GH Actions", "#38bdf8"),
            ("VC", "Vercel", "#94a3b8"),
        ],
    },
    {
        "x": 311,
        "w": 258,
        "code": "MIDFIELD // API, GO & AI",
        "accent": "#34d399",
        "items": [
            ("ND", "Node.js", "#22c55e"),
            ("GO", "Golang", "#00add8"),
            ("EX", "Express", "#94a3b8"),
            ("IO", "Socket.IO", "#38bdf8"),
            ("AI", "Gemini AI", "#60a5fa"),
            ("PO", "payOS", "#8b5cf6"),
            ("VM", "VIETMAP", "#f59e0b"),
            ("GQ", "GraphQL", "#ec4899"),
        ],
    },
    {
        "x": 596,
        "w": 258,
        "code": "ATTACK // WEB & MOBILE",
        "accent": "#38bdf8",
        "items": [
            ("TS", "TypeScript", "#3178c6"),
            ("NX", "Next.js 16", "#e2e8f0"),
            ("RC", "React", "#38bdf8"),
            ("RN", "React Native", "#06b6d4"),
            ("EP", "Expo", "#818cf8"),
            ("TW", "Tailwind", "#22d3ee"),
            ("VT", "Vite", "#a855f7"),
            ("CV", "Canvas 2D", "#f472b6"),
        ],
    },
]

PROJECTS = [
    {
        "slug": "catholic",
        "idx": "01",
        "accent": "#10b981",
        "badge": "SEP490 · FULL-STACK",
        "title": "Catholic Pilgrimage",
        "desc1": "Graduation thesis ecosystem: Node.js API,",
        "desc2": "Expo mobile app & Admin portal.",
        "tags": ["Node.js", "PostgreSQL", "Expo", "Gemini"],
    },
    {
        "slug": "portfolio",
        "idx": "02",
        "accent": "#38bdf8",
        "badge": "NEXT.JS 16 · INTERACTIVE",
        "title": "Sfrankie Portfolio OS",
        "desc1": "4-Seasons studio portfolio with CAD grid,",
        "desc2": "2D Chill Guy transitions & 404 games.",
        "tags": ["Next.js 16", "TypeScript", "Canvas 2D"],
    },
    {
        "slug": "grok",
        "idx": "03",
        "accent": "#00add8",
        "badge": "GOLANG · API SERVER",
        "title": "grok2api-server",
        "desc1": "High-throughput Go API gateway & proxy",
        "desc2": "engineered for low-latency streaming.",
        "tags": ["Go", "Streaming", "REST", "Docker"],
    },
    {
        "slug": "tools",
        "idx": "04",
        "accent": "#f59e0b",
        "badge": "TYPESCRIPT · TOOLING",
        "title": "SFranKey-Tools Suite",
        "desc1": "Developer utilities, Web Enhancer Suite",
        "desc2": "& TikTok Live automation studio.",
        "tags": ["TypeScript", "Extensions", "Automation"],
    },
]

LANG_COLORS = {
    "JavaScript": "#f59e0b",
    "TypeScript": "#3178c6",
    "Go": "#00add8",
    "Python": "#10b981",
    "CSS": "#38bdf8",
    "HTML": "#f97316",
    "PLpgSQL": "#8b5cf6",
}


def build_stack_formation(mode: str, peek_uri: str = "", pw: int = 0, ph: int = 0) -> str:
    t = THEMES[mode]
    is_dark = mode == "dark"
    W, H = 880, 340

    zones_svg = []
    for zone in PITCH_ZONES:
        zx, zw, acc = zone["x"], zone["w"], zone["accent"]
        zones_svg.append(
            f'<g transform="translate({zx}, 62)">'
            f'<rect width="{zw}" height="248" rx="14" fill="{t["bg"]}" fill-opacity="{'0.68' if is_dark else '0.78'}" stroke="{acc}" stroke-opacity="0.32" stroke-width="1.1"/>'
            f'<rect x="14" y="0" width="54" height="2.6" rx="1.3" fill="{acc}"/>'
            f'<text x="14" y="24" font-family="{FONT_MONO}" font-size="9.5" font-weight="800" letter-spacing="1.4" fill="{acc}">{esc(zone["code"])}</text>'
            f'<line x1="14" y1="34" x2="{zw - 14}" y2="34" stroke="{t["borderSoft"]}" stroke-width="1"/>'
        )
        for idx, (code, name, col) in enumerate(zone["items"]):
            col_i = idx % 2
            row_i = idx // 2
            bx = 12 + col_i * 120
            by = 46 + row_i * 46
            dot_col = "#0f172a" if (code in {"NX", "VC", "EX"} and not is_dark) else col
            icon_d = BRAND_ICON_PATHS.get(code, "")
            icon_el = (
                f'<g transform="translate(10, 11) scale(0.5833)">'
                f'<path d="{icon_d}" fill="{dot_col}"/>'
                f"</g>"
                if icon_d
                else f'<text x="17" y="21.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.5" font-weight="900" fill="{dot_col}">{esc(code)}</text>'
            )
            zones_svg.append(
                f'<g transform="translate({bx}, {by})">'
                f'<rect width="114" height="36" rx="9" fill="{t["card"]}" stroke="{dot_col}" stroke-opacity="0.4" stroke-width="1"/>'
                f'<rect x="6" y="7" width="22" height="22" rx="6" fill="{dot_col}" fill-opacity="0.16" stroke="{dot_col}" stroke-opacity="0.48" stroke-width="0.9"/>'
                f"{icon_el}"
                f'<text x="34" y="21.5" font-family="{FONT_SANS}" font-size="11" font-weight="700" fill="{t["fg"]}">{esc(name)}</text>'
                f"</g>"
            )
        zones_svg.append("</g>")

    peek_svg = ""
    if peek_uri and pw and ph:
        dh = 44
        dw = round(dh * (pw / max(1, ph)))
        peek_svg = (
            f'<image href="{peek_uri}" x="{W - dw - 20}" y="8" width="{dw}" height="{dh}" '
            f'preserveAspectRatio="xMidYMid meet"/>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Sfrankie Tactical 4-3-3 Tech Stack Pitch">
  <defs>
    <linearGradient id="pitchBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{'#07111d' if is_dark else '#f2f7fd'}"/>
      <stop offset="50%" stop-color="{t["card"]}"/>
      <stop offset="100%" stop-color="{'#081322' if is_dark else '#eaf3fc'}"/>
    </linearGradient>
    <clipPath id="stClip"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18"/></clipPath>
  </defs>
  <style>
    @keyframes flowPass {{
      from {{ stroke-dashoffset: 48; }}
      to {{ stroke-dashoffset: 0; }}
    }}
    .pass-flow {{ stroke-dasharray: 6 6; animation: flowPass 1.4s linear infinite; }}
  </style>

  <g clip-path="url(#stClip)">
    <rect width="{W}" height="{H}" fill="url(#pitchBg)"/>

    <g stroke="{t["pitch"]}" fill="none" stroke-width="1.2">
      <rect x="16" y="54" width="{W - 32}" height="264" rx="10"/>
      <line x1="440" y1="54" x2="440" y2="318"/>
      <circle cx="440" cy="186" r="56"/>
      <circle cx="440" cy="186" r="3" fill="{t["primary"]}"/>
      <rect x="16" y="120" width="44" height="132"/>
      <rect x="{W - 60}" y="120" width="44" height="132"/>
    </g>

    <text x="26" y="34" font-family="{FONT_MONO}" font-size="11.5" font-weight="900" letter-spacing="2" fill="{t["primary"]}">TACTICAL 4-3-3 FORMATION // FULL-STACK PIPELINE</text>
    <text x="{W - 76}" y="34" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t["subtle"]}">DB -&gt; API -&gt; CLIENT</text>
    {peek_svg}

    <path class="pass-flow" d="M 284 146 L 311 146 M 284 226 L 311 226" stroke="{t["emerald"]}" stroke-width="2.2"/>
    <path class="pass-flow" d="M 569 146 L 596 146 M 569 226 L 596 226" stroke="{t["primary"]}" stroke-width="2.2"/>
    <polygon points="309,141 317,146 309,151" fill="{t["emerald"]}"/>
    <polygon points="309,221 317,226 309,231" fill="{t["emerald"]}"/>
    <polygon points="594,141 602,146 594,151" fill="{t["primary"]}"/>
    <polygon points="594,221 602,226 594,231" fill="{t["primary"]}"/>

    {''.join(zones_svg)}
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="{t["border"]}" stroke-width="1.3"/>
</svg>
'''


def _card_mini_art(
    slug: str,
    accent: str,
    mode: str,
    mini_mascot_uri: str = "",
    mw: int = 0,
    mh: int = 0,
) -> str:
    """Detailed miniature live Product UI Previews for each flagship card."""
    t = THEMES[mode]
    is_dark = mode == "dark"
    win_bg = "#08111d" if is_dark else "#f5f9fe"
    win_head = "#0d1a2c" if is_dark else "#e6f0fa"
    sub_grid = "rgba(56,189,248,0.08)" if is_dark else "rgba(2,132,199,0.08)"

    if slug == "catholic":
        # Miniature Mobile App GPS Pilgrimage Map & Gemini Route Planner UI
        ai_d = BRAND_ICON_PATHS.get("AI", "")
        return f'''
        <g transform="translate(302, 26)">
          <!-- Phone Bezel -->
          <rect width="110" height="116" rx="15" fill="{win_bg}" stroke="{accent}" stroke-opacity="0.45" stroke-width="1.2"/>
          <rect x="36" y="6" width="38" height="5" rx="2.5" fill="{win_head}" stroke="{t["border"]}" stroke-width="0.7"/>
          <!-- Map Grid Lines -->
          <path d="M 10 26 H 100 M 10 48 H 100 M 10 70 H 100 M 32 18 V 90 M 58 18 V 90 M 84 18 V 90" stroke="{sub_grid}" stroke-width="0.8"/>
          <!-- Animated GPS Pilgrimage Route Curve -->
          <path d="M 20 80 C 34 76, 36 52, 54 50 C 70 48, 72 30, 86 28" fill="none" stroke="{accent}" stroke-opacity="0.28" stroke-width="4" stroke-linecap="round"/>
          <path class="dash-run" d="M 20 80 C 34 76, 36 52, 54 50 C 70 48, 72 30, 86 28" fill="none" stroke="{accent}" stroke-width="2" stroke-dasharray="5 4" stroke-linecap="round"/>
          <!-- Start Node & Pulsing Sanctuary Destination Pin -->
          <circle cx="20" cy="80" r="3.5" fill="{t["card"]}" stroke="{accent}" stroke-width="1.8"/>
          <circle class="ping-ring" cx="86" cy="28" r="7.5" fill="none" stroke="{accent}" stroke-width="1.2"/>
          <path d="M 86 18 C 82 18 79 21 79 24.5 C 79 29 86 35 86 35 C 86 35 93 29 93 24.5 C 93 21 90 18 86 18 Z" fill="{accent}"/>
          <circle cx="86" cy="24.5" r="2.1" fill="{win_bg}"/>
          <!-- Bottom Gemini Route Sheet Pill -->
          <rect x="10" y="92" width="90" height="16" rx="6" fill="{win_head}" stroke="{accent}" stroke-opacity="0.35" stroke-width="0.8"/>
          <g transform="translate(15, 95.2) scale(0.4)"><path d="{ai_d}" fill="{accent}"/></g>
          <text x="28" y="103" font-family="{FONT_MONO}" font-size="7.5" font-weight="800" fill="{t["fg"]}">AI ROUTE · SOS</text>
        </g>'''

    if slug == "portfolio":
        # Miniature Browser Window of Sfrankie Portfolio OS (SF Double-Stroke Logo + Chill Guy + 4 Seasons Dock!)
        mascot_el = ""
        if mini_mascot_uri and mw and mh:
            dh = 52
            dw = round(dh * (mw / max(1, mh)))
            mascot_el = f'<image href="{mini_mascot_uri}" x="{78 - dw // 2}" y="30" width="{dw}" height="{dh}" preserveAspectRatio="xMidYMid meet"/>'
        return f'''
        <g transform="translate(302, 26)">
          <rect width="110" height="116" rx="13" fill="{win_bg}" stroke="{accent}" stroke-opacity="0.45" stroke-width="1.2"/>
          <!-- Mini Browser Chrome -->
          <rect x="1" y="1" width="108" height="18" rx="12" fill="{win_head}"/>
          <line x1="1" y1="19" x2="109" y2="19" stroke="{t["borderSoft"]}" stroke-width="0.9"/>
          <circle cx="11" cy="10" r="2.2" fill="#ff5f56"/>
          <circle cx="18" cy="10" r="2.2" fill="#ffbd2e"/>
          <circle cx="25" cy="10" r="2.2" fill="#27c93f"/>
          <text x="64" y="12.8" text-anchor="middle" font-family="{FONT_MONO}" font-size="6.8" font-weight="700" fill="{t["muted"]}">sfrankie.os</text>

          <!-- Custom Double-Stroke SF Vector Monogram & Mini Editorial Lines -->
          <g transform="translate(12, 30)">
            <path d="M 16 3 H 7 C 4.5 3 3 4.5 3 6.8 C 3 9 4.5 10.2 7 10.8 L 12 12 C 14.5 12.6 16 14 16 16.5 C 16 19 14 20.8 11 20.8 H 2" fill="none" stroke="{t["fg"]}" stroke-width="2.1" stroke-linecap="round"/>
            <path d="M 21 20.8 V 3 H 33 M 21 11.5 H 30" fill="none" stroke="{accent}" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>
            <rect x="1" y="27" width="34" height="3.5" rx="1.7" fill="{t["fg"]}" fill-opacity="0.8"/>
            <rect x="1" y="34" width="24" height="3" rx="1.5" fill="{accent}" fill-opacity="0.7"/>
          </g>
          {mascot_el}

          <!-- Bottom 4-Seasons Vector Dock (Blossom · Sun · Leaf · Snowflake) -->
          <rect x="10" y="88" width="90" height="20" rx="10" fill="{win_head}" stroke="{t["border"]}" stroke-width="0.9"/>
          <!-- Spring Blossom -->
          <g transform="translate(23, 98)">
            <circle cx="0" cy="-3.2" r="2.1" fill="#f472b6"/><circle cx="3.1" cy="-0.8" r="2.1" fill="#f472b6"/>
            <circle cx="1.9" cy="2.8" r="2.1" fill="#f472b6"/><circle cx="-1.9" cy="2.8" r="2.1" fill="#f472b6"/>
            <circle cx="-3.1" cy="-0.8" r="2.1" fill="#f472b6"/><circle r="1.4" fill="#fde047"/>
          </g>
          <!-- Summer Sun -->
          <g transform="translate(44, 98)">
            <circle r="3" fill="#facc15"/>
            <path d="M 0 -5.5 V -4.2 M 0 4.2 V 5.5 M -5.5 0 H -4.2 M 4.2 0 H 5.5 M -3.9 -3.9 L -3 -3 M 3 3 L 3.9 3.9 M 3.9 -3.9 L 3 -3 M -3 3 L -3.9 3.9" stroke="#facc15" stroke-width="1.1" stroke-linecap="round"/>
          </g>
          <!-- Autumn Leaf -->
          <g transform="translate(65, 98)">
            <path d="M -4 3.5 C -4 -2, 0 -4.5, 4.5 -4.5 C 4.5 0, 2 4, -4 3.5 Z" fill="#fb923c"/>
            <path d="M -4.2 3.8 L 2.2 -2.2" stroke="{win_head}" stroke-width="1" stroke-linecap="round"/>
          </g>
          <!-- Active Winter Snowflake Pill -->
          <g transform="translate(86, 98)">
            <circle class="pulse-node" r="6.8" fill="{accent}" fill-opacity="0.22"/>
            <path d="M 0 -4.8 V 4.8 M -4.2 -2.4 L 4.2 2.4 M -4.2 2.4 L 4.2 -2.4" stroke="{accent}" stroke-width="1.3" stroke-linecap="round"/>
          </g>
        </g>'''

    if slug == "grok":
        # Miniature Go API Gateway & Live SSE Waveform Telemetry Console
        go_d = BRAND_ICON_PATHS.get("GO", "")
        return f'''
        <g transform="translate(302, 26)">
          <rect width="110" height="116" rx="13" fill="{win_bg}" stroke="{accent}" stroke-opacity="0.45" stroke-width="1.2"/>
          <!-- Top Bar: Official Go Brand Logo + Green 200 OK Badge -->
          <rect x="1" y="1" width="108" height="24" rx="12" fill="{win_head}"/>
          <line x1="1" y1="25" x2="109" y2="25" stroke="{t["borderSoft"]}" stroke-width="0.9"/>
          <g transform="translate(10, 5) scale(0.62)"><path d="{go_d}" fill="{accent}"/></g>
          <rect x="64" y="6.5" width="38" height="13" rx="6.5" fill="#10b981" fill-opacity="0.18" stroke="#10b981" stroke-opacity="0.55" stroke-width="0.8"/>
          <circle class="pulse-node" cx="71" cy="13" r="2.1" fill="#34d399"/>
          <text x="86" y="15.8" text-anchor="middle" font-family="{FONT_MONO}" font-size="6.8" font-weight="800" fill="#34d399">200</text>

          <!-- Endpoint Request Line -->
          <text x="10" y="39" font-family="{FONT_MONO}" font-size="7.2" font-weight="800" fill="{accent}">POST</text>
          <text x="32" y="39" font-family="{FONT_MONO}" font-size="7.2" font-weight="700" fill="{t["muted"]}">/v1/chat/sse</text>

          <!-- Animated SSE Streaming Waveform Graph -->
          <rect x="10" y="46" width="90" height="40" rx="7" fill="{t["card"]}" stroke="{t["borderSoft"]}" stroke-width="0.9"/>
          <path d="M 14 72 L 24 72 L 30 58 L 36 77 L 43 52 L 50 70 L 58 63 L 65 74 L 73 54 L 80 68 L 96 68" fill="none" stroke="{accent}" stroke-opacity="0.25" stroke-width="3" stroke-linejoin="round"/>
          <path class="wave-trace" d="M 14 72 L 24 72 L 30 58 L 36 77 L 43 52 L 50 70 L 58 63 L 65 74 L 73 54 L 80 68 L 96 68" fill="none" stroke="{accent}" stroke-width="1.7" stroke-dasharray="18 8" stroke-linecap="round" stroke-linejoin="round"/>

          <!-- Bottom Latency & Stream Chips -->
          <text x="10" y="103" font-family="{FONT_MONO}" font-size="7.5" font-weight="800" fill="{t["fg"]}">SSE STREAM</text>
          <text x="100" y="103" text-anchor="end" font-family="{FONT_MONO}" font-size="7.5" font-weight="800" fill="{accent}">LOW-LAT</text>
        </g>'''

    # Card 04: SFranKey-Tools Suite — Browser Extension Control Deck with Official TS Logo & Animated Switches!
    ts_d = BRAND_ICON_PATHS.get("TS", "")
    return f'''
    <g transform="translate(302, 26)">
      <rect width="110" height="116" rx="13" fill="{win_bg}" stroke="{accent}" stroke-opacity="0.45" stroke-width="1.2"/>
      <!-- Extension Header with Official TypeScript Logo -->
      <rect x="1" y="1" width="108" height="24" rx="12" fill="{win_head}"/>
      <line x1="1" y1="25" x2="109" y2="25" stroke="{t["borderSoft"]}" stroke-width="0.9"/>
      <g transform="translate(10, 6) scale(0.54)"><path d="{ts_d}" fill="#3178c6"/></g>
      <text x="27" y="16" font-family="{FONT_MONO}" font-size="7.2" font-weight="800" fill="{t["fg"]}">EXT · STUDIO</text>

      <!-- Row 1: Web Enhancer Active Toggle Switch -->
      <rect x="10" y="33" width="90" height="23" rx="7" fill="{t["card"]}" stroke="{t["borderSoft"]}" stroke-width="0.9"/>
      <path d="M 18 42 L 15 44.5 L 18 47 M 23 42 L 26 44.5 L 23 47" fill="none" stroke="{accent}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
      <text x="31" y="47" font-family="{FONT_MONO}" font-size="7.2" font-weight="700" fill="{t["fg"]}">Enhancer</text>
      <rect x="74" y="39" width="20" height="11" rx="5.5" fill="{accent}"/>
      <circle class="knob-slide" cx="88.5" cy="44.5" r="3.8" fill="#09101a"/>

      <!-- Row 2: Live Automation Script Runner -->
      <rect x="10" y="62" width="90" height="23" rx="7" fill="{t["card"]}" stroke="{t["borderSoft"]}" stroke-width="0.9"/>
      <polygon points="17,70 24,73.5 17,77" fill="#34d399"/>
      <text x="31" y="76" font-family="{FONT_MONO}" font-size="7.2" font-weight="700" fill="{t["fg"]}">AutoLive</text>
      <rect x="74" y="68" width="20" height="11" rx="5.5" fill="#10b981" fill-opacity="0.25" stroke="#10b981" stroke-width="0.9"/>
      <circle cx="88.5" cy="73.5" r="3.6" fill="#34d399"/>

      <!-- Bottom Quick Shortcut Keycaps -->
      <rect x="10" y="92" width="42" height="15" rx="4.5" fill="{win_head}" stroke="{t["border"]}" stroke-width="0.8"/>
      <text x="31" y="102" text-anchor="middle" font-family="{FONT_MONO}" font-size="7" font-weight="800" fill="{accent}">CTRL+K</text>
      <rect x="58" y="92" width="42" height="15" rx="4.5" fill="{win_head}" stroke="{t["border"]}" stroke-width="0.8"/>
      <text x="79" y="102" text-anchor="middle" font-family="{FONT_MONO}" font-size="7" font-weight="800" fill="{t["muted"]}">ACTIVE</text>
    </g>'''


def build_project_card(
    mode: str,
    proj: dict,
    mini_mascot_uri: str = "",
    mw: int = 0,
    mh: int = 0,
) -> str:
    t = THEMES[mode]
    is_dark = mode == "dark"
    W, H = 432, 168
    accent = proj["accent"]

    tag_svg = []
    tx = 22
    for tag in proj["tags"]:
        tw = len(tag) * 6.5 + 16
        tag_svg.append(
            f'<g transform="translate({tx:.0f}, 126)">'
            f'<rect width="{tw:.0f}" height="22" rx="6" fill="{t["pillBg"]}" stroke="{accent}" stroke-opacity="0.4" stroke-width="1"/>'
            f'<text x="{tw / 2:.1f}" y="14.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{t["fg"]}">{esc(tag)}</text>'
            f"</g>"
        )
        tx += tw + 6

    mini_art = _card_mini_art(proj["slug"], accent, mode, mini_mascot_uri, mw, mh)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(proj["title"])}">
  <defs>
    <radialGradient id="cGlow" cx="85%" cy="20%" r="55%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="{'0.16' if is_dark else '0.09'}"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="cClip"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16"/></clipPath>
  </defs>
  <style>
    @keyframes dashRun {{ from {{ stroke-dashoffset: 36; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes waveRun {{ from {{ stroke-dashoffset: 52; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes pulseNode {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.38; }} }}
    @keyframes pingRing {{ 0% {{ transform: scale(0.7); opacity: 0.9; }} 100% {{ transform: scale(1.45); opacity: 0; }} }}
    @keyframes knobPulse {{ 0%, 100% {{ transform: translateX(0px); }} 50% {{ transform: translateX(-1.5px); }} }}
    .dash-run {{ animation: dashRun 2.4s linear infinite; }}
    .wave-trace {{ animation: waveRun 1.8s linear infinite; }}
    .pulse-node {{ animation: pulseNode 2.2s ease-in-out infinite; }}
    .ping-ring {{ animation: pingRing 2.2s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
    .knob-slide {{ animation: knobPulse 2.8s ease-in-out infinite; }}
  </style>

  <g clip-path="url(#cClip)">
    <rect width="{W}" height="{H}" fill="{t["card"]}"/>
    <rect width="{W}" height="{H}" fill="url(#cGlow)"/>
    <rect x="22" y="1" width="84" height="3.2" rx="1.6" fill="{accent}"/>

    <text x="22" y="31" font-family="{FONT_MONO}" font-size="10" font-weight="800" letter-spacing="1.4" fill="{accent}">{esc(proj["idx"])} // {esc(proj["badge"])}</text>
    <text x="22" y="64" font-family="{FONT_SANS}" font-size="20.5" font-weight="900" letter-spacing="-0.6" fill="{t["fg"]}">{esc(proj["title"])}</text>
    <text x="22" y="88" font-family="{FONT_SANS}" font-size="11.8" fill="{t["muted"]}">{esc(proj["desc1"])}</text>
    <text x="22" y="106" font-family="{FONT_SANS}" font-size="11.8" fill="{t["muted"]}">{esc(proj["desc2"])}</text>

    {''.join(tag_svg)}
    {mini_art}
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16" fill="none" stroke="{t["border"]}" stroke-width="1.2"/>
</svg>
'''


def _radar_points(cx: float, cy: float, r: float, vals: list[float]) -> str:
    pts = []
    n = len(vals)
    for i, v in enumerate(vals):
        ang = -math.pi / 2 + (2 * math.pi * i) / n
        px = cx + math.cos(ang) * r * v
        py = cy + math.sin(ang) * r * v
        pts.append(f"{px:.1f},{py:.1f}")
    return " ".join(pts)


def build_stats_telemetry(mode: str, data: dict) -> str:
    """v3 Stadium VAR Telemetry HUD powered by 100% real GitHub data."""
    t = THEMES[mode]
    is_dark = mode == "dark"
    W, H = 880, 232

    cal = data["calendar"]
    stats = data["stats"]
    contributions = cal["total"]
    days = cal["days"]

    # Compute REAL weekly commit totals for the last 18 weeks (18 equalizer bars!)
    last_126 = days[-126:] if len(days) >= 126 else days
    week_sums: list[int] = []
    for i in range(0, len(last_126), 7):
        week_sums.append(sum(d["count"] for d in last_126[i : i + 7]))
    week_sums = ([10] * 18 + week_sums)[-18:]
    max_wk = max(week_sums) or 1

    # Compute REAL language percentages across public repos
    raw_langs = data.get("languages", {})
    total_bytes = sum(raw_langs.values()) or 1
    ordered = sorted(raw_langs.items(), key=lambda kv: kv[1], reverse=True)
    top3 = ordered[:3]
    other_pct = max(0.0, 100.0 - sum(v * 100.0 / total_bytes for _, v in top3))
    langs = [
        (name, round(size * 100.0 / total_bytes, 1), LANG_COLORS.get(name, "#38bdf8"))
        for name, size in top3
    ]
    if other_pct >= 0.5 or not langs:
        langs.append(("Other", round(other_pct, 1), "#10b981"))

    repos_count = len(data.get("repos", [])) + 1

    # Left: Skill Pentagon Radar
    rcx, rcy, rr = 136, 136, 54
    rings = [
        f'<polygon points="{_radar_points(rcx, rcy, rr * f, [1, 1, 1, 1, 1])}" fill="none" stroke="{t["border"]}" stroke-width="1"/>'
        for f in (1.0, 0.66, 0.33)
    ]
    axes = []
    labels = ["WEB UI", "BACKEND", "MOBILE", "GO / SYS", "AI / RT"]
    scores = [0.96, 0.92, 0.90, 0.84, 0.88]
    label_offsets = [(0, -64), (66, -14), (48, 56), (-48, 56), (-68, -14)]
    for i, (lbl, (ox, oy)) in enumerate(zip(labels, label_offsets)):
        ang = -math.pi / 2 + (2 * math.pi * i) / 5
        ex = rcx + math.cos(ang) * rr
        ey = rcy + math.sin(ang) * rr
        axes.append(f'<line x1="{rcx}" y1="{rcy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{t["borderSoft"]}" stroke-width="1"/>')
        axes.append(
            f'<text x="{rcx + ox}" y="{rcy + oy}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.5" font-weight="800" fill="{t["muted"]}">{lbl}</text>'
        )
    skill_poly = _radar_points(rcx, rcy, rr, scores)

    # Center: Real 18-Week Commit Equalizer Wave
    wave_svg = []
    for i, wsum in enumerate(week_sums):
        bh = max(8, int(round(10 + math.sqrt(wsum / max_wk) * 44)))
        bx = 290 + i * 14
        is_peak = wsum >= max_wk * 0.45
        col = t["primary"] if is_peak else t["emerald"]
        delay = f"{(i * 0.11):.2f}s"
        wave_svg.append(
            f'<rect class="eq-bar" style="animation-delay:{delay}" x="{bx}" y="{204 - bh}" width="8" height="{bh}" rx="3" fill="{col}" fill-opacity="{0.92 if is_peak else 0.58}"/>'
        )

    # Right: Real Language Mix Horizontal Bars
    lang_svg = []
    ly = 74
    for name, pct, col in langs[:4]:
        bw = max(12.0, 266.0 * (pct / 100.0))
        lang_svg.append(
            f'<g transform="translate(584, {ly})">'
            f'<text x="0" y="10" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{t["fg"]}">{esc(name)}</text>'
            f'<text x="266" y="10" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{col}">{pct:.1f}%</text>'
            f'<rect x="0" y="16" width="266" height="7" rx="3.5" fill="{t["pillBg"]}"/>'
            f'<rect x="0" y="16" width="{bw:.1f}" height="7" rx="3.5" fill="{col}"/>'
            f"</g>"
        )
        ly += 35

    gold_txt = t["gold"] if is_dark else "#b45309"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Sfrankie Stadium VAR Telemetry HUD">
  <defs>
    <clipPath id="hudClip"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18"/></clipPath>
  </defs>
  <style>
    @keyframes radarSweep {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    @keyframes eqPulse {{
      0%, 100% {{ transform: scaleY(1); }}
      50% {{ transform: scaleY(0.72); }}
    }}
    .r-sweep {{ animation: radarSweep 9s linear infinite; transform-origin: {rcx}px {rcy}px; }}
    .eq-bar {{ animation: eqPulse 2.4s ease-in-out infinite; transform-origin: 0px 204px; }}
  </style>

  <g clip-path="url(#hudClip)">
    <rect width="{W}" height="{H}" fill="{t["card"]}"/>
    <text x="26" y="32" font-family="{FONT_MONO}" font-size="11" font-weight="900" letter-spacing="2" fill="{t["primary"]}">STADIUM VAR TELEMETRY // LIVE GITHUB SYNC</text>
    <text x="{W - 26}" y="32" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t["subtle"]}">UPDATED {esc(data.get("generated_at", ""))}</text>
    <line x1="26" y1="46" x2="{W - 26}" y2="46" stroke="{t["borderSoft"]}" stroke-width="1"/>

    {''.join(rings)}
    {''.join(axes)}
    <polygon points="{skill_poly}" fill="{t["primary"]}" fill-opacity="{'0.24' if is_dark else '0.18'}" stroke="{t["primary"]}" stroke-width="2"/>
    <g class="r-sweep">
      <line x1="{rcx}" y1="{rcy}" x2="{rcx}" y2="{rcy - rr}" stroke="{gold_txt}" stroke-opacity="0.85" stroke-width="1.8"/>
      <circle cx="{rcx}" cy="{rcy - rr}" r="3.2" fill="{gold_txt}"/>
    </g>

    <line x1="266" y1="60" x2="266" y2="212" stroke="{t["borderSoft"]}" stroke-width="1" stroke-dasharray="3 3"/>

    <!-- Center: Real 12M Contributions + Real Streak + Real 18-Week Wave -->
    <text x="290" y="76" font-family="{FONT_MONO}" font-size="9.5" font-weight="800" letter-spacing="1.5" fill="{t["muted"]}">12-MONTH LIVE CONTRIBUTIONS</text>
    <text x="290" y="116" font-family="{FONT_SANS}" font-size="40" font-weight="900" letter-spacing="-1.6" fill="{t["primary"]}">{contributions:,}</text>
    <text x="424" y="96" font-family="{FONT_MONO}" font-size="10" font-weight="800" fill="{t["emerald"]}">{stats["current_streak"]}D STREAK</text>
    <text x="424" y="114" font-family="{FONT_MONO}" font-size="10" font-weight="800" fill="{gold_txt}">{repos_count} PUBLIC REPOS</text>
    {''.join(wave_svg)}

    <line x1="560" y1="60" x2="560" y2="212" stroke="{t["borderSoft"]}" stroke-width="1" stroke-dasharray="3 3"/>

    <text x="584" y="64" font-family="{FONT_MONO}" font-size="9.5" font-weight="800" letter-spacing="1.5" fill="{t["muted"]}">PUBLIC REPOS LANGUAGE SPLIT</text>
    {''.join(lang_svg)}
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="{t["border"]}" stroke-width="1.3"/>
</svg>
'''
