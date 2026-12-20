"""
Modular SVG Theme & Mascot Sprite Encoder for Sfrank1e/Sfrank1e GitHub Profile.
Embeds crisp alpha-transparent Chill Guy sprites as compact base64 PNG data URIs
so GitHub's Camo SVG renderer displays them reliably with zero external requests.
"""

from __future__ import annotations

import base64
import io
from pathlib import Path
from PIL import Image

THEMES = {
    "dark": {
        "bg": "#09101a",
        "bg2": "#0d1726",
        "card": "#0e1828",
        "border": "#1e324d",
        "borderSoft": "#16263b",
        "grid": "rgba(56, 189, 248, 0.08)",
        "pitch": "rgba(56, 189, 248, 0.16)",
        "fg": "#f1f5f9",
        "muted": "#94a3b8",
        "subtle": "#64748b",
        "primary": "#38bdf8",
        "primaryDeep": "#2563eb",
        "primarySoft": "rgba(56, 189, 248, 0.12)",
        "primaryBorder": "rgba(56, 189, 248, 0.38)",
        "gold": "#facc15",
        "emerald": "#34d399",
        "pillBg": "#0f1c2e",
        "shadow": "rgba(0, 0, 0, 0.45)",
    },
    "light": {
        "bg": "#f6f9fd",
        "bg2": "#edf4fc",
        "card": "#ffffff",
        "border": "#c9daee",
        "borderSoft": "#dce8f5",
        "grid": "rgba(2, 132, 199, 0.08)",
        "pitch": "rgba(2, 132, 199, 0.16)",
        "fg": "#0b1526",
        "muted": "#475569",
        "subtle": "#64748b",
        "primary": "#0284c7",
        "primaryDeep": "#1d4ed8",
        "primarySoft": "rgba(2, 132, 199, 0.10)",
        "primaryBorder": "rgba(2, 132, 199, 0.34)",
        "gold": "#d97706",
        "emerald": "#059669",
        "pillBg": "#f0f6fc",
        "shadow": "rgba(15, 23, 42, 0.14)",
    },
}

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"


def encode_sprite_png(src_path: Path, max_height: int = 230) -> tuple[str, int, int]:
    """Resize a studio Chill Guy sprite and return (data_uri, width, height)."""
    with Image.open(src_path) as im:
        im = im.convert("RGBA")
        bbox = im.getbbox()
        if bbox:
            im = im.crop(bbox)
        w, h = im.size
        scale = min(1.0, max_height / max(1, h))
        nw = max(1, int(round(w * scale)))
        nh = max(1, int(round(h * scale)))
        im = im.resize((nw, nh), Image.Resampling.LANCZOS)
        # Quantize cleanly with alpha preserved to keep SVG lightweight for GitHub
        quantized = im.quantize(colors=192, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
        buf = io.BytesIO()
        quantized.save(buf, format="PNG", optimize=True)
        b64 = base64.b64encode(buf.getvalue()).decode("ascii")
        return f"data:image/png;base64,{b64}", nw, nh


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )
