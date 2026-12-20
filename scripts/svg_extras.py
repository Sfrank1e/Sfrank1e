"""
Multi-Texture High-Contrast Modules for Sfrank1e/Sfrank1e:
1. Left Bento Card (432 x 222): Rich Dark macOS `neofetch` Terminal + Chill Guy
2. Right Bento Card (432 x 222): Rich Dark Live GitHub Commits, Streak, 18-Week Wave & Language Split
3. Frameless Open-Canvas 24 Full-Color Squircle App-Icon Tech Grid (880 x 164, like skillicons.dev!)
"""

from __future__ import annotations

import math
from github_data import short_date
from svg_brand_icons import BRAND_ICON_PATHS
from svg_theme import FONT_MONO, FONT_SANS, esc

LANG_COLORS = {
    "JavaScript": "#f59e0b",
    "TypeScript": "#38bdf8",
    "Go": "#00add8",
    "Python": "#10b981",
    "CSS": "#a855f7",
    "HTML": "#f97316",
    "PLpgSQL": "#818cf8",
}

# 24 Full-Color Squircle App Tiles (2 rows x 12 icons): (code, short_label, tile_bg, icon_fill)
SKILL_TILES = [
    ("TS", "TypeScript", "#3178c6", "#ffffff"),
    ("NX", "Next.js", "#111827", "#ffffff"),
    ("RC", "React", "#0b253a", "#61dafb"),
    ("RN", "RNative", "#083344", "#22d3ee"),
    ("EP", "Expo", "#312e81", "#e0e7ff"),
    ("TW", "Tailwind", "#0c4a6e", "#38bdf8"),
    ("VT", "Vite", "#5b21b6", "#fde047"),
    ("CV", "Canvas2D", "#831843", "#f472b6"),
    ("ND", "Node.js", "#14532d", "#4ade80"),
    ("GO", "Golang", "#007d9c", "#ffffff"),
    ("EX", "Express", "#1e293b", "#f8fafc"),
    ("IO", "Socket.IO", "#0f172a", "#38bdf8"),
    ("AI", "Gemini", "#1e3a8a", "#93c5fd"),
    ("GQ", "GraphQL", "#701a75", "#f472b6"),
    ("PG", "Postgres", "#1e3a8a", "#ffffff"),
    ("MG", "MongoDB", "#064e3b", "#34d399"),
    ("SQ", "Sequelize", "#0369a1", "#bae6fd"),
    ("FB", "Firebase", "#7c2d12", "#fbbf24"),
    ("CL", "Cloudinary", "#312e81", "#a5b4fc"),
    ("DK", "Docker", "#0284c7", "#ffffff"),
    ("CI", "Actions", "#1d4ed8", "#ffffff"),
    ("VC", "Vercel", "#090d16", "#ffffff"),
    ("PO", "payOS", "#4c1d95", "#ddd6fe"),
    ("VM", "VIETMAP", "#9a3412", "#fed7aa"),
]


