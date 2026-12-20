"""
v3 SHOWSTOPPER EDITION — Stadium Cinema Hero & Tunnel Celebration Outro SVGs.
Connected directly to live GitHub contribution totals via scripts/github_data.py.
"""

from __future__ import annotations

from svg_theme import FONT_MONO, FONT_SANS, THEMES, esc


def build_hero_cinema(
    mode: str,
    kick_uri: str,
    kw: int,
    kh: int,
    total_contributions: int = 1474,
) -> str:
    t = THEMES[mode]
    is_dark = mode == "dark"
    W, H = 880, 384

    draw_h = 204
    draw_w = round(draw_h * (kw / max(1, kh)))
    mx = 588 - draw_w // 2
    my = 312 - draw_h

    persp_lines = []
    for bx in (-120, 40, 190, 340, 490, 640, 790, 960):
        tx = 440 + (bx - 440) * 0.42
        persp_lines.append(
            f'<line x1="{tx:.0f}" y1="226" x2="{bx}" y2="348" stroke="{t["pitch"]}" stroke-width="1"/>'
        )
    for hy in (242, 264, 290, 320):
        persp_lines.append(
            f'<line x1="0" y1="{hy}" x2="{W}" y2="{hy}" stroke="{t["grid"]}" stroke-width="1"/>'
        )

    ticker_text = (
        f"FULL-STACK PLAYMAKER  //  NEXT.JS 16  ·  REACT NATIVE EXPO  ·  "
        f"NODE.JS  ·  GOLANG  ·  POSTGRESQL  ·  MONGODB  ·  FIREBASE  ·  "
        f"CLOUDINARY  ·  GEMINI AI  ·  {total_contributions:,}+ COMMITS  ·  FPT UNIV SEP490  ·  "
    )

    beam_op = "0.18" if is_dark else "0.11"
    crest_bg = "#0d1a2d" if is_dark else "#ffffff"
    led_bg = "#060c15" if is_dark else "#0f1d33"
    led_fg = "#38bdf8" if is_dark else "#7dd3fc"
    net_stroke = "#38bdf8" if is_dark else "#0284c7"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Sfrankie Matchday Cinema Hero Banner">
  <defs>
    <linearGradient id="skyBg" x1="0" y1="0" x2="0.8" y2="1">
      <stop offset="0%" stop-color="{'#050a12' if is_dark else '#eef5fc'}"/>
      <stop offset="52%" stop-color="{t["bg"]}"/>
      <stop offset="100%" stop-color="{'#0c1a2e' if is_dark else '#e2eefb'}"/>
    </linearGradient>

    <linearGradient id="floodL" x1="0" y1="0" x2="0.85" y2="1">
      <stop offset="0%" stop-color="{t["primary"]}" stop-opacity="{beam_op}"/>
      <stop offset="100%" stop-color="{t["primary"]}" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="floodR" x1="1" y1="0" x2="0.15" y2="1">
      <stop offset="0%" stop-color="{t["gold"]}" stop-opacity="{'0.14' if is_dark else '0.09'}"/>
      <stop offset="100%" stop-color="{t["primary"]}" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="titleGrad" x1="0" y1="0" x2="1" y2="0.2">
      <stop offset="0%" stop-color="{t["fg"]}"/>
      <stop offset="68%" stop-color="{t["fg"]}"/>
      <stop offset="100%" stop-color="{t["primary"]}"/>
    </linearGradient>

    <linearGradient id="horizonBeam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t["primary"]}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t["primary"]}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{t["primary"]}" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="cometGrad" x1="0" y1="1" x2="1" y2="0">
      <stop offset="0%" stop-color="{t["primary"]}" stop-opacity="0"/>
      <stop offset="60%" stop-color="{t["primary"]}" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="{t["gold"]}" stop-opacity="1"/>
    </linearGradient>

    <linearGradient id="sheenGrad" x1="0" y1="0" x2="1" y2="0.4">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="{'0.22' if is_dark else '0.55'}"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>

    <radialGradient id="pitchGlow" cx="67%" cy="74%" r="36%">
      <stop offset="0%" stop-color="{t["primary"]}" stop-opacity="{'0.28' if is_dark else '0.16'}"/>
      <stop offset="100%" stop-color="{t["primary"]}" stop-opacity="0"/>
    </radialGradient>

    <clipPath id="heroClip">
      <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="20"/>
    </clipPath>
    <clipPath id="crestClip">
      <rect x="38" y="252" width="388" height="72" rx="14"/>
    </clipPath>
    <clipPath id="ledClip">
      <rect x="0" y="346" width="{W}" height="36"/>
    </clipPath>
  </defs>

  <style>
    @keyframes floodSweepL {{
      0%, 100% {{ transform: rotate(-5deg); opacity: 0.72; }}
      50% {{ transform: rotate(8deg); opacity: 1; }}
    }}
    @keyframes floodSweepR {{
      0%, 100% {{ transform: rotate(6deg); opacity: 0.65; }}
      50% {{ transform: rotate(-7deg); opacity: 1; }}
    }}
    @keyframes passLaser {{
      0% {{ stroke-dashoffset: 340; opacity: 0; }}
      14% {{ opacity: 0.95; }}
      38% {{ stroke-dashoffset: 0; opacity: 0.95; }}
      52% {{ stroke-dashoffset: -120; opacity: 0; }}
      100% {{ stroke-dashoffset: -120; opacity: 0; }}
    }}
    @keyframes strikerKick {{
      0%, 32% {{ transform: translate(0px, 0px) rotate(0deg); }}
      40% {{ transform: translate(-6px, 5px) rotate(-3deg); }}
      48% {{ transform: translate(8px, -11px) rotate(2.5deg); }}
      66% {{ transform: translate(2px, -3px) rotate(0.5deg); }}
      100% {{ transform: translate(0px, 0px) rotate(0deg); }}
    }}
    @keyframes impactBurst {{
      0%, 41% {{ opacity: 0; transform: scale(0.3); }}
      46% {{ opacity: 1; transform: scale(1.15); }}
      62% {{ opacity: 0; transform: scale(1.8); }}
      100% {{ opacity: 0; transform: scale(1.8); }}
    }}
    @keyframes ballFlight {{
      0%, 42% {{ opacity: 0; transform: translate(0px, 0px) scale(0.75); }}
      45% {{ opacity: 1; transform: translate(0px, 0px) scale(1); }}
      68% {{ opacity: 1; transform: translate(148px, -116px) scale(0.78); }}
      82% {{ opacity: 1; transform: translate(152px, -96px) scale(0.72); }}
      94%, 100% {{ opacity: 0; transform: translate(152px, -92px) scale(0.65); }}
    }}
    @keyframes cometDraw {{
      0%, 42% {{ stroke-dashoffset: 220; opacity: 0; }}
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
    @keyframes goalFlash {{
      0%, 64% {{ opacity: 0; transform: translateY(4px); }}
      70% {{ opacity: 1; transform: translateY(0px); }}
      90% {{ opacity: 1; transform: translateY(0px); }}
      98%, 100% {{ opacity: 0; transform: translateY(-2px); }}
    }}
    @keyframes marqueeRun {{
      0% {{ transform: translateX(0px); }}
      100% {{ transform: translateX(-1380px); }}
    }}
    @keyframes sheenGlide {{
      0%, 65% {{ transform: translateX(-160px); }}
      100% {{ transform: translateX(520px); }}
    }}
    @keyframes moteDrift {{
      0% {{ transform: translateY(18px); opacity: 0; }}
      30% {{ opacity: 0.85; }}
      80% {{ opacity: 0.55; }}
      100% {{ transform: translateY(-48px); opacity: 0; }}
    }}
    @keyframes livePulse {{
      0%, 100% {{ opacity: 1; transform: scale(1); }}
      50% {{ opacity: 0.35; transform: scale(0.8); }}
    }}
    .flood-l {{ animation: floodSweepL 9s ease-in-out infinite; transform-origin: 90px 0px; }}
    .flood-r {{ animation: floodSweepR 11s ease-in-out infinite; transform-origin: 790px 0px; }}
    .pass-arc {{ stroke-dasharray: 340; animation: passLaser 5.2s ease-out infinite; }}
    .striker {{ animation: strikerKick 5.2s ease-in-out infinite; transform-origin: 588px 260px; }}
    .burst {{ animation: impactBurst 5.2s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
    .ball {{ animation: ballFlight 5.2s cubic-bezier(0.2, 0.85, 0.3, 1) infinite; }}
    .comet {{ stroke-dasharray: 220; animation: cometDraw 5.2s ease-out infinite; }}
    .net-box {{ animation: netRipple 5.2s ease-out infinite; }}
    .goal-tag {{ animation: goalFlash 5.2s ease-out infinite; }}
    .marquee {{ animation: marqueeRun 18s linear infinite; }}
    .sheen {{ animation: sheenGlide 4.8s ease-in-out infinite; }}
    .mote-1 {{ animation: moteDrift 5.5s ease-in-out infinite; }}
    .mote-2 {{ animation: moteDrift 7.2s ease-in-out 1.4s infinite; }}
    .mote-3 {{ animation: moteDrift 6.4s ease-in-out 2.8s infinite; }}
    .live-dot {{ animation: livePulse 2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
  </style>

  <g clip-path="url(#heroClip)">
    <rect width="{W}" height="{H}" fill="url(#skyBg)"/>
    <polygon class="flood-l" points="60,0 165,0 480,350 180,350" fill="url(#floodL)"/>
    <polygon class="flood-r" points="725,0 845,0 680,350 420,350" fill="url(#floodR)"/>
    <rect width="{W}" height="{H}" fill="url(#pitchGlow)"/>

    <!-- Stadium Horizon & Perspective Pitch Floor -->
    <path d="M 0 228 Q 440 198 880 228" fill="none" stroke="{t["primary"]}" stroke-opacity="0.35" stroke-width="1.4"/>
    <g>{''.join(persp_lines)}</g>
    <ellipse cx="600" cy="296" rx="144" ry="26" fill="none" stroke="{t["pitch"]}" stroke-width="1.3" stroke-dasharray="6 5"/>
    <rect x="0" y="226" width="{W}" height="1.6" fill="url(#horizonBeam)" opacity="0.55"/>

    <circle class="mote-1" cx="474" cy="186" r="2.2" fill="{t["primary"]}"/>
    <circle class="mote-2" cx="696" cy="166" r="2.6" fill="{t["gold"]}"/>
    <circle class="mote-3" cx="536" cy="118" r="1.8" fill="{t["primary"]}"/>

    <text x="652" y="274" text-anchor="middle" font-family="{FONT_SANS}" font-size="246" font-weight="900" letter-spacing="-14" fill="{t["primary"]}" fill-opacity="{'0.05' if is_dark else '0.06'}" stroke="{t["primary"]}" stroke-opacity="0.22" stroke-width="1.8">10</text>

    <!-- Top-Right Rippling Goalpost -->
    <g transform="translate(744, 48)">
      <g class="net-box" style="transform-origin: 48px 46px;">
        <path d="M 8 6 L 96 6 L 106 86 L 14 86 Z" fill="{t["primarySoft"]}" stroke="{net_stroke}" stroke-opacity="0.34" stroke-width="1"/>
        <path d="M 26 6 L 32 86 M 46 6 L 52 86 M 66 6 L 72 86 M 86 6 L 92 86 M 10 26 L 98 26 M 12 46 L 101 46 M 13 66 L 104 66" stroke="{net_stroke}" stroke-opacity="0.3" stroke-width="0.9"/>
        <path d="M 8 88 L 8 6 L 96 6 L 96 88" fill="none" stroke="{'#f8fafc' if is_dark else '#0f172a'}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="76" cy="28" r="11" fill="none" stroke="{t["gold"]}" stroke-width="1.5" stroke-dasharray="3 2"/>
        <circle cx="76" cy="28" r="3.2" fill="{t["gold"]}"/>
      </g>
    </g>

    <g transform="translate(738, 146)">
      <g class="goal-tag">
        <rect width="116" height="22" rx="11" fill="{t["gold"]}"/>
        <text x="58" y="14.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="900" letter-spacing="1.2" fill="#09101a">SHIPPED // 10</text>
      </g>
    </g>

    <!-- Top Live Pill -->
    <g transform="translate(38, 28)">
      <rect width="248" height="26" rx="13" fill="{t["primarySoft"]}" stroke="{t["primaryBorder"]}" stroke-width="1"/>
      <circle class="live-dot" cx="15" cy="13" r="3.8" fill="{t["emerald"]}"/>
      <text x="27" y="16.5" font-family="{FONT_MONO}" font-size="10" font-weight="800" letter-spacing="1.3" fill="{t["primary"]}">MATCHDAY LIVE // HCMC · 2026</text>
    </g>

    <!-- Editorial Title & Bio -->
    <text x="38" y="122" font-family="{FONT_SANS}" font-size="68" font-weight="900" letter-spacing="-3" fill="url(#titleGrad)">sfrankie<tspan fill="{t["primary"]}">_</tspan></text>
    <text x="40" y="156" font-family="{FONT_SANS}" font-size="18.5" font-weight="800" fill="{t["fg"]}">Full-Stack Web &amp; Mobile Playmaker</text>
    <text x="40" y="182" font-family="{FONT_SANS}" font-size="13.5" fill="{t["muted"]}">Architecting Node.js / Go APIs, Expo mobile apps &amp; kinetic Next.js UIs.</text>
    <text x="40" y="203" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1" fill="{t["primary"]}">FPT UNIVERSITY (SEP490)  ·  GITHUB.COM/SFRANK1E</text>

    <!-- Holographic Live Stats Strip -->
    <g>
      <rect x="38" y="252" width="388" height="72" rx="14" fill="{crest_bg}" fill-opacity="{'0.88' if is_dark else '0.94'}" stroke="{t["border"]}" stroke-width="1.2"/>
      <rect x="38" y="252" width="5" height="72" rx="2.5" fill="{t["primary"]}"/>

      <text x="58" y="276" font-family="{FONT_MONO}" font-size="9" font-weight="700" letter-spacing="1.4" fill="{t["subtle"]}">SEASON OUTPUT</text>
      <text x="58" y="305" font-family="{FONT_SANS}" font-size="23" font-weight="900" fill="{t["primary"]}">{total_contributions:,}+</text>

      <line x1="164" y1="266" x2="164" y2="310" stroke="{t["borderSoft"]}" stroke-width="1"/>
      <text x="180" y="276" font-family="{FONT_MONO}" font-size="9" font-weight="700" letter-spacing="1.4" fill="{t["subtle"]}">PRIMARY ENGINE</text>
      <text x="180" y="303" font-family="{FONT_SANS}" font-size="15.5" font-weight="800" fill="{t["fg"]}">TS · React · Go</text>

      <line x1="316" y1="266" x2="316" y2="310" stroke="{t["borderSoft"]}" stroke-width="1"/>
      <text x="330" y="276" font-family="{FONT_MONO}" font-size="9" font-weight="700" letter-spacing="1.4" fill="{t["subtle"]}">SQUAD NO.</text>
      <text x="330" y="305" font-family="{FONT_SANS}" font-size="22" font-weight="900" fill="{t["gold"]}">#10</text>

      <g clip-path="url(#crestClip)">
        <polygon class="sheen" points="0,252 68,252 24,324 -44,324" fill="url(#sheenGrad)"/>
      </g>
    </g>

    <!-- Laser Pass -> Striker Volley -> Comet Ball -->
    <path class="pass-arc" d="M 432 324 Q 514 276 626 226" fill="none" stroke="{t["primary"]}" stroke-width="2.6" stroke-linecap="round"/>

    <ellipse cx="590" cy="312" rx="64" ry="10" fill="{t["shadow"]}"/>
    <g class="striker">
      <image href="{kick_uri}" x="{mx}" y="{my}" width="{draw_w}" height="{draw_h}" preserveAspectRatio="xMidYMid meet"/>
    </g>

    <g transform="translate(656, 200)">
      <g class="burst">
        <circle r="18" fill="none" stroke="{t["gold"]}" stroke-width="2.4"/>
        <path d="M 0 -24 L 0 -10 M 0 10 L 0 24 M -24 0 L -10 0 M 10 0 L 24 0 M -16 -16 L -8 -8 M 16 16 L 8 8 M -16 16 L -8 8 M 16 -16 L 8 -8" stroke="{t["primary"]}" stroke-width="2.2" stroke-linecap="round"/>
      </g>
    </g>

    <path class="comet" d="M 664 196 Q 736 130 818 76" fill="none" stroke="url(#cometGrad)" stroke-width="6.5" stroke-linecap="round"/>
    <g transform="translate(664, 196)">
      <g class="ball">
        <circle r="15" fill="#ffffff" stroke="#0f172a" stroke-width="2.4"/>
        <polygon points="0,-6.5 6,-1.5 3.5,5.5 -3.5,5.5 -6,-1.5" fill="#0f172a"/>
        <line x1="0" y1="-6.5" x2="0" y2="-14.5" stroke="#0f172a" stroke-width="1.6"/>
        <line x1="6" y1="-1.5" x2="13.5" y2="-4.5" stroke="#0f172a" stroke-width="1.6"/>
        <line x1="-6" y1="-1.5" x2="-13.5" y2="-4.5" stroke="#0f172a" stroke-width="1.6"/>
        <line x1="3.5" y1="5.5" x2="10" y2="12" stroke="#0f172a" stroke-width="1.6"/>
        <line x1="-3.5" y1="5.5" x2="-10" y2="12" stroke="#0f172a" stroke-width="1.6"/>
      </g>
    </g>

    <!-- Stadium LED Marquee -->
    <g clip-path="url(#ledClip)">
      <rect x="0" y="346" width="{W}" height="38" fill="{led_bg}"/>
      <line x1="0" y1="346" x2="{W}" y2="346" stroke="{t["primary"]}" stroke-opacity="0.55" stroke-width="1.4"/>
      <g class="marquee">
        <text x="0" y="369" font-family="{FONT_MONO}" font-size="10.5" font-weight="800" letter-spacing="1.6" fill="{led_fg}">{esc(ticker_text)}</text>
        <text x="1380" y="369" font-family="{FONT_MONO}" font-size="10.5" font-weight="800" letter-spacing="1.6" fill="{led_fg}">{esc(ticker_text)}</text>
      </g>
    </g>
  </g>

  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="20" fill="none" stroke="{t["border"]}" stroke-width="1.3"/>
  <path d="M 16 28 L 16 16 L 28 16 M {W - 28} 16 L {W - 16} 16 L {W - 16} 28" fill="none" stroke="{t["primary"]}" stroke-width="1.8" stroke-opacity="0.7"/>
</svg>
'''


def build_footer_tunnel(mode: str, hype_uri: str, hw: int, hh: int) -> str:
    t = THEMES[mode]
    is_dark = mode == "dark"
    W, H = 880, 134
    draw_h = 108
    draw_w = round(draw_h * (hw / max(1, hh)))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Sfrankie Tunnel Celebration Footer">
  <defs>
    <linearGradient id="tunBg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{'#07111e' if is_dark else '#edf5fd'}"/>
      <stop offset="50%" stop-color="{t["card"]}"/>
      <stop offset="100%" stop-color="{'#07111e' if is_dark else '#edf5fd'}"/>
    </linearGradient>
    <radialGradient id="tunGlow" cx="12%" cy="55%" r="36%">
      <stop offset="0%" stop-color="{t["primary"]}" stop-opacity="{'0.34' if is_dark else '0.18'}"/>
      <stop offset="100%" stop-color="{t["primary"]}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="tunBeam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t["primary"]}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t["primary"]}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{t["primary"]}" stop-opacity="0"/>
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

    <g stroke="{t["primary"]}" stroke-opacity="0.16" stroke-width="1.2">
      <line x1="88" y1="74" x2="250" y2="0"/>
      <line x1="88" y1="74" x2="360" y2="0"/>
      <line x1="88" y1="74" x2="0" y2="12"/>
      <line x1="88" y1="74" x2="260" y2="134"/>
    </g>

    <path class="s1" d="M 38 30 L 40 22 L 42 30 L 50 32 L 42 34 L 40 42 L 38 34 L 30 32 Z" fill="{t["gold"]}"/>
    <path class="s2" d="M 142 26 L 143.5 20 L 145 26 L 151 27.5 L 145 29 L 143.5 35 L 142 29 L 136 27.5 Z" fill="{t["primary"]}"/>
    <path class="s3" d="M 656 26 L 657.5 21 L 659 26 L 664 27.5 L 659 29 L 657.5 34 L 656 29 L 651 27.5 Z" fill="{t["gold"]}"/>

    <ellipse cx="88" cy="118" rx="44" ry="6" fill="{t["shadow"]}"/>
    <g transform="translate(88, 18)">
      <g class="hype">
        <image href="{hype_uri}" x="{-draw_w // 2}" y="0" width="{draw_w}" height="{draw_h}" preserveAspectRatio="xMidYMid meet"/>
      </g>
    </g>

    <text x="164" y="48" font-family="{FONT_MONO}" font-size="10" font-weight="800" letter-spacing="2" fill="{t["primary"]}">FULL-TIME WHISTLE // OPEN TO COLLABORATE</text>
    <text x="164" y="79" font-family="{FONT_SANS}" font-size="24" font-weight="900" letter-spacing="-0.8" fill="{t["fg"]}">Ready for the next big build together<tspan fill="{t["primary"]}">_</tspan></text>
    <text x="164" y="104" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{t["muted"]}">edentuan1741@gmail.com  ·  t.me/Sfrankieee  ·  catholicpilgrimage.id.vn</text>

    <g transform="translate(698, 45)">
      <rect width="150" height="42" rx="21" fill="{t["primary"]}"/>
      <text x="75" y="25" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="900" letter-spacing="1.2" fill="{'#06101c' if is_dark else '#ffffff'}">PING TELEGRAM -&gt;</text>
    </g>

    <rect x="44" y="124" width="792" height="2" fill="url(#tunBeam)"/>
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="{t["border"]}" stroke-width="1.3"/>
</svg>
'''
