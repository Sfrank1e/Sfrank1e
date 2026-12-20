"""
Build compact, high-contrast, multi-textured GitHub Profile SVGs for Sfrank1e/Sfrank1e
directly from LIVE GitHub data (no 3D isometric bloat, rich dark contrast islands + frameless color tiles).
"""

from __future__ import annotations

from pathlib import Path

from github_data import load_data
from svg_theme import encode_sprite_png
from svg_heroes import build_footer_tunnel, build_hero_compact, build_typing_bar
from svg_sections import PROJECTS, build_project_card
from svg_extras import (
    build_bento_telemetry,
    build_bento_terminal,
    build_frameless_skill_icons,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "assets"
SPRITES_DIR = ASSETS_DIR / "sprites"


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    # Clean all previous SVGs so no unused files remain in assets/
    for old_svg in ASSETS_DIR.glob("*.svg"):
        old_svg.unlink()

    data = load_data()
    total_contributions = data["calendar"]["total"]
    streak = data["stats"]["current_streak"]

    kick_uri, kw, kh = encode_sprite_png(SPRITES_DIR / "kick_volley.webp", max_height=196)
    idle_uri, iw, ih = encode_sprite_png(SPRITES_DIR / "idle.webp", max_height=150)
    drib_uri, dw, dh = encode_sprite_png(SPRITES_DIR / "dribble.webp", max_height=92)
    hype_uri, hw, hh = encode_sprite_png(SPRITES_DIR / "hype.webp", max_height=126)

    # 1. Rich Midnight Stadium Hero (unified dark contrast island for both Light & Dark GitHub!)
    (ASSETS_DIR / "hero-cinema.svg").write_text(
        build_hero_compact(kick_uri, kw, kh, total_contributions=total_contributions),
        encoding="utf-8",
    )

    # 2. Frameless Open-Canvas Cycling Typing Bar + 5 Solid Vibrant Action Pills (Dark/Light text)
    for mode in ("dark", "light"):
        (ASSETS_DIR / f"typing-bar-{mode}.svg").write_text(
            build_typing_bar(mode, total_contributions=total_contributions, streak=streak),
            encoding="utf-8",
        )

    # 3. 2-Column Rich Dark Bento Pair: Left = macOS Neofetch Terminal, Right = Live GitHub Telemetry
    (ASSETS_DIR / "bento-terminal.svg").write_text(
        build_bento_terminal(idle_uri, iw, ih, data),
        encoding="utf-8",
    )
    (ASSETS_DIR / "bento-telemetry.svg").write_text(
        build_bento_telemetry(data),
        encoding="utf-8",
    )

    # 4. Frameless 24 Full-Color Squircle App-Icon Grid (Dark/Light text labels)
    for mode in ("dark", "light"):
        (ASSETS_DIR / f"skill-icons-{mode}.svg").write_text(
            build_frameless_skill_icons(mode),
            encoding="utf-8",
        )

    # 5. 4 Rich Midnight Mini-UI Project Cards (high-contrast dark islands on both Light & Dark GitHub!)
    for proj in PROJECTS:
        (ASSETS_DIR / f"card-{proj['slug']}.svg").write_text(
            build_project_card("dark", proj, drib_uri, dw, dh),
            encoding="utf-8",
        )

    # 6. Rich Midnight Tunnel Celebration Sign-Off Footer
    (ASSETS_DIR / "footer-touchline.svg").write_text(
        build_footer_tunnel(hype_uri, hw, hh),
        encoding="utf-8",
    )

    files = sorted(ASSETS_DIR.glob("*.svg"))
    print(f"GENERATED {len(files)} COMPACT HIGH-CONTRAST SVGs:")
    for f in files:
        print(f"  {f.name:28s} {f.stat().st_size / 1024:6.1f} KB")


if __name__ == "__main__":
    main()
