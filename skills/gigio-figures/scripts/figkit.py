"""Example tokens and SVG helpers for figures.

Each example is one inline SVG on an opaque white background, drawn at the width it is read at
and rendered at 2x by render.py. Import this module from a figure script that sits beside it, or
run that script with PYTHONPATH pointing at this directory. Python 3.10+, standard library only.
"""

from __future__ import annotations

import html
from pathlib import Path

WIDTH = (
    720  # Notion's content column, an artifact's text column, and an A4 portrait body.
)
WIDE = 960  # a full-width Notion page or a landscape page.

FONT = "Pretendard, 'Pretendard Variable', 'Noto Sans KR', 'Apple SD Gothic Neo', system-ui, sans-serif"

# Color. One vivid accent marks the subject; comparisons are gray and stay distinct from each other.
ACCENT = "#2563EB"  # the subject of the figure, vivid on white
ACCENT_TINT = "#A9C1F5"  # an earlier version of the same subject
COMPARE_1 = "#9AA3B2"  # first comparison item; also arrows, lines, and non-focus dots
COMPARE_2 = "#D5DAE2"  # second comparison item and every further non-focus mark
INK = "#111827"  # names and values
MUTE = "#6B7280"  # second lines, column heads, units, axis ticks
HAIRLINE = "#EEF0F3"  # row separators and value gridlines
PANEL = "#F3F4F6"  # a group or owner on the white background
CARD = "#FFFFFF"  # a component inside a panel
ACCENT_FACE = "#E3ECFD"  # a box that holds what counts or passes; what does not stays a white card
WHITE = "#FFFFFF"

SIZE_NAME = 14.0  # row names and panel names
SIZE_LABEL = 12.5  # values and labels
SIZE_SMALL = 11.5  # second lines, column heads, ticks; nothing smaller than 11


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def text_width(s: str, size: float, *, weight: int = 500) -> float:
    """Approximate rendered width for layout; render.py measures the real boxes and flags overlaps."""
    w = 0.0
    for ch in s:
        if ord(ch) >= 0x1100:  # Hangul and other wide scripts
            w += 0.92
        elif ch in "il.,:;|!'":
            w += 0.28
        elif ch == " ":
            w += 0.27
        elif ch.isupper() or ch in "%mwMW":
            w += 0.68
        else:
            w += 0.55
    return w * size * (1.06 if weight >= 700 else 1.0)


def text(
    x: float,
    y: float,
    s: str,
    *,
    size: float = SIZE_LABEL,
    weight: int = 500,
    fill: str = INK,
    anchor: str = "start",
) -> str:
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
        f'text-anchor="{anchor}">{esc(s)}</text>'
    )


def rect(x: float, y: float, w: float, h: float, fill: str, *, r: float = 0) -> str:
    if w == 0 or h == 0:
        return ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h:.1f}" rx="{r}" fill="{fill}"/>'


def line(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    stroke: str,
    *,
    width: float = 1.0,
    dash: str = "",
    cap: str = "butt",
) -> str:
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" '
        f'stroke-width="{width}" stroke-linecap="{cap}"{dash_attr}/>'
    )


def circle(cx: float, cy: float, r: float, fill: str, *, ring: str = WHITE) -> str:
    """A dot with a white ring, so overlapping dots and a dot on a range line stay separate."""
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{ring}" stroke-width="2"/>'


ARROW_DEFS = (
    f'<defs><marker id="chevron" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
    f'markerHeight="7" orient="auto-start-reverse"><path d="M1 1 L9 5 L1 9" fill="none" '
    f'stroke="{COMPARE_1}" stroke-width="1.6"/></marker></defs>'
)


def arrow(d: str, *, dash: str = "") -> str:
    """A thin gray arrow with an open head along an SVG path; include ARROW_DEFS once per figure."""
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'<path d="{d}" fill="none" stroke="{COMPARE_1}" stroke-width="1.5"{dash_attr} '
        f'marker-end="url(#chevron)"/>'
    )


def legend(items: list[tuple[str, str]], *, x: float = 24, y: float = 26) -> str:
    """One legend line at the top, used only when direct labels cannot work. The subject comes first,
    in bold ink; the others are in gray text. Each item is (label, color)."""
    parts: list[str] = []
    for i, (label, color) in enumerate(items):
        weight = 700 if i == 0 else 500
        parts.append(rect(x, y - 9, 10, 10, color, r=2))
        parts.append(
            text(x + 16, y, label, weight=weight, fill=INK if i == 0 else MUTE)
        )
        x += 16 + text_width(label, SIZE_LABEL, weight=weight) + 26
    return "".join(parts)


def corner_note(s: str, *, y: float = 26, width: float = WIDTH) -> str:
    """The figure's one denominator or unit line, at the top right: "Mean of 3 runs", "Minutes"."""
    return text(width - 24, y, s, size=SIZE_SMALL, fill=MUTE, anchor="end")


def svg(
    body: str,
    height: float,
    *,
    width: float = WIDTH,
    font: str = FONT,
    background: str = WHITE,
    required_font: str | None = None,
) -> str:
    """Set the destination font stack and background. Optionally check one required face."""
    font_check = f' data-required-font="{esc(required_font)}"' if required_font else ""
    h = round(height)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{h}" '
        f'viewBox="0 0 {width} {h}" font-family="{esc(font)}"{font_check} '
        f'style="font-variant-ligatures:none;max-width:100%;height:auto">'
        f"{rect(0, 0, width, h, esc(background))}{body}</svg>"
    )


def page(svg_element: str) -> str:
    """A minimal HTML page that holds one figure, for render.py."""
    return (
        '<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;background:#fff}'
        f"svg{{display:block}}</style></head><body>{svg_element}</body></html>"
    )


def save(path: Path, svg_element: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(page(svg_element), encoding="utf-8")
    return path
