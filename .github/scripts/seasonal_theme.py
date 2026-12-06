#!/usr/bin/env python3
"""Generate seasonal dark and light animated SVGs for header, footer, and shared palettes.

Calendar seasons match egorthinks/git-bonsai (northern-hemisphere meteorological seasons):
  - spring: March - May (months 3..5)
  - summer: June - August (months 6..8)
  - autumn: September - November (months 9..11)
  - winter: December - February (months 12, 1, 2)
"""

from __future__ import annotations

import argparse
import os
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Dict

SEASONS = ("spring", "summer", "autumn", "winter")

SEASON_LABELS: Dict[str, str] = {
    "spring": "spring",
    "summer": "summer",
    "autumn": "autumn",
    "winter": "winter",
}

# Shared palettes used by header, footer, and github-stats SVGs.
SEASON_PALETTES: Dict[str, Dict[str, Dict[str, str]]] = {
    "spring": {
        "light": {
            "sky1": "#fffbfd",
            "sky2": "#fdf2f8",
            "sky3": "#f0fdf7",
            "border": "#f5d0e6",
            "text1": "#1e293b",
            "text2": "#9d174d",
            "text3": "#db2777",
            "meta": "#6b5563",
            "accent": "#ec4899",
            "accent2": "#10b981",
            "hill1": "#dcfce7",
            "hill2": "#bbf7d0",
            "hill3": "#a7f3d0",
            "branch": "#6d4c4d",
            "leaf": "#34d399",
            "blossom1": "#f472b6",
            "blossom2": "#f9a8d4",
            "blossom3": "#fbcfe8",
            "blossom_core": "#fff1f2",
            "glow": "#fbcfe8",
            "scrim": "#fffbfd",
            # Stats card tokens
            "stats_bg1": "#fffbfd",
            "stats_bg2": "#fdf2f8",
            "stats_border": "#f5d0e6",
            "stats_title": "#be185d",
            "stats_icon": "#db2777",
            "stats_text": "#3f3240",
            "stats_value": "#1f1622",
            "stats_ring_track": "#fce7f3",
            "stats_ring1": "#ec4899",
            "stats_ring2": "#10b981",
        },
        "dark": {
            "sky1": "#130f1a",
            "sky2": "#1d1427",
            "sky3": "#142024",
            "border": "#3b2646",
            "text1": "#fdf2f8",
            "text2": "#fbcfe8",
            "text3": "#f472b6",
            "meta": "#b99db3",
            "accent": "#f472b6",
            "accent2": "#6ee7b7",
            "hill1": "#1c2c29",
            "hill2": "#17372f",
            "hill3": "#144336",
            "branch": "#593e47",
            "leaf": "#34d399",
            "blossom1": "#ec4899",
            "blossom2": "#f472b6",
            "blossom3": "#fbcfe8",
            "blossom_core": "#ffe4e6",
            "glow": "#f472b6",
            "scrim": "#130f1a",
            # Stats card tokens
            "stats_bg1": "#15101e",
            "stats_bg2": "#1d1527",
            "stats_border": "#3b2646",
            "stats_title": "#f9a8d4",
            "stats_icon": "#f472b6",
            "stats_text": "#e5d5e3",
            "stats_value": "#fdf2f8",
            "stats_ring_track": "#2d1d38",
            "stats_ring1": "#f472b6",
            "stats_ring2": "#6ee7b7",
        },
    },
    "summer": {
        "light": {
            "sky1": "#fffef8",
            "sky2": "#fef9c3",
            "sky3": "#e0f2fe",
            "border": "#bae6fd",
            "text1": "#0f172a",
            "text2": "#0369a1",
            "text3": "#0d9488",
            "meta": "#52657a",
            "accent": "#f59e0b",
            "accent2": "#0d9488",
            "sun": "#fbbf24",
            "sun_halo": "#fde68a",
            "sea1": "#bae6fd",
            "sea2": "#7dd3fc",
            "sea3": "#5eead4",
            "island1": "#588b94",
            "island2": "#326e73",
            "bird": "#47697e",
            "shimmer": "#ffffff",
            "cloud": "#ffffff",
            "scrim": "#fffef8",
            # Stats card tokens
            "stats_bg1": "#fcfdff",
            "stats_bg2": "#f0f9ff",
            "stats_border": "#bae6fd",
            "stats_title": "#0369a1",
            "stats_icon": "#d97706",
            "stats_text": "#334155",
            "stats_value": "#0f172a",
            "stats_ring_track": "#e0f2fe",
            "stats_ring1": "#f59e0b",
            "stats_ring2": "#0d9488",
        },
        "dark": {
            "sky1": "#081220",
            "sky2": "#0c1e33",
            "sky3": "#0f2c33",
            "border": "#1b3d4c",
            "text1": "#f8fafc",
            "text2": "#fef3c7",
            "text3": "#2dd4bf",
            "meta": "#94b0be",
            "accent": "#fbbf24",
            "accent2": "#2dd4bf",
            "sun": "#fde68a",
            "sun_halo": "#fbbf24",
            "sea1": "#0f2d3e",
            "sea2": "#133d4b",
            "sea3": "#154f54",
            "island1": "#112633",
            "island2": "#0c1c28",
            "bird": "#94b0be",
            "shimmer": "#fde68a",
            "cloud": "#38bdf8",
            "scrim": "#081220",
            # Stats card tokens
            "stats_bg1": "#0a1626",
            "stats_bg2": "#0e2230",
            "stats_border": "#1b3d4c",
            "stats_title": "#fcd34d",
            "stats_icon": "#2dd4bf",
            "stats_text": "#dbe7ee",
            "stats_value": "#f8fafc",
            "stats_ring_track": "#153240",
            "stats_ring1": "#fbbf24",
            "stats_ring2": "#2dd4bf",
        },
    },
    "autumn": {
        "light": {
            "sky1": "#fffcf7",
            "sky2": "#fef3c7",
            "sky3": "#ffedd5",
            "border": "#fed7aa",
            "text1": "#27140d",
            "text2": "#9a3412",
            "text3": "#d97706",
            "meta": "#785745",
            "accent": "#ea580c",
            "accent2": "#d97706",
            "ridge1": "#fed7aa",
            "ridge2": "#fdba74",
            "ridge3": "#f59e0b",
            "branch": "#5c3626",
            "leaf1": "#dc2626",
            "leaf2": "#ea580c",
            "leaf3": "#f59e0b",
            "glow": "#fde68a",
            "scrim": "#fffcf7",
            # Stats card tokens
            "stats_bg1": "#fffcf7",
            "stats_bg2": "#fff7ed",
            "stats_border": "#fed7aa",
            "stats_title": "#c2410c",
            "stats_icon": "#ea580c",
            "stats_text": "#4a3226",
            "stats_value": "#27140d",
            "stats_ring_track": "#ffedd5",
            "stats_ring1": "#ea580c",
            "stats_ring2": "#f59e0b",
        },
        "dark": {
            "sky1": "#170f0e",
            "sky2": "#231513",
            "sky3": "#24181e",
            "border": "#4a2a21",
            "text1": "#fff7ed",
            "text2": "#fed7aa",
            "text3": "#fb923c",
            "meta": "#ba9a8c",
            "accent": "#fb923c",
            "accent2": "#fbbf24",
            "ridge1": "#361e1a",
            "ridge2": "#4a251b",
            "ridge3": "#61311c",
            "branch": "#523228",
            "leaf1": "#ef4444",
            "leaf2": "#f97316",
            "leaf3": "#fbbf24",
            "glow": "#f97316",
            "scrim": "#170f0e",
            # Stats card tokens
            "stats_bg1": "#1a1110",
            "stats_bg2": "#241614",
            "stats_border": "#4a2a21",
            "stats_title": "#fdba74",
            "stats_icon": "#fb923c",
            "stats_text": "#ead8cf",
            "stats_value": "#fff7ed",
            "stats_ring_track": "#38211b",
            "stats_ring1": "#f97316",
            "stats_ring2": "#fbbf24",
        },
    },
    "winter": {
        "light": {
            "sky1": "#f8fbff",
            "sky2": "#eef6ff",
            "sky3": "#dceeff",
            "border": "#bfd7f2",
            "text1": "#0f172a",
            "text2": "#1e40af",
            "text3": "#0284c7",
            "meta": "#556983",
            "accent": "#0284c7",
            "accent2": "#38bdf8",
            "aurora1": "#38bdf8",
            "aurora2": "#818cf8",
            "aurora3": "#2dd4bf",
            "mountain1": "#c8ddf5",
            "mountain2": "#b3ceec",
            "pine1": "#4c7091",
            "pine2": "#31516e",
            "pine_snow": "#f8fbff",
            "drift1": "#e5f1fc",
            "drift2": "#f2f8ff",
            "drift3": "#ffffff",
            "drift_rim": "#93c5fd",
            "snow": "#0284c7",
            "snow_bright": "#ffffff",
            "scrim": "#f8fbff",
            # Stats card tokens
            "stats_bg1": "#f8fbff",
            "stats_bg2": "#eff6ff",
            "stats_border": "#bfd7f2",
            "stats_title": "#0369a1",
            "stats_icon": "#0284c7",
            "stats_text": "#334155",
            "stats_value": "#0f172a",
            "stats_ring_track": "#dbeafe",
            "stats_ring1": "#0284c7",
            "stats_ring2": "#38bdf8",
        },
        "dark": {
            "sky1": "#07101e",
            "sky2": "#0c1b31",
            "sky3": "#102640",
            "border": "#1e3a5f",
            "text1": "#f8fafc",
            "text2": "#e0f2fe",
            "text3": "#7dd3fc",
            "meta": "#94afc9",
            "accent": "#38bdf8",
            "accent2": "#5eead4",
            "aurora1": "#38bdf8",
            "aurora2": "#2dd4bf",
            "aurora3": "#818cf8",
            "mountain1": "#132945",
            "mountain2": "#193557",
            "pine1": "#193855",
            "pine2": "#10273e",
            "pine_snow": "#bae6fd",
            "drift1": "#162f4b",
            "drift2": "#1d3b5c",
            "drift3": "#264a70",
            "drift_rim": "#7dd3fc",
            "snow": "#e0f2fe",
            "snow_bright": "#ffffff",
            "scrim": "#07101e",
            # Stats card tokens
            "stats_bg1": "#0a1526",
            "stats_bg2": "#0f1f38",
            "stats_border": "#1e3a5f",
            "stats_title": "#7dd3fc",
            "stats_icon": "#38bdf8",
            "stats_text": "#d8e6f3",
            "stats_value": "#f8fafc",
            "stats_ring_track": "#162b46",
            "stats_ring1": "#38bdf8",
            "stats_ring2": "#5eead4",
        },
    },
}


