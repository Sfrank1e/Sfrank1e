"""
Build compact, high-contrast GitHub Profile SVGs for Sfrank1e/Sfrank1e
directly from LIVE GitHub data (zero external tokens required!).
"""

from __future__ import annotations

from pathlib import Path

from github_data import load_data
from svg_theme import encode_sprite_png
from svg_heroes import build_footer_tunnel, build_hero_compact
from svg_sections import PROJECTS, build_project_card
from svg_extras import (
    build_frameless_skill_icons,
    build_github_stats_dashboard,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "assets"
SPRITES_DIR = ASSETS_DIR / "sprites"


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for old_svg in ASSETS_DIR.glob("*.svg"):
        old_svg.unlink()

    data = load_data()
    total_contributions = data["calendar"]["total"]

    kick_uri, kw, kh = encode_sprite_png(SPRITES_DIR / "kick_volley.webp", max_height=196)
    idle_uri, iw, ih = encode_sprite_png(SPRITES_DIR / "idle.webp", max_height=110)
    drib_uri, dw, dh = encode_sprite_png(SPRITES_DIR / "dribble.webp", max_height=92)
    hype_uri, hw, hh = encode_sprite_png(SPRITES_DIR / "hype.webp", max_height=126)

    # 1. Rich Midnight Stadium Hero
    (ASSETS_DIR / "hero-cinema.svg").write_text(
        build_hero_compact(kick_uri, kw, kh, total_contributions=total_contributions),
        encoding="utf-8",
    )

    # 2. 4 Rich Midnight Mini-UI Project Cards
    for proj in PROJECTS:
        (ASSETS_DIR / f"card-{proj['slug']}.svg").write_text(
            build_project_card("dark", proj, drib_uri, dw, dh),
            encoding="utf-8",
        )

    # 3. Frameless 10 Core Squircle App-Icon Row (Dark/Light text labels)
    for mode in ("dark", "light"):
        (ASSETS_DIR / f"skill-icons-{mode}.svg").write_text(
            build_frameless_skill_icons(mode),
            encoding="utf-8",
        )

    # 4. Full-Width 3-Panel GitHub Stats & Streak Dashboard
    (ASSETS_DIR / "github-stats.svg").write_text(
        build_github_stats_dashboard(idle_uri, iw, ih, data),
        encoding="utf-8",
    )

    # 5. Rich Midnight Tunnel Celebration Sign-Off Footer
    (ASSETS_DIR / "footer-touchline.svg").write_text(
        build_footer_tunnel(hype_uri, hw, hh),
        encoding="utf-8",
    )

    files = sorted(ASSETS_DIR.glob("*.svg"))
    print(f"GENERATED {len(files)} LIVE SVGs:")
    for f in files:
        print(f"  {f.name:28s} {f.stat().st_size / 1024:6.1f} KB")


if __name__ == "__main__":
    main()
