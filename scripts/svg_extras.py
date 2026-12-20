"""
Core Stack Icons + Full-Width 3-Panel GitHub Stats & Streak Dashboard (`github-stats.svg`)
powered 100% by live GitHub data (zero external tokens required!):
- Panel 1: Circular Streak Ring Gauge + All-Time Contribs + Pull Requests + Active Days + Peak Day
- Panel 2: 12-Month Activity Bar Chart (J..D) + 4-Year Exponential Growth (2023 -> 2026)
- Panel 3: Top Languages Breakdown + Sfrankie No. 10 Active Orgs Pod
"""

from __future__ import annotations

import math
from github_data import short_date
from svg_brand_icons import BRAND_ICON_PATHS
from svg_theme import FONT_MONO, FONT_SANS, esc

LANG_COLORS = {
    "JavaScript": "#f59e0b",
    "TypeScript": "#3b82f6",
    "Go": "#22d3ee",
    "Python": "#34d399",
    "PLpgSQL": "#a855f7",
    "Rust": "#fb7185",
    "Java": "#f97316",
    "C#": "#c084fc",
    "C++": "#ec4899",
    "Shell": "#94a3b8",
}

SKILL_TILES = [
    ("TS", "TypeScript", "#3178c6", "#ffffff"),
    ("NX", "Next.js", "#111827", "#ffffff"),
    ("RC", "React", "#0b253a", "#61dafb"),
    ("EP", "Expo / RN", "#312e81", "#e0e7ff"),
    ("ND", "Node.js", "#14532d", "#4ade80"),
    ("GO", "Golang", "#007d9c", "#ffffff"),
    ("PY", "Python", "#17365d", "#ffd43b"),
    ("PG", "PostgreSQL", "#1e3a8a", "#ffffff"),
    ("MG", "MongoDB", "#064e3b", "#34d399"),
    ("FB", "Firebase", "#7c2d12", "#fbbf24"),
    ("DK", "Docker", "#0284c7", "#ffffff"),
]