def season_from_date(d: date | None = None) -> str:
    """Map a calendar date to spring/summer/autumn/winter (same boundaries as git-bonsai)."""
    if d is None:
        d = datetime.now(timezone.utc).date()
    m = d.month
    if 3 <= m <= 5:
        return "spring"
    if 6 <= m <= 8:
        return "summer"
    if 9 <= m <= 11:
        return "autumn"
    return "winter"


def resolve_season(season: str | None = None, iso_date: str | None = None) -> str:
    if season and season.lower() != "auto":
        s = season.lower()
        if s not in SEASONS:
            raise ValueError(f"Unknown season '{season}'. Expected one of: {', '.join(SEASONS)}, auto.")
        return s
    if iso_date:
        return season_from_date(date.fromisoformat(iso_date))
    return season_from_date()


def _escape_xml(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


# ---------------------------------------------------------------------------
# Geometric helper motifs (pure SVG path builders)
# ---------------------------------------------------------------------------

def _pine_tree(cx: float, base_y: float, height: float, fill: str, snow_fill: str, show_snow: bool = True) -> str:
    """Clean layered conifer tree silhouette with soft snow cap on top tier."""
    w = height * 0.42
    t1_y = base_y - height
    t1_b = base_y - height * 0.56
    t2_y = base_y - height * 0.72
    t2_b = base_y - height * 0.28
    t3_y = base_y - height * 0.44
    t3_b = base_y

    parts = [
        f'<polygon points="{cx:.1f},{t1_y:.1f} {cx - w * 0.54:.1f},{t1_b:.1f} {cx + w * 0.54:.1f},{t1_b:.1f}" fill="{fill}"/>',
        f'<polygon points="{cx:.1f},{t2_y:.1f} {cx - w * 0.76:.1f},{t2_b:.1f} {cx + w * 0.76:.1f},{t2_b:.1f}" fill="{fill}"/>',
        f'<polygon points="{cx:.1f},{t3_y:.1f} {cx - w:.1f},{t3_b:.1f} {cx + w:.1f},{t3_b:.1f}" fill="{fill}"/>',
    ]
    if show_snow:
        cap_b = t1_y + (t1_b - t1_y) * 0.40
        cap_w = w * 0.24
        parts.append(
            f'<polygon points="{cx:.1f},{t1_y:.1f} {cx - cap_w:.1f},{cap_b:.1f} {cx:.1f},{cap_b - 1.6:.1f} {cx + cap_w:.1f},{cap_b:.1f}" fill="{snow_fill}" opacity="0.72"/>'
        )
    return "\n      ".join(parts)


def _snowflake_crystal(cx: float, cy: float, r: float, stroke: str, opacity: float = 0.8) -> str:
    """Delicate 6-point snowflake vector centered at (cx, cy)."""
    dx = r * 0.866
    dy = r * 0.5
    return (
        f'<g stroke="{stroke}" stroke-width="1.15" stroke-linecap="round" opacity="{opacity:.2f}">'
        f'<line x1="{cx:.1f}" y1="{cy - r:.1f}" x2="{cx:.1f}" y2="{cy + r:.1f}"/>'
        f'<line x1="{cx - dx:.1f}" y1="{cy - dy:.1f}" x2="{cx + dx:.1f}" y2="{cy + dy:.1f}"/>'
        f'<line x1="{cx - dx:.1f}" y1="{cy + dy:.1f}" x2="{cx + dx:.1f}" y2="{cy - dy:.1f}"/>'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 0.22:.1f}" fill="{stroke}" stroke="none"/>'
        f"</g>"
    )