def build_bento_terminal(idle_uri: str, iw: int, ih: int, data: dict) -> str:
    """Compact 432 x 222 Rich Dark macOS Terminal (Left half of 2-column Bento)."""
    W, H = 432, 222
    cal = data["calendar"]
    stats = data["stats"]

    draw_h = 128
    draw_w = round(draw_h * (iw / max(1, ih)))

    rows = [
        ("ROLE", "Full-Stack Web & Mobile"),
        ("SCHOOL", "FPT Univ · SEP490 Thesis"),
        ("STACK", "TS · Next.js · Expo · Go"),
        ("DATA", "Postgres · Mongo · Docker"),
        ("ACTIVE", f"{stats['active_days']}d active · UTC+7"),
    ]
    row_svg = []
    ry = 92
    for k, v in rows:
        row_svg.append(
            f'<text x="148" y="{ry}" font-family="{FONT_MONO}" font-size="10.5" font-weight="800" fill="#38bdf8">{esc(k)}</text>'
            f'<text x="204" y="{ry}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="#64748b">:</text>'
            f'<text x="216" y="{ry}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" fill="#e2e8f0">{esc(v)}</text>'
        )
        ry += 20

    swatches = ["#38bdf8", "#2563eb", "#34d399", "#facc15", "#f59e0b", "#f472b6", "#a855f7", "#00add8"]
    swatch_svg = [
        f'<rect x="{148 + i * 24}" y="196" width="18" height="9" rx="2.5" fill="{col}"/>'
        for i, col in enumerate(swatches)
    ]

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Sfrankie OS Terminal">
  <defs>
    <clipPath id="btClip"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16"/></clipPath>
  </defs>
  <style>
    @keyframes blinkC {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
    @keyframes bobM {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-4px); }} }}
    .cur {{ animation: blinkC 1.05s steps(1) infinite; }}
    .masc {{ animation: bobM 3.2s ease-in-out infinite; }}
  </style>
  <g clip-path="url(#btClip)">
    <rect width="{W}" height="{H}" fill="#080f1a"/>
    <rect width="{W}" height="32" fill="#0d1728"/>
    <line x1="0" y1="32" x2="{W}" y2="32" stroke="#1e324d" stroke-width="1"/>
    <circle cx="18" cy="16" r="5" fill="#ff5f56"/>
    <circle cx="34" cy="16" r="5" fill="#ffbd2e"/>
    <circle cx="50" cy="16" r="5" fill="#27c93f"/>
    <text x="{W - 16}" y="20" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="#94a3b8">sfrankie@hcmc: ~ (zsh)</text>

    <!-- Left Mascot Pod -->
    <rect x="16" y="44" width="116" height="162" rx="12" fill="#0c1626" stroke="#16263b" stroke-width="1"/>
    <g transform="translate(74, 50)">
      <g class="masc">
        <image href="{idle_uri}" x="{-draw_w // 2}" y="0" width="{draw_w}" height="{draw_h}" preserveAspectRatio="xMidYMid meet"/>
      </g>
    </g>
    <text x="74" y="196" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" font-weight="800" letter-spacing="1" fill="#38bdf8">NO.10 · {cal["total"]:,}</text>

    <!-- Right Prompt -->
    <text x="148" y="58" font-family="{FONT_MONO}" font-size="11" font-weight="800" fill="#34d399">~$ neofetch</text>
    <rect class="cur" x="234" y="47" width="7" height="13" rx="1.5" fill="#38bdf8"/>
    <line x1="148" y1="70" x2="414" y2="70" stroke="#1e324d" stroke-width="1" stroke-dasharray="4 3"/>

    {''.join(row_svg)}
    {''.join(swatch_svg)}
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16" fill="none" stroke="#1e324d" stroke-width="1.3"/>
</svg>
'''


def build_bento_telemetry(data: dict) -> str:
    """Compact 432 x 222 Rich Dark Live GitHub Telemetry Card (Right half of 2-column Bento)."""
    W, H = 432, 222
    cal = data["calendar"]
    stats = data["stats"]
    contributions = cal["total"]
    days = cal["days"]

    # Real 18-week commit wave
    last_126 = days[-126:] if len(days) >= 126 else days
    week_sums = [sum(d["count"] for d in last_126[i : i + 7]) for i in range(0, len(last_126), 7)]
    week_sums = ([10] * 18 + week_sums)[-18:]
    max_wk = max(week_sums) or 1

    wave_svg = []
    for i, wsum in enumerate(week_sums):
        bh = max(6, int(round(7 + math.sqrt(wsum / max_wk) * 34)))
        bx = 22 + i * 11.2
        is_peak = wsum >= max_wk * 0.45
        col = "#facc15" if wsum == max_wk else ("#38bdf8" if is_peak else "#34d399")
        wave_svg.append(
            f'<rect x="{bx:.1f}" y="{146 - bh}" width="7.2" height="{bh}" rx="2.5" fill="{col}" fill-opacity="{0.95 if is_peak else 0.62}"/>'
        )

    # Real public language bar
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
        langs.append(("Other", round(other_pct, 1), "#a855f7"))

    seg_svg, leg_svg = [], []
    cur_x = 22.0
    lx = 22.0
    bar_w = 388.0
    for name, pct, col in langs[:4]:
        sw = max(8.0, bar_w * (pct / 100.0))
        seg_svg.append(
            f'<rect x="{cur_x:.1f}" y="170" width="{max(3.0, sw - 2.5):.1f}" height="9" rx="3" fill="{col}"/>'
        )
        cur_x += sw
        txt_lbl = f"{name} {pct:.0f}%"
        leg_svg.append(
            f'<circle cx="{lx + 4:.1f}" cy="196" r="3.8" fill="{col}"/>'
            f'<text x="{lx + 12:.1f}" y="200" font-family="{FONT_MONO}" font-size="9.2" font-weight="700" fill="#e2e8f0">{esc(txt_lbl)}</text>'
        )
        lx += 14 + len(txt_lbl) * 5.7 + 14

    best_lbl = short_date(stats["best_date"], 2026)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Sfrankie Live GitHub Telemetry">
  <defs>
    <clipPath id="bmClip"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16"/></clipPath>
  </defs>
  <g clip-path="url(#bmClip)">
    <rect width="{W}" height="{H}" fill="#0a1322"/>
    <text x="22" y="27" font-family="{FONT_MONO}" font-size="10" font-weight="900" letter-spacing="1.6" fill="#38bdf8">LIVE GITHUB TELEMETRY</text>
    <text x="{W - 22}" y="27" text-anchor="end" font-family="{FONT_MONO}" font-size="9.2" font-weight="700" fill="#64748b">AUTO-SYNC · {esc(data.get("generated_at", ""))}</text>
    <line x1="22" y1="38" x2="{W - 22}" y2="38" stroke="#16263b" stroke-width="1"/>

    <!-- 3 High-Impact Stat Columns -->
    <text x="22" y="56" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" fill="#94a3b8">12M COMMITS</text>
    <text x="22" y="84" font-family="{FONT_SANS}" font-size="28" font-weight="900" letter-spacing="-1" fill="#38bdf8">{contributions:,}</text>

    <line x1="150" y1="48" x2="150" y2="88" stroke="#16263b" stroke-width="1"/>
    <text x="166" y="56" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" fill="#94a3b8">ACTIVE STREAK</text>
    <text x="166" y="84" font-family="{FONT_SANS}" font-size="28" font-weight="900" letter-spacing="-1" fill="#34d399">{stats["current_streak"]}d</text>

    <line x1="282" y1="48" x2="282" y2="88" stroke="#16263b" stroke-width="1"/>
    <text x="298" y="56" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" fill="#94a3b8">PEAK ({esc(best_lbl.upper())})</text>
    <text x="298" y="84" font-family="{FONT_SANS}" font-size="28" font-weight="900" letter-spacing="-1" fill="#facc15">{stats["best_count"]}</text>

    <!-- 18-Week Real Commit Sparkline Equalizer + Right Label -->
    {''.join(wave_svg)}
    <text x="410" y="122" text-anchor="end" font-family="{FONT_MONO}" font-size="8.8" font-weight="800" fill="#94a3b8">LAST 18</text>
    <text x="410" y="135" text-anchor="end" font-family="{FONT_MONO}" font-size="8.8" font-weight="800" fill="#38bdf8">WEEKS</text>
    <text x="410" y="147" text-anchor="end" font-family="{FONT_MONO}" font-size="8.5" font-weight="700" fill="#64748b">LIVE</text>

    <!-- Segmented Multi-Color Language Bar -->
    {''.join(seg_svg)}
    {''.join(leg_svg)}
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16" fill="none" stroke="#1e324d" stroke-width="1.3"/>
</svg>
'''