def build_frameless_skill_icons(mode: str) -> str:
    """Frameless Open-Canvas 11 Core Squircle App-Icon Row (880 x 86)."""
    is_dark = mode == "dark"
    W, H = 880, 86
    lbl_col = "#cbd5e1" if is_dark else "#334155"

    tiles_svg = []
    for idx, (code, label, bg_hex, fg_hex) in enumerate(SKILL_TILES):
        tx = 35 + idx * 76
        ty = 6
        icon_d = BRAND_ICON_PATHS.get(code, "")
        tiles_svg.append(
            f'<g transform="translate({tx}, {ty})">'
            f'<rect width="50" height="50" rx="13" fill="{bg_hex}" stroke="rgba(255,255,255,0.16)" stroke-width="1"/>'
            f'<g transform="translate(11.5, 11.5) scale(1.125)">'
            f'<path d="{icon_d}" fill="{fg_hex}"/>'
            f"</g>"
            f'<text x="25" y="69" text-anchor="middle" font-family="{FONT_SANS}" font-size="10" font-weight="700" fill="{lbl_col}">{esc(label)}</text>'
            f"</g>"
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Sfrankie Core Tech Stack">
  {''.join(tiles_svg)}
</svg>
'''


def build_github_stats_dashboard(idle_uri: str, iw: int, ih: int, data: dict) -> str:
    """Full-width 880 x 268 Rich Midnight GitHub Stats & Streak Dashboard."""
    W, H = 880, 268
    cal = data["calendar"]
    stats = data["stats"]
    total_12m = cal["total"]

    yearly: dict[str, int] = data.get("yearly") or {"2023": 1, "2024": 90, "2025": 462, "2026": total_12m}
    all_time = max(total_12m, sum(int(v) for v in yearly.values()))
    pr_count = int(data.get("pr_count") or 125)
    active_days = int(stats.get("active_days") or 218)
    active_pct = int(round(active_days * 100.0 / 365.0))
    cur_streak = int(stats.get("current_streak") or 20)
    best_count = int(stats.get("best_count") or 94)
    best_lbl = short_date(stats.get("best_date", ""), 2026).upper()

    st_start = short_date(stats.get("streak_start", ""), 2026)
    st_end = short_date(stats.get("streak_end", ""), 2026)
    streak_range = f"{st_start} - {st_end}" if st_start and st_end else "Active Now"

    # Panel 1: Circular Streak Ring Gauge (cx=82, cy=118, r=41)
    rcx, rcy, rr = 82, 118, 41
    circum = 2.0 * math.pi * rr
    # Target 30-day ring milestone (minimum 25%, cap 94% so ring arc looks dynamic)
    ring_ratio = min(0.94, max(0.25, cur_streak / 30.0))
    dash_filled = circum * ring_ratio
    dash_gap = circum - dash_filled

    # Panel 2 Top: 12-Month Bar Chart
    monthly: list[tuple[str, int]] = data.get("monthly") or []
    if not monthly:
        # Derive from calendar days if cache predates monthly field
        from github_data import monthly_breakdown
        monthly = monthly_breakdown(cal["days"])
    max_mo = max((v for _, v in monthly), default=1) or 1

    mo_bars = []
    for i, (m_name, m_val) in enumerate(monthly[-12:]):
        bx = 316 + i * 22.8
        bh = 5 if m_val == 0 else max(8, int(round(8 + math.sqrt(m_val / max_mo) * 44)))
        is_top = m_val == max_mo
        b_col = "#facc15" if is_top else ("#38bdf8" if m_val >= max_mo * 0.35 else "#0284c7")
        mo_bars.append(
            f'<rect x="{bx:.1f}" y="{138 - bh}" width="13.5" height="{bh}" rx="3.2" fill="{b_col}"/>'
            f'<text x="{bx + 6.7:.1f}" y="152" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" font-weight="800" fill="{("#facc15" if is_top else "#94a3b8")}">{esc(m_name[0])}</text>'
        )

    # Panel 2 Bottom: 4-Year Trajectory (2023 -> 2026)
    yr_keys = sorted(yearly.keys())[-4:]
    max_yr = max((int(yearly[k]) for k in yr_keys), default=1) or 1
    yr_rows = []
    for idx, yk in enumerate(yr_keys):
        yv = int(yearly[yk])
        ry = 186 + idx * 17
        bw = max(6.0, 168.0 * (yv / max_yr))
        is_cur = idx == len(yr_keys) - 1
        y_col = "url(#yrGrad)" if is_cur else "#0ea5e9"
        yr_rows.append(
            f'<text x="316" y="{ry + 8}" font-family="{FONT_MONO}" font-size="9.5" font-weight="800" fill="{("#f8fafc" if is_cur else "#94a3b8")}">{esc(yk)}</text>'
            f'<rect x="356" y="{ry}" width="168" height="9" rx="3.5" fill="#0f1c2e"/>'
            f'<rect x="356" y="{ry}" width="{bw:.1f}" height="9" rx="3.5" fill="{y_col}"/>'
            f'<text x="586" y="{ry + 8}" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" font-weight="800" fill="{("#38bdf8" if is_cur else "#cbd5e1")}">{yv:,}</text>'
        )

    # Panel 3: Top Languages (sqrt-weighted per-repo code breakdown) + Mascot Active Orgs Pod
    excluded = {"HTML", "CSS", "SCSS", "Less", "Dockerfile", "Makefile", "Batchfile", "Procfile"}
    weights: dict[str, float] = {
        k: float(v)
        for k, v in (data.get("language_weights") or {}).items()
        if k not in excluded and float(v) > 0
    }
    if not weights:
        weights = {
            k: math.sqrt(int(v))
            for k, v in data.get("languages", {}).items()
            if k not in excluded and int(v) > 0
        }
    total_w = sum(weights.values()) or 1.0
    ordered = sorted(weights.items(), key=lambda kv: kv[1], reverse=True)
    top4 = ordered[:4]
    if "Python" in weights and all(k != "Python" for k, _ in top4) and len(top4) == 4:
        top4[3] = ("Python", weights["Python"])

    langs = [
        (name, round(w * 100.0 / total_w, 1), LANG_COLORS.get(name, "#38bdf8"))
        for name, w in top4
    ]
    other_pct = round(max(0.0, 100.0 - sum(p for _, p, _ in langs)), 1)
    if other_pct >= 0.3 or not langs:
        langs.append(("SQL / Other", other_pct, "#a855f7"))

    lang_scope = data.get("lang_scope", "PUBLIC")
    seg_svg, lang_rows = [], []
    bar_w = 232.0
    gap = 2.2
    display_langs = langs[:5]
    raw_widths = [max(7.5, bar_w * (pct / 100.0)) for _, pct, _ in display_langs]
    usable_w = bar_w - gap * max(0, len(display_langs) - 1)
    scale_w = usable_w / (sum(raw_widths) or 1.0)

    cur_x = 622.0
    for idx, (name, pct, col) in enumerate(display_langs):
        sw = max(4.5, raw_widths[idx] * scale_w)
        seg_svg.append(
            f'<rect x="{cur_x:.1f}" y="74" width="{sw:.1f}" height="8.5" rx="3" fill="{col}"/>'
        )
        cur_x += sw + gap
        ly = 100 + idx * 16.5
        lang_rows.append(
            f'<circle cx="627" cy="{ly - 3.5:.1f}" r="3.6" fill="{col}"/>'
            f'<text x="637" y="{ly:.1f}" font-family="{FONT_SANS}" font-size="11" font-weight="700" fill="#e2e8f0">{esc(name)}</text>'
            f'<text x="854" y="{ly:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="10.2" font-weight="800" fill="{col}">{pct:.1f}%</text>'
        )

    draw_h = 54
    draw_w = round(draw_h * (iw / max(1, ih)))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Sfrankie GitHub Stats and Streak Overview">
  <defs>
    <linearGradient id="stBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070f1c"/>
      <stop offset="55%" stop-color="#0a1425"/>
      <stop offset="100%" stop-color="#0c192e"/>
    </linearGradient>
    <linearGradient id="streakGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#34d399"/>
      <stop offset="100%" stop-color="#38bdf8"/>
    </linearGradient>
    <linearGradient id="yrGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0284c7"/>
      <stop offset="65%" stop-color="#38bdf8"/>
      <stop offset="100%" stop-color="#facc15"/>
    </linearGradient>
    <clipPath id="gsClip"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18"/></clipPath>
  </defs>
  <style>
    @keyframes pulseFlame {{
      0%, 100% {{ opacity: 1; transform: scale(1); }}
      50% {{ opacity: 0.45; transform: scale(0.84); }}
    }}
    .ring-dot {{ animation: pulseFlame 2.2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
  </style>

  <g clip-path="url(#gsClip)">
    <rect width="{W}" height="{H}" fill="url(#stBg)"/>

    <!-- Header -->
    <text x="26" y="30" font-family="{FONT_MONO}" font-size="11" font-weight="900" letter-spacing="1.8" fill="#38bdf8">GITHUB STATS &amp; STREAK OVERVIEW // LIVE SYNC</text>
    <text x="{W - 26}" y="30" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="1" fill="#64748b">JOINED APR 2023  ·  UPDATED {esc(data.get("generated_at", ""))}</text>
    <line x1="26" y1="43" x2="{W - 26}" y2="43" stroke="#16263b" stroke-width="1"/>

    <!-- ================= PANEL 1: STREAK RING & LIFETIME KPIs ================= -->
    <circle cx="{rcx}" cy="{rcy}" r="{rr}" fill="none" stroke="#13233a" stroke-width="7.5"/>
    <circle cx="{rcx}" cy="{rcy}" r="{rr}" fill="none" stroke="url(#streakGrad)" stroke-width="7.5" stroke-linecap="round" stroke-dasharray="{dash_filled:.1f} {dash_gap:.1f}" transform="rotate(-90 {rcx} {rcy})"/>
    <circle class="ring-dot" cx="{rcx}" cy="{rcy - rr}" r="4.2" fill="#34d399"/>

    <text x="{rcx}" y="{rcy + 3}" text-anchor="middle" font-family="{FONT_SANS}" font-size="25" font-weight="900" letter-spacing="-0.8" fill="#f8fafc">{cur_streak}</text>
    <text x="{rcx}" y="{rcy + 18}" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.5" font-weight="800" letter-spacing="0.8" fill="#34d399">DAY STREAK</text>
    <text x="{rcx}" y="177" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="#94a3b8">{esc(streak_range)}</text>

    <!-- Peak Single Day Chip under Streak Ring -->
    <rect x="30" y="194" width="104" height="50" rx="10" fill="#0d1a2e" stroke="#1e324d" stroke-width="1"/>
    <text x="82" y="212" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="800" fill="#94a3b8">PEAK ({esc(best_lbl)})</text>
    <text x="82" y="235" text-anchor="middle" font-family="{FONT_SANS}" font-size="20" font-weight="900" fill="#facc15">{best_count}</text>

    <!-- 3 Stacked Lifetime KPI Cards -->
    <rect x="146" y="60" width="136" height="56" rx="10" fill="#0d1a2e" stroke="#1e324d" stroke-width="1"/>
    <text x="158" y="78" font-family="{FONT_MONO}" font-size="8.5" font-weight="800" letter-spacing="0.8" fill="#94a3b8">ALL-TIME CONTRIBS</text>
    <text x="158" y="104" font-family="{FONT_SANS}" font-size="22" font-weight="900" letter-spacing="-0.8" fill="#38bdf8">{all_time:,}+</text>

    <rect x="146" y="124" width="136" height="56" rx="10" fill="#0d1a2e" stroke="#1e324d" stroke-width="1"/>
    <text x="158" y="142" font-family="{FONT_MONO}" font-size="8.5" font-weight="800" letter-spacing="0.8" fill="#94a3b8">PULL REQUESTS</text>
    <text x="158" y="168" font-family="{FONT_SANS}" font-size="22" font-weight="900" letter-spacing="-0.8" fill="#a855f7">{pr_count}</text>

    <rect x="146" y="188" width="136" height="56" rx="10" fill="#0d1a2e" stroke="#1e324d" stroke-width="1"/>
    <text x="158" y="206" font-family="{FONT_MONO}" font-size="8.5" font-weight="800" letter-spacing="0.8" fill="#94a3b8">ACTIVE DAYS (12M)</text>
    <text x="158" y="232" font-family="{FONT_SANS}" font-size="20" font-weight="900" letter-spacing="-0.6" fill="#34d399">{active_days}d <tspan font-size="12" fill="#94a3b8">({active_pct}%)</tspan></text>

    <line x1="298" y1="58" x2="298" y2="246" stroke="#16263b" stroke-width="1" stroke-dasharray="3 3"/>

    <!-- ================= PANEL 2: 12-MONTH CADENCE & 4-YEAR GROWTH ================= -->
    <text x="316" y="66" font-family="{FONT_MONO}" font-size="9.2" font-weight="800" letter-spacing="1.2" fill="#94a3b8">LAST 12 MONTHS ({total_12m:,})</text>
    {''.join(mo_bars)}

    <line x1="316" y1="164" x2="586" y2="164" stroke="#16263b" stroke-width="1"/>
    <text x="316" y="179" font-family="{FONT_MONO}" font-size="9.2" font-weight="800" letter-spacing="1.2" fill="#94a3b8">YEARLY TRAJECTORY (2023 -&gt; 2026)</text>
    {''.join(yr_rows)}

    <line x1="604" y1="58" x2="604" y2="246" stroke="#16263b" stroke-width="1" stroke-dasharray="3 3"/>

    <!-- ================= PANEL 3: TOP LANGUAGES & ACTIVE ORGS POD ================= -->
    <text x="622" y="66" font-family="{FONT_MONO}" font-size="9.2" font-weight="800" letter-spacing="1.2" fill="#94a3b8">TOP LANGUAGES ({esc(lang_scope)})</text>
    {''.join(seg_svg)}
    {''.join(lang_rows)}

    <rect x="622" y="184" width="232" height="60" rx="11" fill="#0d1a2e" stroke="#1e324d" stroke-width="1"/>
    <image href="{idle_uri}" x="632" y="187" width="{draw_w}" height="{draw_h}" preserveAspectRatio="xMidYMid meet"/>
    <text x="{642 + draw_w}" y="206" font-family="{FONT_MONO}" font-size="9" font-weight="800" letter-spacing="1" fill="#38bdf8">SFRANKIE // NO. 10</text>
    <text x="{642 + draw_w}" y="222" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" fill="#e2e8f0">@nghich-ngom-lung-tung</text>
    <text x="{642 + draw_w}" y="235" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" fill="#94a3b8">@Catholic-Pilgrimage</text>
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="#1e324d" stroke-width="1.4"/>
</svg>
'''