def _sakura_flower(cx: float, cy: float, r: float, fill: str, core: str, rot: float = 0.0) -> str:
    """5-petal cherry blossom centered at (cx, cy)."""
    petals = []
    for i in range(5):
        angle = rot + i * 72
        petals.append(
            f'<ellipse cx="0" cy="{-r * 0.62:.1f}" rx="{r * 0.42:.1f}" ry="{r * 0.62:.1f}" '
            f'fill="{fill}" transform="rotate({angle:.1f})"/>'
        )
    petals.append(f'<circle cx="0" cy="0" r="{r * 0.28:.1f}" fill="{core}"/>')
    return f'<g transform="translate({cx:.1f},{cy:.1f})">{"".join(petals)}</g>'


def _spring_leaf(cx: float, cy: float, scale: float, fill: str, rot: float = 0.0) -> str:
    """Delicate pointed spring leaf accent along the sakura branch."""
    return (
        f'<path d="M 0,0 C 4,-4 9,-4 13,0 C 9,4 4,4 0,0 Z" fill="{fill}" opacity="0.65" '
        f'transform="translate({cx:.1f},{cy:.1f}) rotate({rot:.1f}) scale({scale:.2f})"/>'
    )


def _sakura_petal_path(scale: float = 1.0) -> str:
    """Single gently curved petal shape centered near origin."""
    s = scale
    return (
        f"M 0 {-5.2 * s:.2f} "
        f"C {3.2 * s:.2f} {-3.8 * s:.2f}, {3.6 * s:.2f} {1.8 * s:.2f}, 0 {4.8 * s:.2f} "
        f"C {-3.6 * s:.2f} {1.8 * s:.2f}, {-3.2 * s:.2f} {-3.8 * s:.2f}, 0 {-5.2 * s:.2f} Z"
    )


def _maple_leaf(cx: float, cy: float, scale: float, fill: str, rot: float = 0.0, opacity: float = 0.92) -> str:
    """Stylized 5-pointed Japanese maple leaf centered near (cx, cy)."""
    d = (
        "M 0,-10 L 2.2,-4.4 L 7.6,-6.2 L 4.6,-1.2 L 9.4,1.8 "
        "L 3.4,2.8 L 4.4,6.4 L 0.6,4.4 L 0.5,9.5 L -0.5,9.5 "
        "L -0.6,4.4 L -4.4,6.4 L -3.4,2.8 L -9.4,1.8 L -4.6,-1.2 "
        "L -7.6,-6.2 L -2.2,-4.4 Z"
    )
    return (
        f'<path d="{d}" fill="{fill}" opacity="{opacity:.2f}" '
        f'transform="translate({cx:.1f},{cy:.1f}) rotate({rot:.1f}) scale({scale:.2f})"/>'
    )


# ---------------------------------------------------------------------------
# Header renderers per season (850 x 156)
# All animated particles are placed at natural mid-air scenic positions so both
# live CSS animations AND prefers-reduced-motion / static views look composed.
# ---------------------------------------------------------------------------

def _header_scene_winter(p: Dict[str, str], theme: str, prefix: str) -> tuple[str, str, str]:
    is_dark = theme == "dark"
    defs = f"""    <linearGradient id="{prefix}-aurora" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{p['aurora1']}" stop-opacity="0"/>
      <stop offset="32%" stop-color="{p['aurora1']}" stop-opacity="{'0.28' if is_dark else '0.15'}"/>
      <stop offset="65%" stop-color="{p['aurora2']}" stop-opacity="{'0.24' if is_dark else '0.13'}"/>
      <stop offset="100%" stop-color="{p['aurora3']}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="{prefix}-moon" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{'#e0f2fe' if is_dark else '#ffffff'}" stop-opacity="{'0.28' if is_dark else '0.85'}"/>
      <stop offset="55%" stop-color="{p['accent2']}" stop-opacity="{'0.08' if is_dark else '0.08'}"/>
      <stop offset="100%" stop-color="{p['accent']}" stop-opacity="0"/>
    </radialGradient>"""

    css = """    @keyframes snowFallA {
      0% { transform: translate(12px, -58px); opacity: 0; }
      16% { opacity: 0.92; }
      50% { transform: translate(-2px, 0px); opacity: 0.88; }
      84% { opacity: 0.72; }
      100% { transform: translate(-18px, 64px); opacity: 0; }
    }
    @keyframes snowFallB {
      0% { transform: translate(-8px, -54px); opacity: 0; }
      18% { opacity: 0.78; }
      50% { transform: translate(6px, 0px); opacity: 0.72; }
      84% { opacity: 0.56; }
      100% { transform: translate(-10px, 62px); opacity: 0; }
    }
    @keyframes auroraWave {
      0%, 100% { transform: translateY(0px) scaleY(1); opacity: 0.88; }
      50% { transform: translateY(-4px) scaleY(1.06); opacity: 1; }
    }
    .aurora { transform-box: fill-box; transform-origin: center; animation: auroraWave 8.5s ease-in-out infinite; }
    .snow-a { animation: snowFallA 7.6s linear infinite; }
    .snow-b { animation: snowFallB 9.8s linear infinite; }
    .snow-c { animation: snowFallA 12.2s linear infinite; }"""

    crystals = [
        (548, 36, 4.4, "snow-a", "-1.2s"),
        (686, 44, 4.8, "snow-b", "-4.6s"),
        (792, 62, 4.0, "snow-a", "-6.0s"),
        (626, 86, 3.6, "snow-c", "-8.5s"),
    ]
    dots = [
        (465, 28, 1.5, 0.42, "snow-c", "-2.4s"),
        (512, 68, 1.8, 0.50, "snow-b", "-6.8s"),
        (582, 54, 2.2, 0.70, "snow-a", "-5.0s"),
        (648, 26, 1.6, 0.54, "snow-c", "-1.7s"),
        (666, 76, 2.3, 0.76, "snow-a", "-0.6s"),
        (722, 34, 1.9, 0.62, "snow-b", "-7.9s"),
        (758, 72, 2.5, 0.80, "snow-a", "-3.9s"),
        (820, 44, 1.8, 0.60, "snow-b", "-5.7s"),
        (430, 96, 1.4, 0.36, "snow-b", "-9.2s"),
        (295, 26, 1.4, 0.30, "snow-c", "-3.3s"),
        (165, 34, 1.3, 0.26, "snow-b", "-7.1s"),
    ]
    snow_color = p["snow"]
    crystal_markup = "\n      ".join(
        f'<g class="{cls}" style="animation-delay: {delay};">{_snowflake_crystal(x, y, r, snow_color, 0.78 if is_dark else 0.56)}</g>'
        for x, y, r, cls, delay in crystals
    )
    dot_markup = "\n      ".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{p["snow_bright"] if is_dark else p["snow"]}" '
        f'opacity="{op if is_dark else op * 0.62:.2f}" class="{cls}" style="animation-delay: {delay};"/>'
        for x, y, r, op, cls, delay in dots
    )

    stars = ""
    if is_dark:
        stars = """    <g fill="#e0f2fe" opacity="0.52">
      <circle cx="536" cy="22" r="1.2"/>
      <circle cx="612" cy="18" r="1.4"/>
      <circle cx="672" cy="30" r="1.0"/>
      <circle cx="744" cy="20" r="1.4"/>
      <circle cx="814" cy="30" r="1.1"/>
      <circle cx="574" cy="44" r="0.9"/>
    </g>"""

    pines = "\n      ".join([
        _pine_tree(606, 130, 38, p["pine1"], p["pine_snow"]),
        _pine_tree(650, 128, 56, p["pine2"], p["pine_snow"]),
        _pine_tree(694, 129, 44, p["pine1"], p["pine_snow"]),
        _pine_tree(744, 125, 68, p["pine2"], p["pine_snow"]),
        _pine_tree(796, 127, 50, p["pine1"], p["pine_snow"]),
        _pine_tree(832, 130, 36, p["pine2"], p["pine_snow"]),
    ])

    body = f"""    <!-- Celestial glow & aurora ribbon -->
    <circle cx="748" cy="44" r="64" fill="url(#{prefix}-moon)"/>
    <g class="aurora">
      <path d="M 415 58 Q 525 18 640 44 T 860 22 L 860 66 Q 740 86 630 68 T 415 84 Z" fill="url(#{prefix}-aurora)"/>
      <path d="M 485 38 Q 605 6 725 32 T 860 12 L 860 44 Q 735 58 615 44 T 485 58 Z" fill="url(#{prefix}-aurora)" opacity="0.65"/>
    </g>
{stars}
    <!-- Distant frosted mountain peaks -->
    <path d="M 470 138 L 560 72 L 628 110 L 705 56 L 788 106 L 855 68 L 855 156 L 470 156 Z" fill="{p['mountain1']}" opacity="{'0.72' if is_dark else '0.58'}"/>
    <path d="M 548 140 L 635 82 L 702 116 L 782 64 L 855 112 L 855 156 L 548 156 Z" fill="{p['mountain2']}" opacity="{'0.78' if is_dark else '0.52'}"/>

    <!-- Frosted pine treeline -->
    <g>
      {pines}
    </g>

    <!-- Sculpted layered snowdrifts -->
    <path d="M 0 134 C 145 124, 280 140, 445 126 C 605 112, 725 112, 850 124 L 850 156 L 0 156 Z" fill="{p['drift1']}"/>
    <path d="M 0 142 C 180 132, 330 147, 520 134 C 660 124, 765 126, 850 136 L 850 156 L 0 156 Z" fill="{p['drift2']}"/>
    <path d="M 0 149 C 220 142, 420 152, 640 141 C 740 136, 805 140, 850 145 L 850 156 L 0 156 Z" fill="{p['drift3']}" opacity="{'0.88' if is_dark else '0.96'}"/>
    <path d="M 0 134 C 145 124, 280 140, 445 126 C 605 112, 725 112, 850 124" fill="none" stroke="{p['drift_rim']}" stroke-width="1" opacity="0.45"/>

    <!-- Animated snowfall (naturally composed at rest) -->
    <g>
      {crystal_markup}
      {dot_markup}
    </g>"""

    return defs, css, body


