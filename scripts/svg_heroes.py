"""
Compact High-Contrast Hero Banner (880 x 288, always rich Midnight Stadium Navy so it pops
on both GitHub Light & Dark Mode right next to the user's Midnight Navy Chill Guy avatar)
+ Frameless Self-Hosted Animated Typewriter Tagline SVG (transparent background, Dark/Light text).
"""

from __future__ import annotations

from svg_theme import FONT_MONO, FONT_SANS, esc


def build_hero_compact(kick_uri: str, kw: int, kh: int, total_contributions: int = 1476) -> str:
    W, H = 880, 288
    draw_h = 176
    draw_w = round(draw_h * (kw / max(1, kh)))
    mx = 602 - draw_w // 2
    my = 238 - draw_h

    persp_lines = []
    for bx in (-100, 60, 220, 380, 540, 700, 860, 1000):
        tx = 440 + (bx - 440) * 0.44
        persp_lines.append(
            f'<line x1="{tx:.0f}" y1="176" x2="{bx}" y2="254" stroke="rgba(56,189,248,0.15)" stroke-width="1"/>'
        )
    for hy in (192, 212, 234):
        persp_lines.append(
            f'<line x1="0" y1="{hy}" x2="{W}" y2="{hy}" stroke="rgba(56,189,248,0.08)" stroke-width="1"/>'
        )

    ticker_text = (
        f"FULL-STACK BUILDER  //  NEXT.JS 16  ·  REACT NATIVE EXPO  ·  "
        f"NODE.JS  ·  GOLANG  ·  TYPESCRIPT  ·  POSTGRESQL  ·  MONGODB  ·  "
        f"DOCKER  ·  BROWSER EXTENSIONS  ·  {total_contributions:,}+ COMMITS  ·  HO CHI MINH CITY  ·  "
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Sfrankie Full-Stack Developer Banner">
  <defs>
    <linearGradient id="skyBg" x1="0" y1="0" x2="0.85" y2="1">
      <stop offset="0%" stop-color="#060c16"/>
      <stop offset="55%" stop-color="#0a1322"/>
      <stop offset="100%" stop-color="#0e1d34"/>
    </linearGradient>
    <linearGradient id="floodL" x1="0" y1="0" x2="0.85" y2="1">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.20"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="floodR" x1="1" y1="0" x2="0.15" y2="1">
      <stop offset="0%" stop-color="#facc15" stop-opacity="0.15"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="titleGrad" x1="0" y1="0" x2="1" y2="0.2">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="68%" stop-color="#f1f5f9"/>
      <stop offset="100%" stop-color="#38bdf8"/>
    </linearGradient>
    <linearGradient id="cometGrad" x1="0" y1="1" x2="1" y2="0">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0"/>
      <stop offset="60%" stop-color="#38bdf8" stop-opacity="0.75"/>
      <stop offset="100%" stop-color="#facc15" stop-opacity="1"/>
    </linearGradient>
    <radialGradient id="pitchGlow" cx="68%" cy="70%" r="38%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="heroClip"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="20"/></clipPath>
    <clipPath id="ledClip"><rect x="0" y="252" width="{W}" height="35"/></clipPath>
  </defs>

  <style>
    @keyframes floodSweepL {{ 0%, 100% {{ transform: rotate(-5deg); opacity: 0.72; }} 50% {{ transform: rotate(7deg); opacity: 1; }} }}
    @keyframes floodSweepR {{ 0%, 100% {{ transform: rotate(6deg); opacity: 0.65; }} 50% {{ transform: rotate(-6deg); opacity: 1; }} }}
    @keyframes passLaser {{
      0% {{ stroke-dashoffset: 280; opacity: 0; }}
      15% {{ opacity: 0.95; }}
      38% {{ stroke-dashoffset: 0; opacity: 0.95; }}
      52%, 100% {{ stroke-dashoffset: -100; opacity: 0; }}
    }}
    @keyframes strikerKick {{
      0%, 32% {{ transform: translate(0px, 0px) rotate(0deg); }}
      40% {{ transform: translate(-5px, 4px) rotate(-3deg); }}
      48% {{ transform: translate(7px, -9px) rotate(2.5deg); }}
      66%, 100% {{ transform: translate(0px, 0px) rotate(0deg); }}
    }}
    @keyframes impactBurst {{
      0%, 41% {{ opacity: 0; transform: scale(0.3); }}
      46% {{ opacity: 1; transform: scale(1.1); }}
      62%, 100% {{ opacity: 0; transform: scale(1.75); }}
    }}
    @keyframes ballFlight {{
      0%, 42% {{ opacity: 0; transform: translate(0px, 0px) scale(0.75); }}
      45% {{ opacity: 1; transform: translate(0px, 0px) scale(1); }}
      68% {{ opacity: 1; transform: translate(136px, -92px) scale(0.78); }}
      82% {{ opacity: 1; transform: translate(140px, -74px) scale(0.72); }}
      94%, 100% {{ opacity: 0; transform: translate(140px, -70px) scale(0.65); }}
    }}
    @keyframes cometDraw {{
      0%, 42% {{ stroke-dashoffset: 200; opacity: 0; }}
      48% {{ opacity: 0.95; }}
      70% {{ stroke-dashoffset: 0; opacity: 0.9; }}
      84%, 100% {{ stroke-dashoffset: 0; opacity: 0; }}
    }}
    @keyframes netRipple {{
      0%, 64% {{ transform: scaleX(1); }}
      71% {{ transform: scaleX(1.09); }}
      78% {{ transform: scaleX(0.97); }}
      85%, 100% {{ transform: scaleX(1); }}
    }}
    @keyframes marqueeRun {{ 0% {{ transform: translateX(0px); }} 100% {{ transform: translateX(-1380px); }} }}
    @keyframes livePulse {{ 0%, 100% {{ opacity: 1; transform: scale(1); }} 50% {{ opacity: 0.35; transform: scale(0.8); }} }}
    .flood-l {{ animation: floodSweepL 9s ease-in-out infinite; transform-origin: 90px 0px; }}
    .flood-r {{ animation: floodSweepR 11s ease-in-out infinite; transform-origin: 790px 0px; }}
    .pass-arc {{ stroke-dasharray: 280; animation: passLaser 5.2s ease-out infinite; }}
    .striker {{ animation: strikerKick 5.2s ease-in-out infinite; transform-origin: 602px 200px; }}
    .burst {{ animation: impactBurst 5.2s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
    .ball {{ animation: ballFlight 5.2s cubic-bezier(0.2, 0.85, 0.3, 1) infinite; }}
    .comet {{ stroke-dasharray: 200; animation: cometDraw 5.2s ease-out infinite; }}
    .net-box {{ animation: netRipple 5.2s ease-out infinite; }}
    .marquee {{ animation: marqueeRun 18s linear infinite; }}
    .live-dot {{ animation: livePulse 2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
  </style>

  <g clip-path="url(#heroClip)">
    <rect width="{W}" height="{H}" fill="url(#skyBg)"/>
    <polygon class="flood-l" points="60,0 165,0 480,254 180,254" fill="url(#floodL)"/>
    <polygon class="flood-r" points="725,0 845,0 680,254 420,254" fill="url(#floodR)"/>
    <rect width="{W}" height="{H}" fill="url(#pitchGlow)"/>

    <path d="M 0 178 Q 440 154 880 178" fill="none" stroke="#38bdf8" stroke-opacity="0.32" stroke-width="1.3"/>
    <g>{''.join(persp_lines)}</g>
    <ellipse cx="606" cy="226" rx="132" ry="22" fill="none" stroke="rgba(56,189,248,0.18)" stroke-width="1.2" stroke-dasharray="6 5"/>

    <text x="668" y="214" text-anchor="middle" font-family="{FONT_SANS}" font-size="206" font-weight="900" letter-spacing="-12" fill="#38bdf8" fill-opacity="0.05" stroke="#38bdf8" stroke-opacity="0.22" stroke-width="1.8">10</text>

    <!-- Top-Right Rippling Goalpost -->
    <g transform="translate(748, 30)">
      <g class="net-box" style="transform-origin: 48px 42px;">
        <path d="M 8 6 L 92 6 L 100 78 L 14 78 Z" fill="rgba(56,189,248,0.12)" stroke="#38bdf8" stroke-opacity="0.34" stroke-width="1"/>
        <path d="M 26 6 L 31 78 M 45 6 L 50 78 M 64 6 L 69 78 M 82 6 L 87 78 M 10 24 L 94 24 M 12 42 L 96 42 M 13 60 L 98 60" stroke="#38bdf8" stroke-opacity="0.28" stroke-width="0.9"/>
        <path d="M 8 80 L 8 6 L 92 6 L 92 80" fill="none" stroke="#f8fafc" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="72" cy="25" r="10" fill="none" stroke="#facc15" stroke-width="1.4" stroke-dasharray="3 2"/>
        <circle cx="72" cy="25" r="3" fill="#facc15"/>
      </g>
    </g>

    <!-- Top Live Pill + Real-Time Ho Chi Minh City Clock Slot -->
    <g transform="translate(38, 26)">
      <rect width="246" height="25" rx="12.5" fill="rgba(56,189,248,0.13)" stroke="rgba(56,189,248,0.42)" stroke-width="1"/>
      <circle class="live-dot" cx="15" cy="12.5" r="3.6" fill="#34d399"/>
      <text x="27" y="16" font-family="{FONT_MONO}" font-size="10" font-weight="800" letter-spacing="1.3" fill="#38bdf8">HO CHI MINH CITY // NO. 10</text>
    </g>
    <!-- LIVE_CLOCK_START -->
    <g transform="translate(292, 26)">
      <rect width="102" height="25" rx="12.5" fill="rgba(15,23,42,0.72)" stroke="rgba(56,189,248,0.38)" stroke-width="1"/>
      <circle cx="15" cy="12.5" r="5" fill="none" stroke="#facc15" stroke-width="1.3"/>
      <path d="M 15 9.6 L 15 12.5 L 17.2 13.8" fill="none" stroke="#facc15" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
      <text x="27" y="16" font-family="{FONT_MONO}" font-size="10" font-weight="800" letter-spacing="1.1" fill="#f8fafc">UTC+7 ICT</text>
    </g>
    <!-- LIVE_CLOCK_END -->

    <!-- Crisp Hero Name & Tagline -->
    <text x="38" y="118" font-family="{FONT_SANS}" font-size="66" font-weight="900" letter-spacing="-3" fill="url(#titleGrad)">sfrankie<tspan fill="#38bdf8">_</tspan></text>
    <text x="40" y="152" font-family="{FONT_SANS}" font-size="19" font-weight="800" fill="#f1f5f9">Full-Stack Web, Mobile &amp; Tooling Builder</text>
    <text x="40" y="178" font-family="{FONT_SANS}" font-size="13.5" fill="#94a3b8">Shipping kinetic Next.js web apps, Go API gateways, Expo mobile &amp; dev tools.</text>
    <text x="40" y="206" font-family="{FONT_MONO}" font-size="11" font-weight="800" letter-spacing="1.1" fill="#facc15">WEB · MOBILE · GOLANG · AUTOMATION  //  OPEN TO COLLABORATE</text>

    <!-- Laser Pass -> Striker Volley -> Comet Ball -->
    <path class="pass-arc" d="M 454 242 Q 530 202 634 158" fill="none" stroke="#38bdf8" stroke-width="2.4" stroke-linecap="round"/>

    <ellipse cx="602" cy="238" rx="58" ry="8" fill="rgba(0,0,0,0.48)"/>
    <g class="striker">
      <image href="{kick_uri}" x="{mx}" y="{my}" width="{draw_w}" height="{draw_h}" preserveAspectRatio="xMidYMid meet"/>
    </g>

    <g transform="translate(664, 146)">
      <g class="burst">
        <circle r="16" fill="none" stroke="#facc15" stroke-width="2.2"/>
        <path d="M 0 -22 L 0 -9 M 0 9 L 0 22 M -22 0 L -9 0 M 9 0 L 22 0" stroke="#38bdf8" stroke-width="2" stroke-linecap="round"/>
      </g>
    </g>

    <path class="comet" d="M 672 142 Q 742 94 812 56" fill="none" stroke="url(#cometGrad)" stroke-width="6" stroke-linecap="round"/>
    <g transform="translate(672, 142)">
      <g class="ball">
        <circle r="13.5" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>
        <polygon points="0,-6 5.5,-1.5 3.2,5 -3.2,5 -5.5,-1.5" fill="#0f172a"/>
      </g>
    </g>

    <!-- Stadium LED Marquee -->
    <g clip-path="url(#ledClip)">
      <rect x="0" y="252" width="{W}" height="36" fill="#050b14"/>
      <line x1="0" y1="252" x2="{W}" y2="252" stroke="#38bdf8" stroke-opacity="0.55" stroke-width="1.3"/>
      <g class="marquee">
        <text x="0" y="274" font-family="{FONT_MONO}" font-size="10.5" font-weight="800" letter-spacing="1.6" fill="#38bdf8">{esc(ticker_text)}</text>
        <text x="1380" y="274" font-family="{FONT_MONO}" font-size="10.5" font-weight="800" letter-spacing="1.6" fill="#38bdf8">{esc(ticker_text)}</text>
      </g>
    </g>
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="20" fill="none" stroke="#1e324d" stroke-width="1.4"/>
</svg>
'''


def build_typing_bar(mode: str, total_contributions: int = 1476, streak: int = 20) -> str:
    """
    Frameless Open-Canvas Animated Cycling Typewriter Tagline + 5 Vibrant Solid Action Pills!
    Zero outer card border — floats directly on GitHub Light/Dark background like DenverCoder1!
    """
    is_dark = mode == "dark"
    W, H = 880, 82
    txt_col = "#38bdf8" if is_dark else "#0369a1"

    pills = [
        ("THESIS", "SEP490 LIVE", "#059669", "#10b981"),
        ("TELEGRAM", "@SFRANKIEEE", "#0284c7", "#38bdf8"),
        ("MAIL", "EDENTUAN1741", "#dc2626", "#ef4444"),
        ("COMMITS", f"{total_contributions:,}+", "#7c3aed", "#8b5cf6"),
        ("STREAK", f"{streak} DAYS", "#d97706", "#f59e0b"),
    ]
    pill_svg = []
    widths = []
    for k, v, _, _ in pills:
        w1 = len(k) * 6.6 + 16
        w2 = len(v) * 6.7 + 16
        widths.append((w1, w2, w1 + w2))
    gap = 9
    total_w = sum(x[2] for x in widths) + gap * (len(pills) - 1)
    px = (W - total_w) / 2.0

    for (k, v, c_dark, c_bright), (w1, w2, tw) in zip(pills, widths):
        pill_svg.append(
            f'<g transform="translate({px:.1f}, 44)">'
            f'<clipPath id="p_{esc(k.replace(" ", ""))}"><rect width="{tw:.1f}" height="28" rx="6"/></clipPath>'
            f'<g clip-path="url(#p_{esc(k.replace(" ", ""))})">'
            f'<rect width="{w1:.1f}" height="28" fill="#1e293b"/>'
            f'<rect x="{w1:.1f}" width="{w2:.1f}" height="28" fill="{c_dark}"/>'
            f'<text x="{w1 / 2:.1f}" y="18" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="800" fill="#e2e8f0">{esc(k)}</text>'
            f'<text x="{w1 + w2 / 2:.1f}" y="18" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="900" fill="#ffffff">{esc(v)}</text>'
            f"</g>"
            f"</g>"
        )
        px += tw + gap

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Sfrankie Live Status and Action Badges">
  <style>
    @keyframes cycle1 {{
      0%, 30% {{ opacity: 1; transform: translateY(0px); }}
      33%, 100% {{ opacity: 0; transform: translateY(-6px); }}
    }}
    @keyframes cycle2 {{
      0%, 32% {{ opacity: 0; transform: translateY(6px); }}
      35%, 63% {{ opacity: 1; transform: translateY(0px); }}
      66%, 100% {{ opacity: 0; transform: translateY(-6px); }}
    }}
    @keyframes cycle3 {{
      0%, 65% {{ opacity: 0; transform: translateY(6px); }}
      68%, 97% {{ opacity: 1; transform: translateY(0px); }}
      100% {{ opacity: 0; transform: translateY(-6px); }}
    }}
    .l1 {{ animation: cycle1 9.6s ease-in-out infinite; }}
    .l2 {{ animation: cycle2 9.6s ease-in-out infinite; }}
    .l3 {{ animation: cycle3 9.6s ease-in-out infinite; }}
  </style>

  <!-- Frameless Animated Cycling Code Tagline -->
  <text class="l1" x="{W // 2}" y="23" text-anchor="middle" font-family="{FONT_MONO}" font-size="14.5" font-weight="800" fill="{txt_col}">&gt; Full-Stack Web &amp; Mobile Engineer · Building End-to-End Products_</text>
  <text class="l2" x="{W // 2}" y="23" text-anchor="middle" font-family="{FONT_MONO}" font-size="14.5" font-weight="800" fill="{txt_col}">&gt; TypeScript · Next.js 16 · React Native (Expo) · Node.js · Golang_</text>
  <text class="l3" x="{W // 2}" y="23" text-anchor="middle" font-family="{FONT_MONO}" font-size="14.5" font-weight="800" fill="{txt_col}">&gt; FPT University SEP490 Architect · Ho Chi Minh City (UTC+7)_</text>

  <!-- 5 High-Saturation Solid Fill Status & Action Badges -->
  {''.join(pill_svg)}
</svg>
'''


def build_footer_tunnel(hype_uri: str, hw: int, hh: int) -> str:
    """Rich Midnight Stadium Tunnel Celebration Outro with radiating light rays & sparkles."""
    W, H = 880, 134
    draw_h = 108
    draw_w = round(draw_h * (hw / max(1, hh)))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Sfrankie Tunnel Celebration Footer">
  <defs>
    <linearGradient id="tunBg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#07111e"/>
      <stop offset="50%" stop-color="#0d1829"/>
      <stop offset="100%" stop-color="#07111e"/>
    </linearGradient>
    <radialGradient id="tunGlow" cx="12%" cy="55%" r="36%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="tunBeam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0"/>
      <stop offset="50%" stop-color="#38bdf8" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="tunClip"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18"/></clipPath>
  </defs>
  <style>
    @keyframes hypeHop {{
      0%, 100% {{ transform: translateY(0px) rotate(0deg); }}
      50% {{ transform: translateY(-6px) rotate(-1.5deg); }}
    }}
    @keyframes starTwinkle {{
      0%, 100% {{ opacity: 0.25; transform: scale(0.75); }}
      50% {{ opacity: 1; transform: scale(1.18); }}
    }}
    .hype {{ animation: hypeHop 2.4s ease-in-out infinite; }}
    .s1 {{ animation: starTwinkle 2.1s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
    .s2 {{ animation: starTwinkle 2.7s ease-in-out 0.8s infinite; transform-box: fill-box; transform-origin: center; }}
    .s3 {{ animation: starTwinkle 2.4s ease-in-out 1.4s infinite; transform-box: fill-box; transform-origin: center; }}
  </style>
  <g clip-path="url(#tunClip)">
    <rect width="{W}" height="{H}" fill="url(#tunBg)"/>
    <rect width="{W}" height="{H}" fill="url(#tunGlow)"/>

    <g stroke="#38bdf8" stroke-opacity="0.16" stroke-width="1.2">
      <line x1="88" y1="74" x2="250" y2="0"/>
      <line x1="88" y1="74" x2="360" y2="0"/>
      <line x1="88" y1="74" x2="0" y2="12"/>
      <line x1="88" y1="74" x2="260" y2="134"/>
    </g>

    <path class="s1" d="M 38 30 L 40 22 L 42 30 L 50 32 L 42 34 L 40 42 L 38 34 L 30 32 Z" fill="#facc15"/>
    <path class="s2" d="M 142 26 L 143.5 20 L 145 26 L 151 27.5 L 145 29 L 143.5 35 L 142 29 L 136 27.5 Z" fill="#38bdf8"/>
    <path class="s3" d="M 656 26 L 657.5 21 L 659 26 L 664 27.5 L 659 29 L 657.5 34 L 656 29 L 651 27.5 Z" fill="#facc15"/>

    <ellipse cx="88" cy="118" rx="44" ry="6" fill="rgba(0,0,0,0.48)"/>
    <g transform="translate(88, 18)">
      <g class="hype">
        <image href="{hype_uri}" x="{-draw_w // 2}" y="0" width="{draw_w}" height="{draw_h}" preserveAspectRatio="xMidYMid meet"/>
      </g>
    </g>

    <text x="164" y="48" font-family="{FONT_MONO}" font-size="10" font-weight="800" letter-spacing="2" fill="#38bdf8">FULL-TIME WHISTLE // OPEN TO COLLABORATE</text>
    <text x="164" y="79" font-family="{FONT_SANS}" font-size="24" font-weight="900" letter-spacing="-0.8" fill="#f1f5f9">Ready for the next big build together<tspan fill="#38bdf8">_</tspan></text>
    <text x="164" y="104" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="#94a3b8">edentuan1741@gmail.com  ·  t.me/Sfrankieee  ·  @nghich-ngom-lung-tung</text>

    <g transform="translate(698, 45)">
      <rect width="150" height="42" rx="21" fill="#38bdf8"/>
      <text x="75" y="25" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="900" letter-spacing="1.2" fill="#06101c">PING TELEGRAM -&gt;</text>
    </g>

    <rect x="44" y="124" width="792" height="2" fill="url(#tunBeam)"/>
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="#1e324d" stroke-width="1.4"/>
</svg>
'''
