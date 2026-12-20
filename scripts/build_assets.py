"""
Build all 20 v3 Showstopper SVGs for Sfrank1e/Sfrank1e directly from LIVE GitHub data.
Run locally or inside GitHub Actions:  python scripts/build_assets.py
"""

from __future__ import annotations

from pathlib import Path

from github_data import load_data
from svg_theme import encode_sprite_png
from svg_heroes import build_footer_tunnel, build_hero_cinema
from svg_sections import (
    PROJECTS,
    build_project_card,
    build_stack_formation,
    build_stats_telemetry,
)
from svg_extras import build_isometric_skyline, build_terminal_os

REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "assets"
SPRITES_DIR = ASSETS_DIR / "sprites"


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    # Remove any old v4 SVGs so assets/ stays 100% clean
    for old_name in ("hero", "work", "stack", "footer"):
        for m in ("dark", "light"):
            f = ASSETS_DIR / f"{old_name}-{m}.svg"
            if f.exists():
                f.unlink()

    data = load_data()
    total_contributions = data["calendar"]["total"]

    kick_uri, kw, kh = encode_sprite_png(SPRITES_DIR / "kick_volley.webp", max_height=228)
    idle_uri, iw, ih = encode_sprite_png(SPRITES_DIR / "idle.webp", max_height=176)
    peek_uri, pw, ph = encode_sprite_png(SPRITES_DIR / "peek_hat.webp", max_height=80)
    hype_uri, hw, hh = encode_sprite_png(SPRITES_DIR / "hype.webp", max_height=126)
    drib_uri, dw, dh = encode_sprite_png(SPRITES_DIR / "dribble.webp", max_height=92)

    for mode in ("dark", "light"):
        (ASSETS_DIR / f"hero-cinema-{mode}.svg").write_text(
            build_hero_cinema(mode, kick_uri, kw, kh, total_contributions=total_contributions),
            encoding="utf-8",
        )
        (ASSETS_DIR / f"terminal-os-{mode}.svg").write_text(
            build_terminal_os(mode, idle_uri, iw, ih, data),
            encoding="utf-8",
        )
        (ASSETS_DIR / f"isometric-city-{mode}.svg").write_text(
            build_isometric_skyline(mode, data),
            encoding="utf-8",
        )
        (ASSETS_DIR / f"stack-formation-{mode}.svg").write_text(
            build_stack_formation(mode, peek_uri, pw, ph),
            encoding="utf-8",
        )
        for proj in PROJECTS:
            (ASSETS_DIR / f"card-{proj['slug']}-{mode}.svg").write_text(
                build_project_card(mode, proj, drib_uri, dw, dh),
                encoding="utf-8",
            )
        (ASSETS_DIR / f"stats-telemetry-{mode}.svg").write_text(
            build_stats_telemetry(mode, data),
            encoding="utf-8",
        )
        (ASSETS_DIR / f"footer-touchline-{mode}.svg").write_text(
            build_footer_tunnel(mode, hype_uri, hw, hh),
            encoding="utf-8",
        )

    files = sorted(ASSETS_DIR.glob("*.svg"))
    print(f"GENERATED {len(files)} v3 SHOWSTOPPER SVGs (LIVE GITHUB DATA):")
    for f in files:
        print(f"  {f.name:34s} {f.stat().st_size / 1024:6.1f} KB")
    st = data["stats"]
    print(
        f"LIVE STATS -> Total: {total_contributions:,} | Best: {st['best_date']} ({st['best_count']}) | Streak: {st['current_streak']}d"
    )


if __name__ == "__main__":
    main()