def _header_scene_spring(p: Dict[str, str], theme: str, prefix: str) -> tuple[str, str, str]:
    is_dark = theme == "dark"
    defs = f"""    <radialGradient id="{prefix}-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{p['glow']}" stop-opacity="{'0.24' if is_dark else '0.52'}"/>
      <stop offset="100%" stop-color="{p['glow']}" stop-opacity="0"/>
    </radialGradient>"""

    css = """    @keyframes petalDriftA {
      0% { transform: translate(28px, -36px) rotate(-45deg); opacity: 0; }
      18% { opacity: 0.9; }
      50% { transform: translate(0px, 0px) rotate(35deg); opacity: 0.88; }
      84% { opacity: 0.65; }
      100% { transform: translate(-44px, 46px) rotate(145deg); opacity: 0; }
    }
    @keyframes petalDriftB {
      0% { transform: translate(22px, -32px) rotate(30deg); opacity: 0; }
      20% { opacity: 0.82; }
      50% { transform: translate(0px, 0px) rotate(-30deg); opacity: 0.80; }
      86% { opacity: 0.56; }
      100% { transform: translate(-36px, 44px) rotate(-135deg); opacity: 0; }
    }
    @keyframes branchSway {
      0%, 100% { transform: rotate(0deg); }
      50% { transform: rotate(1.1deg); }
    }
    .branch { transform-origin: 850px 14px; animation: branchSway 6.5s ease-in-out infinite; }
    .petal-a { animation: petalDriftA 8.2s ease-in-out infinite; }
    .petal-b { animation: petalDriftB 9.8s ease-in-out infinite; }"""

    leaves = "\n      ".join([
        _spring_leaf(780, 32, 0.9, p["leaf"], -32),
        _spring_leaf(704, 42, 0.85, p["leaf"], 148),
        _spring_leaf(658, 48, 0.8, p["leaf"], -24),
        _spring_leaf(742, 54, 0.85, p["leaf"], 125),
    ])

    blossoms = "\n      ".join([
        _sakura_flower(792, 34, 11.5, p["blossom1"], p["blossom_core"], 12),
        _sakura_flower(754, 46, 13.0, p["blossom2"], p["blossom_core"], 38),
        _sakura_flower(714, 38, 10.0, p["blossom3"], p["blossom_core"], 5),
        _sakura_flower(674, 52, 12.0, p["blossom2"], p["blossom_core"], 26),
        _sakura_flower(630, 44, 9.5, p["blossom1"], p["blossom_core"], 52),
        _sakura_flower(600, 60, 8.2, p["blossom3"], p["blossom_core"], 18),
        _sakura_flower(732, 68, 9.4, p["blossom1"], p["blossom_core"], 44),
        _sakura_flower(824, 52, 10.5, p["blossom3"], p["blossom_core"], 30),
        _sakura_flower(772, 22, 8.0, p["blossom3"], p["blossom_core"], 60),
    ])

    petal_d = _sakura_petal_path(0.95)
    petal_d_sm = _sakura_petal_path(0.72)
    petals = [
        (764, 88, 25, petal_d, p["blossom2"], "petal-a", "-0.8s"),
        (706, 98, -32, petal_d_sm, p["blossom1"], "petal-b", "-3.4s"),
        (650, 84, 48, petal_d, p["blossom3"], "petal-a", "-5.6s"),
        (586, 96, -18, petal_d_sm, p["blossom2"], "petal-b", "-2.1s"),
        (536, 72, 38, petal_d_sm, p["blossom1"], "petal-a", "-6.9s"),
        (812, 92, -40, petal_d, p["blossom3"], "petal-b", "-4.7s"),
        (488, 108, 15, petal_d_sm, p["blossom2"], "petal-b", "-8.1s"),
        (676, 114, -26, petal_d_sm, p["blossom1"], "petal-a", "-1.9s"),
    ]
    petal_markup = "\n      ".join(
        f'<g transform="translate({x},{y})"><g class="{cls}" style="animation-delay: {delay};">'
        f'<path d="{d}" fill="{c}" opacity="0.86" transform="rotate({rot})"/></g></g>'
        for x, y, rot, d, c, cls, delay in petals
    )

    body = f"""    <!-- Soft blossom sun/moon glow -->
    <circle cx="728" cy="54" r="78" fill="url(#{prefix}-glow)"/>

    <!-- Rolling spring meadow hills -->
    <path d="M 0 132 C 165 118, 310 138, 490 120 C 645 104, 755 108, 850 118 L 850 156 L 0 156 Z" fill="{p['hill1']}" opacity="{'0.88' if is_dark else '0.88'}"/>
    <path d="M 0 142 C 210 130, 390 146, 585 130 C 710 120, 790 124, 850 132 L 850 156 L 0 156 Z" fill="{p['hill2']}" opacity="{'0.90' if is_dark else '0.82'}"/>
    <path d="M 0 150 C 260 140, 480 152, 705 140 C 775 136, 820 139, 850 143 L 850 156 L 0 156 Z" fill="{p['hill3']}" opacity="{'0.85' if is_dark else '0.72'}"/>

    <!-- Arching sakura branch with fresh leaves & blossom clusters -->
    <g class="branch">
      <path d="M 856 12 C 798 22, 742 42, 682 48 C 642 52, 614 54, 586 64" fill="none" stroke="{p['branch']}" stroke-width="3.6" stroke-linecap="round"/>
      <path d="M 768 32 C 745 46, 738 58, 728 72" fill="none" stroke="{p['branch']}" stroke-width="2.1" stroke-linecap="round"/>
      <path d="M 712 44 C 686 38, 666 30, 646 28" fill="none" stroke="{p['branch']}" stroke-width="1.8" stroke-linecap="round"/>
      <path d="M 808 24 C 818 36, 822 46, 830 56" fill="none" stroke="{p['branch']}" stroke-width="1.8" stroke-linecap="round"/>
      {leaves}
      {blossoms}
    </g>

    <!-- Drifting sakura petals (naturally composed at rest) -->
    <g>
      {petal_markup}
    </g>"""

    return defs, css, body