def build_frameless_skill_icons(mode: str) -> str:
    """
    Frameless Open-Canvas 24 Full-Color Squircle App-Icon Grid (880 x 162, 2 rows x 12 icons).
    Transparent background so colorful saturated app tiles pop directly on GitHub Light/Dark!
    """
    is_dark = mode == "dark"
    W, H = 880, 162
    lbl_col = "#cbd5e1" if is_dark else "#334155"

    tiles_svg = []
    # 12 columns across 880px: tile=50x50, pitch=72px -> total span = 11*72 + 50 = 842px -> start x = 19
    for idx, (code, label, bg_hex, fg_hex) in enumerate(SKILL_TILES):
        col_i = idx % 12
        row_i = idx // 12
        tx = 19 + col_i * 72
        ty = 6 + row_i * 80
        icon_d = BRAND_ICON_PATHS.get(code, "")
        tiles_svg.append(
            f'<g transform="translate({tx}, {ty})">'
            f'<rect width="50" height="50" rx="13" fill="{bg_hex}" stroke="rgba(255,255,255,0.16)" stroke-width="1"/>'
            f'<g transform="translate(12, 12) scale(1.0833)">'
            f'<path d="{icon_d}" fill="{fg_hex}"/>'
            f"</g>"
            f'<text x="25" y="65" text-anchor="middle" font-family="{FONT_SANS}" font-size="10" font-weight="700" fill="{lbl_col}">{esc(label)}</text>'
            f"</g>"
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Sfrankie Full-Color Tech Stack Icons">
  {''.join(tiles_svg)}
</svg>
'''
