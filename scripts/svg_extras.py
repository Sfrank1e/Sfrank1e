"""
v3 SHOWSTOPPER EDITION — Sfrankie OS `neofetch` macOS Terminal
and 3D Isometric Contribution Calendar Skyline powered by 100% REAL GitHub data!
"""

from __future__ import annotations

import math
from datetime import date
from svg_theme import FONT_MONO, THEMES, esc

MONTH_ABBR = ["", "JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]


def build_terminal_os(mode: str, idle_uri: str, iw: int, ih: int, data: dict) -> str:
    t = THEMES[mode]
    is_dark = mode == "dark"
    W, H = 880, 250
    chrome_bg = "#0c1420" if is_dark else "#e9f1fa"
    term_bg = "#070d16" if is_dark else "#fbfdff"

    cal = data["calendar"]
    stats = data["stats"]

    draw_h = 152
    draw_w = round(draw_h * (iw / max(1, ih)))

    rows = [
        ("ROLE", "Full-Stack Web & Mobile Engineer (Next.js 16 · Expo · Go)"),
        ("CAMPUS", "FPT University · SEP490 Graduation Thesis Architect"),
        ("ENGINE", "TypeScript · React · Node.js · PostgreSQL · MongoDB"),
        ("CLOUD", "Firebase · Cloudinary · Docker · Gemini AI · VIETMAP"),
        (
            "OUTPUT",
            f"{cal['total']:,} commits (12M) · {stats['current_streak']}d streak · {stats['active_days']} active days",
        ),
        ("STATUS", "Crafting kinetic UIs & scalable systems · Open to connect"),
    ]
    row_svg = []
    ry = 104
    for k, v in rows:
        row_svg.append(
            f'<g>'
            f'<text x="242" y="{ry}" font-family="{FONT_MONO}" font-size="11.5" font-weight="800" fill="{t["primary"]}">{esc(k)}</text>'
            f'<text x="308" y="{ry}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{t["subtle"]}">:</text>'
            f'<text x="322" y="{ry}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{t["fg"]}">{esc(v)}</text>'
            f"</g>"
        )
        ry += 20

    swatches = ["#38bdf8", "#2563eb", "#34d399", "#facc15", "#f59e0b", "#f472b6", "#a855f7", "#00add8"]
    swatch_svg = [
        f'<rect x="{242 + i * 26}" y="220" width="20" height="10" rx="3" fill="{col}"/>'
        for i, col in enumerate(swatches)
    ]

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Sfrankie OS Neofetch Terminal">
  <defs>
    <clipPath id="termClip"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16"/></clipPath>
  </defs>
  <style>
    @keyframes blinkBlock {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
    @keyframes floatTiny {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-4px); }} }}
    .t-cursor {{ animation: blinkBlock 1.05s steps(1) infinite; }}
    .t-mascot {{ animation: floatTiny 3.2s ease-in-out infinite; }}
  </style>

  <g clip-path="url(#termClip)">
    <rect width="{W}" height="{H}" fill="{term_bg}"/>
    <rect width="{W}" height="34" fill="{chrome_bg}"/>
    <line x1="0" y1="34" x2="{W}" y2="34" stroke="{t["border"]}" stroke-width="1"/>
    <circle cx="20" cy="17" r="5.5" fill="#ff5f56"/>
    <circle cx="38" cy="17" r="5.5" fill="#ffbd2e"/>
    <circle cx="56" cy="17" r="5.5" fill="#27c93f"/>
    <text x="{W // 2}" y="21" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{t["muted"]}">sfrankie@hcmc: ~/portfolio-os — zsh (neofetch)</text>
    <text x="{W - 18}" y="21" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="{t["primary"]}">UTC+7</text>

    <rect x="24" y="50" width="188" height="182" rx="12" fill="{t["card"]}" stroke="{t["borderSoft"]}" stroke-width="1"/>
    <g transform="translate(118, 58)">
      <g class="t-mascot">
        <image href="{idle_uri}" x="{-draw_w // 2}" y="0" width="{draw_w}" height="{draw_h}" preserveAspectRatio="xMidYMid meet"/>
      </g>
    </g>
    <text x="118" y="222" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="800" letter-spacing="1.4" fill="{t["primary"]}">CHILL GUY // NO. 10</text>

    <text x="242" y="64" font-family="{FONT_MONO}" font-size="12" font-weight="800" fill="{t["emerald"]}">sfrankie@portfolio-os</text>
    <text x="404" y="64" font-family="{FONT_MONO}" font-size="12" font-weight="700" fill="{t["muted"]}">~$ neofetch --matchday</text>
    <rect class="t-cursor" x="580" y="53" width="8" height="14" rx="1.5" fill="{t["primary"]}"/>
    <line x1="242" y1="78" x2="848" y2="78" stroke="{t["border"]}" stroke-width="1" stroke-dasharray="4 3"/>

    {''.join(row_svg)}
    {''.join(swatch_svg)}
    <text x="848" y="229" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{t["subtle"]}">LIVE GITHUB DATA · LIGHT/DARK</text>
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16" fill="none" stroke="{t["border"]}" stroke-width="1.2"/>
</svg>
'''


def _group_days_into_weeks(days: list[dict]) -> list[list[dict]]:
    """Group sorted GitHub contribution days into Sunday-aligned 7-day week columns."""
    if not days:
        return []
    first_dt = date.fromisoformat(days[0]["date"])
    first_sun = first_dt.toordinal() - ((first_dt.weekday() + 1) % 7)
    max_w = (date.fromisoformat(days[-1]["date"]).toordinal() - first_sun) // 7
    weeks: list[list[dict | None]] = [[None] * 7 for _ in range(max_w + 1)]
    for d in days:
        dt = date.fromisoformat(d["date"])
        off = dt.toordinal() - first_sun
        weeks[off // 7][off % 7] = d
    # Fill leading/trailing partial slots with 0-count placeholders
    cleaned: list[list[dict]] = []
    for w_idx, col in enumerate(weeks):
        out_col: list[dict] = []
        for d_idx, item in enumerate(col):
            if item is not None:
                out_col.append(item)
            else:
                dt = date.fromordinal(first_sun + w_idx * 7 + d_idx)
                out_col.append({"date": dt.isoformat(), "level": 0, "count": 0})
        cleaned.append(out_col)
    return cleaned


def build_isometric_skyline(mode: str, data: dict) -> str:
    """
    v3 3D Contribution Calendar Skyline extruded directly from Sfrank1e's
    REAL GitHub contribution calendar (38 most recent weeks, sqrt perceptual height,
    real month/day axes, and CAD pin on the real Peak Day!).
    """
    t = THEMES[mode]
    is_dark = mode == "dark"
    W, H = 880, 296

    cal = data["calendar"]
    stats = data["stats"]
    total_contributions = cal["total"]

    all_weeks = _group_days_into_weeks(cal["days"])
    recent = all_weeks[-38:]
    n_weeks = len(recent)

    flat_days = [d for col in recent for d in col]
    best_item = max(flat_days, key=lambda d: (d["count"], d["date"]))
    max_day_date = best_item["date"]
    max_day_count = max(1, best_item["count"])

    ux, uy = 16.4, -1.9
    vx, vy = 11.2, 8.0
    gap_scale = 0.85
    origin_x = 108.0
    origin_y = 178.0

    if is_dark:
        palettes = [
            ("#172436", "#101a29", "#0c1420"),  # level 0
            ("#0c4a6e", "#083552", "#06273d"),  # level 1
            ("#0284c7", "#0369a1", "#075985"),  # level 2
            ("#38bdf8", "#0ea5e9", "#0284c7"),  # level 3
            ("#7dd3fc", "#38bdf8", "#0ea5e9"),  # level 4
            ("#facc15", "#eab308", "#ca8a04"),  # peak tower!
        ]
        edge_col = "rgba(255,255,255,0.09)"
    else:
        palettes = [
            ("#e6eff8", "#d3e2f2", "#c3d6eb"),
            ("#bae6fd", "#7dd3fc", "#38bdf8"),
            ("#38bdf8", "#0ea5e9", "#0284c7"),
            ("#0284c7", "#0369a1", "#075985"),
            ("#1d4ed8", "#1e40af", "#1e3a8a"),
            ("#f59e0b", "#d97706", "#b45309"),
        ]
        edge_col = "rgba(15,23,42,0.08)"

    ht_x = gap_scale * (ux - vx) * 0.5
    ht_y = gap_scale * (uy - vy) * 0.5
    hr_x = gap_scale * (ux + vx) * 0.5
    hr_y = gap_scale * (uy + vy) * 0.5
    hb_x, hb_y = -ht_x, -ht_y
    hl_x, hl_y = -hr_x, -hr_y

    peak_xy: tuple[float, float] | None = None
    voxels: list[str] = []

    for w_idx in range(n_weeks - 1, -1, -1):
        col = recent[w_idx]
        for d_idx in range(7):
            item = col[d_idx]
            cnt = int(item["count"])
            is_best = item["date"] == max_day_date and cnt == max_day_count
            lvl = 5 if is_best else max(0, min(4, int(item.get("level", 0))))
            # Square-root perceptual scaling so 5-15 commit days stand out clearly next to a 94-commit peak!
            eh = 3.0 if cnt == 0 else (6.0 + math.sqrt(cnt / max_day_count) * 40.0)
            px = origin_x + w_idx * ux + d_idx * vx
            py = origin_y + w_idx * uy + d_idx * vy

            if is_best and peak_xy is None:
                peak_xy = (px, py - eh)

            tx, ty = px + ht_x, py + ht_y
            rx, ry = px + hr_x, py + hr_y
            bx, by = px + hb_x, py + hb_y
            lx, ly = px + hl_x, py + hl_y

            top_c, left_c, right_c = palettes[lvl]
            p_left = f"{lx:.1f},{ly - eh:.1f} {bx:.1f},{by - eh:.1f} {bx:.1f},{by:.1f} {lx:.1f},{ly:.1f}"
            p_right = f"{bx:.1f},{by - eh:.1f} {rx:.1f},{ry - eh:.1f} {rx:.1f},{ry:.1f} {bx:.1f},{by:.1f}"
            p_top = f"{tx:.1f},{ty - eh:.1f} {rx:.1f},{ry - eh:.1f} {bx:.1f},{by - eh:.1f} {lx:.1f},{ly - eh:.1f}"

            voxels.append(
                f'<polygon points="{p_left}" fill="{left_c}"/>'
                f'<polygon points="{p_right}" fill="{right_c}"/>'
                f'<polygon points="{p_top}" fill="{top_c}" stroke="{edge_col}" stroke-width="0.5"/>'
            )

    # Real Month Axis Labels & Ticks along front edge (d = 6)
    month_svg: list[str] = []
    seen_months: set[tuple[int, int]] = set()
    last_label_x = -100.0
    for w_idx, col in enumerate(recent):
        # Find if a 1st-of-month falls inside this week (or first week)
        first_of_m = next((d for d in col if d["date"].endswith("-01")), col[0] if w_idx == 0 else None)
        if not first_of_m:
            continue
        parts = first_of_m["date"].split("-")
        yr, mo = int(parts[0]), int(parts[1])
        if (yr, mo) in seen_months:
            continue
        seen_months.add((yr, mo))
        mx = origin_x + w_idx * ux + 6.4 * vx
        my = origin_y + w_idx * uy + 6.4 * vy
        if mx - last_label_x < 42:
            continue
        last_label_x = mx
        month_svg.append(
            f'<line x1="{mx:.1f}" y1="{my + 3:.1f}" x2="{mx:.1f}" y2="{my + 12:.1f}" stroke="{t["primary"]}" stroke-opacity="0.55" stroke-width="1"/>'
            f'<text x="{mx:.1f}" y="{my + 23:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="800" letter-spacing="0.8" fill="{t["muted"]}">{MONTH_ABBR[mo]}</text>'
        )

    day_svg: list[str] = []
    for d_idx, lbl in ((1, "MON"), (3, "WED"), (5, "FRI"), (6, "SUN")):
        dx_p = origin_x + d_idx * vx - 18.0
        dy_p = origin_y + d_idx * vy + 3.0
        day_svg.append(
            f'<line x1="{dx_p + 4:.1f}" y1="{dy_p - 2:.1f}" x2="{dx_p + 12:.1f}" y2="{dy_p - 2:.1f}" stroke="{t["primary"]}" stroke-opacity="0.45" stroke-width="1"/>'
            f'<text x="{dx_p:.1f}" y="{dy_p + 1:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.8" font-weight="800" fill="{t["subtle"]}">{lbl}</text>'
        )

    peak_svg = ""
    if peak_xy:
        pkx, pky = peak_xy
        pp = max_day_date.split("-")
        pk_date_lbl = f"{MONTH_ABBR[int(pp[1])]} {int(pp[2])}" if len(pp) == 3 else max_day_date
        label_x = min(684.0, max(190.0, pkx - 78.0))
        label_y = 60.0
        peak_col = t["gold"] if is_dark else "#b45309"
        peak_svg = (
            f'<circle cx="{pkx:.1f}" cy="{pky - 2:.1f}" r="3.4" fill="{peak_col}"/>'
            f'<polyline points="{pkx:.1f},{pky - 5:.1f} {pkx:.1f},{label_y + 11:.1f} {label_x + 164:.1f},{label_y + 11:.1f}" '
            f'fill="none" stroke="{peak_col}" stroke-width="1.2" stroke-dasharray="3 2"/>'
            f'<rect x="{label_x:.1f}" y="{label_y:.1f}" width="164" height="22" rx="6" fill="{t["pillBg"]}" stroke="{peak_col}" stroke-width="1.1"/>'
            f'<text x="{label_x + 82:.1f}" y="{label_y + 14.5:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.2" font-weight="800" fill="{peak_col}">PEAK · {esc(pk_date_lbl)} ({max_day_count})</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Sfrankie 3D Contribution Calendar">
  <defs>
    <linearGradient id="isoBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{'#070e18' if is_dark else '#f4f8fd'}"/>
      <stop offset="100%" stop-color="{t["card"]}"/>
    </linearGradient>
    <clipPath id="isoClip"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18"/></clipPath>
  </defs>

  <g clip-path="url(#isoClip)">
    <rect width="{W}" height="{H}" fill="url(#isoBg)"/>
    <text x="26" y="32" font-family="{FONT_MONO}" font-size="11" font-weight="900" letter-spacing="2" fill="{t["primary"]}">3D CONTRIBUTION CALENDAR // {total_contributions:,} COMMITS</text>
    <text x="{W - 26}" y="32" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t["subtle"]}">LIVE FROM GITHUB.COM/SFRANK1E</text>
    <line x1="26" y1="44" x2="{W - 26}" y2="44" stroke="{t["borderSoft"]}" stroke-width="1"/>

    <g>{''.join(day_svg)}</g>
    <g>{''.join(voxels)}</g>
    <g>{''.join(month_svg)}</g>
    {peak_svg}

    <line x1="26" y1="262" x2="{W - 26}" y2="262" stroke="{t["borderSoft"]}" stroke-width="1"/>
    <g transform="translate(26, 281)">
      <text x="0" y="0" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{t["muted"]}">LESS</text>
      <rect x="36" y="-8" width="10" height="10" rx="2" fill="{palettes[0][0]}"/>
      <rect x="50" y="-8" width="10" height="10" rx="2" fill="{palettes[1][0]}"/>
      <rect x="64" y="-8" width="10" height="10" rx="2" fill="{palettes[2][0]}"/>
      <rect x="78" y="-8" width="10" height="10" rx="2" fill="{palettes[3][0]}"/>
      <rect x="92" y="-8" width="10" height="10" rx="2" fill="{palettes[5][0]}"/>
      <text x="110" y="0" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{t["muted"]}">PEAK</text>
    </g>
    <text x="{W - 26}" y="281" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" font-weight="800" fill="{t["primary"]}">BEST DAY: {max_day_count} ({esc(max_day_date)})  ·  STREAK: {stats["current_streak"]}D  ·  ACTIVE: {stats["active_days"]}D</text>
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="{t["border"]}" stroke-width="1.3"/>
</svg>
'''