def _header_scene_summer(p: Dict[str, str], theme: str, prefix: str) -> tuple[str, str, str]:
    is_dark = theme == "dark"
    defs = f"""    <radialGradient id="{prefix}-sun" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{p['sun']}" stop-opacity="{'0.34' if is_dark else '0.48'}"/>
      <stop offset="55%" stop-color="{p['sun_halo']}" stop-opacity="{'0.14' if is_dark else '0.22'}"/>
      <stop offset="100%" stop-color="{p['sun_halo']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="{prefix}-sea" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{p['sea1']}"/>
      <stop offset="55%" stop-color="{p['sea2']}"/>
      <stop offset="100%" stop-color="{p['sea3']}"/>
    </linearGradient>"""

    css = """    @keyframes sunPulse {
      0%, 100% { transform: scale(1); opacity: 0.85; }
      50% { transform: scale(1.08); opacity: 1; }
    }
    @keyframes fireflyFloat {
      0%, 100% { transform: translate(0px, 0px) scale(0.92); opacity: 0.35; }
      45% { transform: translate(8px, -11px) scale(1.22); opacity: 0.95; }
      75% { transform: translate(-5px, -6px) scale(1.05); opacity: 0.68; }
    }
    @keyframes shimmerSlide {
      0%, 100% { transform: translateX(0px); opacity: 0.48; }
      50% { transform: translateX(8px); opacity: 0.85; }
    }
    .sun-halo { transform-box: fill-box; transform-origin: center; animation: sunPulse 5.2s ease-in-out infinite; }
    .ff { transform-box: fill-box; transform-origin: center; animation: fireflyFloat 5.6s ease-in-out infinite; }
    .shimmer { animation: shimmerSlide 4.4s ease-in-out infinite; }"""

    if is_dark:
        celestial = f"""    <!-- Crescent moon & warm summer stars -->
    <circle cx="748" cy="48" r="66" fill="url(#{prefix}-sun)" class="sun-halo"/>
    <path d="M 754 28 A 20 20 0 1 0 768 62 A 16 16 0 1 1 754 28 Z" fill="{p['sun']}"/>
    <g fill="#fef3c7" opacity="0.6">
      <circle cx="548" cy="24" r="1.2"/>
      <circle cx="628" cy="36" r="1.4"/>
      <circle cx="688" cy="20" r="1.1"/>
      <circle cx="808" cy="30" r="1.3"/>
      <circle cx="592" cy="56" r="1.0"/>
    </g>"""
    else:
        celestial = f"""    <!-- Radiant summer sun, clouds & distant gulls -->
    <circle cx="748" cy="48" r="70" fill="url(#{prefix}-sun)" class="sun-halo"/>
    <circle cx="748" cy="48" r="22" fill="{p['sun']}" opacity="0.92"/>
    <circle cx="748" cy="48" r="32" fill="none" stroke="{p['sun']}" stroke-width="1.2" opacity="0.32"/>
    <g fill="{p['cloud']}" opacity="0.80">
      <path d="M 556 46 Q 568 34 584 38 Q 596 28 614 36 Q 628 36 632 46 Z"/>
      <path d="M 662 66 Q 672 58 684 61 Q 694 54 708 60 Q 716 61 719 66 Z" opacity="0.72"/>
    </g>
    <g fill="none" stroke="{p['bird']}" stroke-width="1.2" stroke-linecap="round" opacity="0.52">
      <path d="M 642 36 Q 646 31 650 36 Q 654 31 658 36"/>
      <path d="M 668 28 Q 671 24 674 28 Q 677 24 680 28"/>
    </g>"""

    fireflies = [
        (560, 96, 2.3, "0s"),
        (615, 78, 2.0, "-1.4s"),
        (668, 92, 2.5, "-2.8s"),
        (718, 80, 1.9, "-4.1s"),
        (792, 86, 2.2, "-1.9s"),
        (825, 68, 1.8, "-3.5s"),
        (515, 108, 1.7, "-0.9s"),
    ]
    ff_markup = "\n      ".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{p["accent"]}" opacity="0.82" class="ff" style="animation-delay: {delay};"/>'
        for x, y, r, delay in fireflies
    )

    body = f"""{celestial}
    <!-- Distant coastal headland -->
    <path d="M 540 120 C 590 100, 640 98, 695 110 C 745 100, 805 92, 850 104 L 850 124 L 540 124 Z" fill="{p['island1']}" opacity="{'0.72' if is_dark else '0.38'}"/>
    <path d="M 655 122 C 708 106, 770 102, 850 112 L 850 124 L 655 124 Z" fill="{p['island2']}" opacity="{'0.85' if is_dark else '0.46'}"/>

    <!-- Calm horizon sea plane -->
    <rect x="0" y="120" width="850" height="36" fill="url(#{prefix}-sea)"/>
    <line x1="0" y1="120.5" x2="850" y2="120.5" stroke="{p['shimmer']}" stroke-width="1" opacity="{'0.22' if is_dark else '0.68'}"/>

    <!-- Water light shimmer bars -->
    <g fill="{p['shimmer']}" class="shimmer">
      <rect x="708" y="126" width="76" height="2.4" rx="1.2" opacity="0.65"/>
      <rect x="722" y="133" width="52" height="2.0" rx="1.0" opacity="0.50"/>
      <rect x="698" y="140" width="66" height="1.8" rx="0.9" opacity="0.38"/>
      <rect x="734" y="146" width="38" height="1.6" rx="0.8" opacity="0.30"/>
      <rect x="520" y="135" width="44" height="1.6" rx="0.8" opacity="0.24"/>
      <rect x="330" y="142" width="54" height="1.6" rx="0.8" opacity="0.20"/>
      <rect x="120" y="136" width="42" height="1.6" rx="0.8" opacity="0.18"/>
    </g>

    <!-- Warm summer motes / fireflies -->
    <g>
      {ff_markup}
    </g>"""

    return defs, css, body


def _header_scene_autumn(p: Dict[str, str], theme: str, prefix: str) -> tuple[str, str, str]:
    is_dark = theme == "dark"
    defs = f"""    <radialGradient id="{prefix}-dusk" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{p['glow']}" stop-opacity="{'0.28' if is_dark else '0.65'}"/>
      <stop offset="100%" stop-color="{p['glow']}" stop-opacity="0"/>
    </radialGradient>"""

    css = """    @keyframes leafFallA {
      0% { transform: translate(26px, -36px) rotate(-40deg); opacity: 0; }
      18% { opacity: 0.92; }
      50% { transform: translate(0px, 0px) rotate(32deg); opacity: 0.88; }
      84% { opacity: 0.65; }
      100% { transform: translate(-42px, 46px) rotate(130deg); opacity: 0; }
    }
    @keyframes leafFallB {
      0% { transform: translate(20px, -32px) rotate(24deg); opacity: 0; }
      18% { opacity: 0.86; }
      50% { transform: translate(0px, 0px) rotate(-28deg); opacity: 0.82; }
      86% { opacity: 0.56; }
      100% { transform: translate(-34px, 44px) rotate(-125deg); opacity: 0; }
    }
    @keyframes twigSway {
      0%, 100% { transform: rotate(0deg); }
      50% { transform: rotate(1.0deg); }
    }
    .twig { transform-origin: 850px 14px; animation: twigSway 7s ease-in-out infinite; }
    .leaf-a { animation: leafFallA 8.8s ease-in-out infinite; }
    .leaf-b { animation: leafFallB 10.6s ease-in-out infinite; }"""

    branch_leaves = "\n      ".join([
        _maple_leaf(804, 28, 1.28, p["leaf1"], -18),
        _maple_leaf(770, 36, 1.12, p["leaf3"], 28),
        _maple_leaf(742, 46, 1.32, p["leaf2"], 16),
        _maple_leaf(704, 34, 1.14, p["leaf3"], -32),
        _maple_leaf(672, 48, 1.24, p["leaf1"], 12),
        _maple_leaf(638, 40, 1.05, p["leaf2"], -42),
        _maple_leaf(604, 54, 0.96, p["leaf3"], -16),
        _maple_leaf(724, 66, 1.06, p["leaf1"], 44),
        _maple_leaf(830, 48, 1.16, p["leaf2"], 32),
        _maple_leaf(786, 52, 0.94, p["leaf1"], -26),
    ])

    falling = [
        (766, 92, 0.72, 22, p["leaf1"], "leaf-a", "-1.1s"),
        (706, 102, 0.66, -34, p["leaf3"], "leaf-b", "-4.2s"),
        (648, 86, 0.76, 40, p["leaf2"], "leaf-a", "-6.4s"),
        (586, 98, 0.60, -18, p["leaf1"], "leaf-b", "-2.5s"),
        (534, 74, 0.56, 30, p["leaf3"], "leaf-a", "-7.6s"),
        (816, 96, 0.68, -42, p["leaf2"], "leaf-b", "-5.1s"),
        (484, 110, 0.54, 18, p["leaf2"], "leaf-b", "-9.0s"),
    ]
    falling_markup = "\n      ".join(
        f'<g transform="translate({x},{y})"><g class="{cls}" style="animation-delay: {delay};">{_maple_leaf(0, 0, s, c, rot, 0.88)}</g></g>'
        for x, y, s, rot, c, cls, delay in falling
    )

    body = f"""    <!-- Warm harvest dusk sun glow -->
    <circle cx="736" cy="96" r="76" fill="url(#{prefix}-dusk)"/>

    <!-- Layered misty autumn mountain ridges -->
    <path d="M 0 136 C 170 124, 340 138, 510 116 C 630 100, 745 96, 850 112 L 850 156 L 0 156 Z" fill="{p['ridge1']}" opacity="{'0.92' if is_dark else '0.78'}"/>
    <path d="M 0 144 C 210 132, 410 146, 600 124 C 715 112, 795 114, 850 124 L 850 156 L 0 156 Z" fill="{p['ridge2']}" opacity="{'0.92' if is_dark else '0.68'}"/>
    <path d="M 0 150 C 260 142, 490 151, 700 138 C 775 134, 820 138, 850 142 L 850 156 L 0 156 Z" fill="{p['ridge3']}" opacity="{'0.82' if is_dark else '0.45'}"/>

    <!-- Arching maple branch -->
    <g class="twig">
      <path d="M 856 12 C 798 22, 738 40, 678 46 C 640 50, 616 52, 592 58" fill="none" stroke="{p['branch']}" stroke-width="3.5" stroke-linecap="round"/>
      <path d="M 760 32 C 742 46, 734 56, 724 68" fill="none" stroke="{p['branch']}" stroke-width="2.0" stroke-linecap="round"/>
      <path d="M 702 42 C 678 36, 658 30, 638 28" fill="none" stroke="{p['branch']}" stroke-width="1.8" stroke-linecap="round"/>
      <path d="M 808 24 C 818 36, 824 44, 832 52" fill="none" stroke="{p['branch']}" stroke-width="1.8" stroke-linecap="round"/>
      {branch_leaves}
    </g>

    <!-- Tumbling maple leaves (naturally composed at rest) -->
    <g>
      {falling_markup}
    </g>"""

    return defs, css, body


def render_header_svg(
    season: str,
    theme: str,
    username: str = "savitar393",
    display_name: str = "Rafah Taqy",
) -> str:
    p = SEASON_PALETTES[season][theme]
    prefix = f"hdr-{season}-{theme}"
    season_label = SEASON_LABELS[season]

    if season == "winter":
        scene_defs, scene_css, scene_body = _header_scene_winter(p, theme, prefix)
    elif season == "spring":
        scene_defs, scene_css, scene_body = _header_scene_spring(p, theme, prefix)
    elif season == "summer":
        scene_defs, scene_css, scene_body = _header_scene_summer(p, theme, prefix)
    else:
        scene_defs, scene_css, scene_body = _header_scene_autumn(p, theme, prefix)

    safe_user = _escape_xml(username)
    safe_name = _escape_xml(display_name)
    greeting = f"Hello, I'm {safe_name}!"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 156" width="850" height="156" role="img" aria-label="{greeting} ({season_label} theme)">
  <title>{greeting}</title>
  <defs>
    <linearGradient id="{prefix}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{p['sky1']}"/>
      <stop offset="55%" stop-color="{p['sky2']}"/>
      <stop offset="100%" stop-color="{p['sky3']}"/>
    </linearGradient>
    <linearGradient id="{prefix}-text" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{p['text1']}"/>
      <stop offset="68%" stop-color="{p['text2']}"/>
      <stop offset="100%" stop-color="{p['text3']}"/>
    </linearGradient>
    <linearGradient id="{prefix}-scrim" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{p['scrim']}" stop-opacity="0.72"/>
      <stop offset="72%" stop-color="{p['scrim']}" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="{p['scrim']}" stop-opacity="0"/>
    </linearGradient>
{scene_defs}
    <clipPath id="{prefix}-clip">
      <rect x="0.5" y="0.5" width="849" height="155" rx="16"/>
    </clipPath>
  </defs>
  <style>
    @keyframes blink {{
      0%, 49% {{ opacity: 1; }}
      50%, 100% {{ opacity: 0; }}
    }}
    @keyframes pulseDot {{
      0%, 100% {{ opacity: 0.95; transform: scale(1); }}
      50% {{ opacity: 0.48; transform: scale(1.26); }}
    }}
{scene_css}
    .cursor {{ animation: blink 1.1s step-end infinite; }}
    .pulse {{ transform-box: fill-box; transform-origin: center; animation: pulseDot 2.8s ease-in-out infinite; }}
    @media (prefers-reduced-motion: reduce) {{
      .cursor, .pulse, .aurora, .snow-a, .snow-b, .snow-c,
      .branch, .petal-a, .petal-b, .sun-halo, .ff, .shimmer,
      .twig, .leaf-a, .leaf-b {{ animation: none; }}
    }}
  </style>

  <g clip-path="url(#{prefix}-clip)">
    <rect x="0.5" y="0.5" width="849" height="155" rx="16" fill="url(#{prefix}-bg)"/>

{scene_body}

    <!-- Subtle readability scrim behind left typography -->
    <rect x="0" y="0" width="520" height="128" fill="url(#{prefix}-scrim)"/>

    <!-- Greeting -->
    <g transform="translate(36, 0)">
      <circle cx="6" cy="40" r="4" fill="{p['accent']}" class="pulse"/>
      <text x="18" y="44.5" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="12.5" font-weight="600" fill="{p['meta']}" letter-spacing="0.35">@{safe_user} <tspan opacity="0.55">&#183;</tspan> {season_label}</text>

      <text x="0" y="95" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="37" font-weight="700" fill="url(#{prefix}-text)" letter-spacing="-0.65">{greeting}<tspan dx="5" fill="{p['accent']}" font-weight="300" class="cursor">|</tspan></text>
    </g>
  </g>

  <rect x="0.5" y="0.5" width="849" height="155" rx="16" fill="none" stroke="{p['border']}" stroke-width="1"/>
</svg>
"""


# ---------------------------------------------------------------------------
# Footer renderers per season (850 x 64)
# ---------------------------------------------------------------------------

def render_footer_svg(season: str, theme: str) -> str:
    p = SEASON_PALETTES[season][theme]
    prefix = f"ftr-{season}-{theme}"
    is_dark = theme == "dark"

    if season == "winter":
        pines = "\n      ".join([
            _pine_tree(44, 52, 38, p["pine2"], p["pine_snow"]),
            _pine_tree(74, 54, 28, p["pine1"], p["pine_snow"]),
            _pine_tree(764, 54, 30, p["pine1"], p["pine_snow"]),
            _pine_tree(796, 52, 42, p["pine2"], p["pine_snow"]),
            _pine_tree(824, 54, 28, p["pine1"], p["pine_snow"]),
        ])
        flakes = "\n      ".join(
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{p["snow_bright"] if is_dark else p["snow"]}" '
            f'opacity="{op if is_dark else op * 0.62:.2f}" class="ffall" style="animation-delay: {d};"/>'
            for x, y, r, op, d in [
                (148, 20, 1.7, 0.72, "-0.8s"),
                (268, 28, 1.4, 0.56, "-2.6s"),
                (398, 18, 2.0, 0.78, "-1.4s"),
                (524, 26, 1.5, 0.62, "-3.9s"),
                (645, 19, 1.9, 0.76, "-0.3s"),
                (715, 29, 1.5, 0.60, "-2.1s"),
            ]
        )
        css = """    @keyframes fSnow {
      0% { transform: translate(6px, -22px); opacity: 0; }
      20% { opacity: 0.85; }
      50% { transform: translate(0px, 0px); opacity: 0.82; }
      100% { transform: translate(-10px, 28px); opacity: 0; }
    }
    .ffall { animation: fSnow 6.4s linear infinite; }"""
        scene = f"""    <g>
      {pines}
    </g>
    <path d="M 0 43 C 160 32, 310 47, 480 37 C 630 29, 740 35, 850 43 L 850 64 L 0 64 Z" fill="{p['drift1']}"/>
    <path d="M 0 50 C 210 41, 410 54, 620 44 C 735 39, 800 42, 850 48 L 850 64 L 0 64 Z" fill="{p['drift2']}"/>
    <path d="M 0 56 C 240 50, 470 59, 700 51 C 770 48, 815 50, 850 54 L 850 64 L 0 64 Z" fill="{p['drift3']}" opacity="{'0.86' if is_dark else '0.96'}"/>
    <path d="M 0 43 C 160 32, 310 47, 480 37 C 630 29, 740 35, 850 43" fill="none" stroke="{p['drift_rim']}" stroke-width="1" opacity="0.45"/>
    <g>
      {flakes}
    </g>"""

    elif season == "spring":
        petal_d = _sakura_petal_path(0.72)
        flowers = "\n      ".join([
            _sakura_flower(58, 44, 7.2, p["blossom2"], p["blossom_core"], 15),
            _sakura_flower(96, 50, 5.8, p["blossom3"], p["blossom_core"], 42),
            _sakura_flower(756, 48, 6.4, p["blossom1"], p["blossom_core"], 25),
            _sakura_flower(798, 42, 7.6, p["blossom2"], p["blossom_core"], 8),
        ])
        drifters = "\n      ".join(
            f'<g transform="translate({x},{y})"><g class="fpetal" style="animation-delay: {d};">'
            f'<path d="{petal_d}" fill="{c}" opacity="0.86" transform="rotate({rot})"/></g></g>'
            for x, y, rot, c, d in [
                (210, 22, 24, p["blossom2"], "-0.6s"),
                (370, 18, -30, p["blossom1"], "-2.9s"),
                (540, 24, 38, p["blossom3"], "-1.5s"),
                (688, 19, -22, p["blossom2"], "-4.1s"),
            ]
        )
        css = """    @keyframes fPetal {
      0% { transform: translate(16px, -20px) rotate(-35deg); opacity: 0; }
      22% { opacity: 0.88; }
      50% { transform: translate(0px, 0px) rotate(25deg); opacity: 0.86; }
      100% { transform: translate(-24px, 26px) rotate(130deg); opacity: 0; }
    }
    .fpetal { animation: fPetal 6.8s ease-in-out infinite; }"""
        scene = f"""    <path d="M 0 38 C 175 24, 340 44, 525 30 C 670 20, 765 26, 850 36 L 850 64 L 0 64 Z" fill="{p['hill1']}"/>
    <path d="M 0 47 C 215 37, 420 51, 635 39 C 740 34, 800 38, 850 44 L 850 64 L 0 64 Z" fill="{p['hill2']}"/>
    <path d="M 0 55 C 260 49, 490 58, 710 49 C 775 46, 820 49, 850 52 L 850 64 L 0 64 Z" fill="{p['hill3']}" opacity="{'0.85' if is_dark else '0.78'}"/>
    <g>
      {flowers}
    </g>
    <g>
      {drifters}
    </g>"""

    elif season == "summer":
        css = """    @keyframes fShimmer {
      0%, 100% { transform: translateX(0px); opacity: 0.45; }
      50% { transform: translateX(8px); opacity: 0.85; }
    }
    @keyframes fFirefly {
      0%, 100% { transform: translateY(0px) scale(0.92); opacity: 0.40; }
      50% { transform: translateY(-6px) scale(1.2); opacity: 0.95; }
    }
    .fshim { animation: fShimmer 4.5s ease-in-out infinite; }
    .fff { transform-box: fill-box; transform-origin: center; animation: fFirefly 4.8s ease-in-out infinite; }"""
        scene = f"""    <path d="M 0 28 C 120 18, 220 20, 315 28 L 0 28 Z" fill="{p['island1']}" opacity="{'0.65' if is_dark else '0.36'}"/>
    <path d="M 600 28 C 690 14, 775 14, 850 26 L 850 28 Z" fill="{p['island2']}" opacity="{'0.78' if is_dark else '0.42'}"/>
    <rect x="0" y="28" width="850" height="36" fill="url(#{prefix}-bg-sea)"/>
    <line x1="0" y1="28.5" x2="850" y2="28.5" stroke="{p['shimmer']}" stroke-width="1" opacity="{'0.25' if is_dark else '0.72'}"/>
    <g fill="{p['shimmer']}" class="fshim">
      <rect x="365" y="36" width="120" height="2.4" rx="1.2" opacity="0.62"/>
      <rect x="388" y="44" width="76" height="2.0" rx="1.0" opacity="0.48"/>
      <rect x="404" y="52" width="44" height="1.8" rx="0.9" opacity="0.34"/>
      <rect x="130" y="42" width="56" height="1.8" rx="0.9" opacity="0.28"/>
      <rect x="660" y="40" width="64" height="1.8" rx="0.9" opacity="0.30"/>
    </g>
    <g>
      <circle cx="195" cy="18" r="2.0" fill="{p['accent']}" opacity="0.85" class="fff" style="animation-delay: -0.4s;"/>
      <circle cx="425" cy="15" r="2.3" fill="{p['accent']}" opacity="0.88" class="fff" style="animation-delay: -2.1s;"/>
      <circle cx="655" cy="19" r="2.0" fill="{p['accent']}" opacity="0.85" class="fff" style="animation-delay: -3.4s;"/>
    </g>"""

    else:  # autumn
        resting = "\n      ".join([
            _maple_leaf(66, 48, 0.64, p["leaf1"], -22),
            _maple_leaf(112, 52, 0.56, p["leaf3"], 34),
            _maple_leaf(742, 50, 0.60, p["leaf2"], -14),
            _maple_leaf(792, 46, 0.68, p["leaf1"], 28),
        ])
        drifters = "\n      ".join(
            f'<g transform="translate({x},{y})"><g class="fleaf" style="animation-delay: {d};">{_maple_leaf(0, 0, 0.54, c, rot, 0.88)}</g></g>'
            for x, y, rot, c, d in [
                (230, 21, 20, p["leaf2"], "-0.7s"),
                (410, 18, -30, p["leaf3"], "-3.1s"),
                (580, 23, 35, p["leaf1"], "-1.8s"),
                (700, 19, -24, p["leaf2"], "-4.4s"),
            ]
        )
        css = """    @keyframes fLeaf {
      0% { transform: translate(16px, -20px) rotate(-35deg); opacity: 0; }
      22% { opacity: 0.9; }
      50% { transform: translate(0px, 0px) rotate(24deg); opacity: 0.86; }
      100% { transform: translate(-24px, 26px) rotate(130deg); opacity: 0; }
    }
    .fleaf { animation: fLeaf 7.2s ease-in-out infinite; }"""
        scene = f"""    <path d="M 0 38 C 185 24, 360 44, 540 28 C 675 18, 765 24, 850 36 L 850 64 L 0 64 Z" fill="{p['ridge1']}"/>
    <path d="M 0 48 C 225 38, 435 52, 645 40 C 745 34, 805 38, 850 45 L 850 64 L 0 64 Z" fill="{p['ridge2']}"/>
    <path d="M 0 55 C 270 48, 505 58, 715 49 C 780 46, 822 49, 850 52 L 850 64 L 0 64 Z" fill="{p['ridge3']}" opacity="{'0.82' if is_dark else '0.50'}"/>
    <g>
      {resting}
    </g>
    <g>
      {drifters}
    </g>"""

    extra_defs = ""
    if season == "summer":
        extra_defs = f"""    <linearGradient id="{prefix}-bg-sea" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{p['sea1']}"/>
      <stop offset="55%" stop-color="{p['sea2']}"/>
      <stop offset="100%" stop-color="{p['sea3']}"/>
    </linearGradient>"""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 64" width="850" height="64" role="img" aria-label="Seasonal {season} decorative footer">
  <defs>
    <linearGradient id="{prefix}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{p['sky1']}"/>
      <stop offset="100%" stop-color="{p['sky3']}"/>
    </linearGradient>
{extra_defs}
    <clipPath id="{prefix}-clip">
      <rect x="0.5" y="0.5" width="849" height="63" rx="12"/>
    </clipPath>
  </defs>
  <style>
{css}
    @media (prefers-reduced-motion: reduce) {{
      .ffall, .fpetal, .fshim, .fff, .fleaf {{ animation: none; }}
    }}
  </style>
  <g clip-path="url(#{prefix}-clip)">
    <rect x="0.5" y="0.5" width="849" height="63" rx="12" fill="url(#{prefix}-bg)"/>
{scene}
  </g>
  <rect x="0.5" y="0.5" width="849" height="63" rx="12" fill="none" stroke="{p['border']}" stroke-width="1"/>
</svg>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate seasonal header and footer SVGs.")
    parser.add_argument("--season", default=os.environ.get("SEASON", "auto"), help="spring|summer|autumn|winter|auto")
    parser.add_argument("--date", default=None, help="Optional ISO date (YYYY-MM-DD) when --season=auto")
    parser.add_argument("--username", default=os.environ.get("GITHUB_USERNAME", "savitar393"))
    parser.add_argument("--display-name", default=os.environ.get("DISPLAY_NAME", "Rafah Taqy"))
    parser.add_argument("--out-dir", default="assets")
    args = parser.parse_args()

    season = resolve_season(args.season, args.date)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    for theme in ("dark", "light"):
        hdr_path = out_dir / f"header-{theme}.svg"
        hdr_path.write_text(
            render_header_svg(season, theme, args.username, args.display_name),
            encoding="utf-8",
            newline="\n",
        )
        ftr_path = out_dir / f"footer-{theme}.svg"
        ftr_path.write_text(
            render_footer_svg(season, theme),
            encoding="utf-8",
            newline="\n",
        )
        print(f"Wrote {hdr_path} and {ftr_path} (season={season})")


if __name__ == "__main__":
    main()
