#!/usr/bin/env python3
"""Draw one example of each form in references/forms.md and render it with render.py.

Every value and name here is synthetic. To make a figure, copy the function for the form, replace
its data and labels, and adapt the example colors and layout to the destination.

Usage:
    python3 examples.py --out <dir> [--only comparison intervals ...] [--html-only]
"""

from __future__ import annotations

import argparse
import math
import sys
from collections.abc import Callable
from pathlib import Path

import release_notes
from figkit import (
    ACCENT,
    ACCENT_FACE,
    ACCENT_TINT,
    CARD,
    COMPARE_1,
    COMPARE_2,
    HAIRLINE,
    INK,
    MUTE,
    PANEL,
    SIZE_LABEL,
    SIZE_NAME,
    SIZE_SMALL,
    WHITE,
    WIDTH,
    circle,
    corner_note,
    legend,
    line,
    rect,
    save,
    svg,
    text,
    text_width,
)


def comparison() -> str:
    """Evaluation comparison, one row per task set: the system under evaluation in the accent, two
    comparison systems in the two grays, percentages at the bar ends, each denominator once."""
    systems = [("Model C 2.0", ACCENT), ("Model A", COMPARE_1), ("Model B", COMPARE_2)]
    standard_runs = 3
    # (task set, kind and its denominator, per system (percent, runs) or None when it has no runs)
    rows = [
        (
            "Math word problems",
            "Public benchmark · 120 items",
            [(71, 3), (64, 3), (52, 3)],
        ),
        ("SQL generation", "Public benchmark · 80 items", [(58, 3), (61, 3), (40, 3)]),
        ("Unit-test repair", "In-house set · 40 items", [(45, 2), (38, 3), (30, 3)]),
        ("Long-document QA", "In-house set · 60 items", [None, (55, 3), (47, 3)]),
        ("Tool-use tasks", "Public benchmark · 25 items", [(24, 3), (16, 3), (8, 1)]),
    ]
    bar_x0, span, bar_h, gap = 290.0, 330.0, 11.0, 4.0
    parts = [legend(systems), corner_note(f"Pass rate · mean of {standard_runs} runs")]
    y = 58.0
    for name, detail, results in rows:
        parts.append(text(24, y + 13, name, size=SIZE_NAME, weight=700))
        parts.append(text(24, y + 31, detail, size=SIZE_SMALL, fill=MUTE))
        for i, result in enumerate(results):
            by = y + i * (bar_h + gap)
            if result is None or result[1] == 0:
                parts.append(
                    text(bar_x0, by + 10, "no runs", size=SIZE_SMALL, fill=MUTE)
                )
                continue
            percent, runs = result
            if not 0 <= percent <= 100 or runs < 0:
                raise ValueError(
                    "Expected a percentage in [0, 100] and a positive run count"
                )
            w = span * percent / 100
            parts.append(rect(bar_x0, by, w, bar_h, systems[i][1], r=3))
            label, size, weight = (
                f"{percent}%",
                (13.5 if i == 0 else SIZE_SMALL),
                (800 if i == 0 else 600),
            )
            parts.append(
                text(
                    bar_x0 + w + 7,
                    by + 10,
                    label,
                    size=size,
                    weight=weight,
                    fill=ACCENT if i == 0 else MUTE,
                )
            )
            if runs != standard_runs:
                tag_x = bar_x0 + w + 7 + text_width(label, size, weight=weight) + 8
                parts.append(
                    text(
                        tag_x,
                        by + 10,
                        f"{runs} run" + ("s" if runs > 1 else ""),
                        size=SIZE_SMALL,
                        fill=MUTE,
                    )
                )
        y += 3 * bar_h + 2 * gap + 28
        parts.append(line(24, y - 14, WIDTH - 24, y - 14, HAIRLINE))
    return svg("".join(parts), y - 6)


def intervals() -> str:
    """Point and range: one row per system, the estimate as a dot and its interval as a line on one
    shared scale, the value at the right. Used when the claim rests on the interval."""
    rows = [  # (system, color, estimate, low, high)
        ("Model C 2.0", ACCENT, 71, 64, 77),
        ("Model C 1.4", ACCENT_TINT, 62, 55, 69),
        ("Model A", COMPARE_1, 66, 59, 72),
        ("Model B", COMPARE_1, 48, 41, 55),
    ]
    lo, hi = 30, 90
    x0, x1 = 170.0, 620.0

    def x(v: float) -> float:
        return x0 + (x1 - x0) * (v - lo) / (hi - lo)

    top, row_h = 52.0, 40.0
    bottom = top + row_h * len(rows)
    parts = [corner_note("Pass rate · 180 items")]
    for v in range(lo, hi + 1, 10):
        parts.append(line(x(v), top - 6, x(v), bottom - 10, HAIRLINE))
        parts.append(
            text(x(v), bottom + 8, f"{v}%", size=SIZE_SMALL, fill=MUTE, anchor="middle")
        )
    for i, (name, color, est, low, high) in enumerate(rows):
        cy = top + i * row_h + 10
        focus = i == 0
        parts.append(
            text(
                24,
                cy + 5,
                name,
                size=SIZE_NAME,
                weight=700 if focus else 500,
                fill=INK if focus else MUTE,
            )
        )
        parts.append(line(x(low), cy, x(high), cy, color, width=3, cap="round"))
        parts.append(circle(x(est), cy, 6.5 if focus else 5.5, color))
        parts.append(
            text(
                x(high) + 10,
                cy + 5,
                f"{est}%",
                size=13.5 if focus else SIZE_LABEL,
                weight=800 if focus else 600,
                fill=ACCENT if focus else MUTE,
            )
        )
    return svg("".join(parts), bottom + 20)


def tradeoff() -> str:
    """Score against cost: a log cost axis, the subject's settings joined by a dotted accent line,
    comparison systems as gray dots, every point labelled where it sits."""
    x_lo, x_hi, y_lo, y_hi = 0.01, 1.0, 40, 80
    px0, px1, py0, py1 = 72.0, 690.0, 50.0, 290.0

    def px(cost: float) -> float:
        return px0 + (px1 - px0) * (math.log10(cost) - math.log10(x_lo)) / (
            math.log10(x_hi) - math.log10(x_lo)
        )

    def py(score: float) -> float:
        return py1 - (py1 - py0) * (score - y_lo) / (y_hi - y_lo)

    parts = [text(24, 28, "Pass rate", size=SIZE_SMALL, fill=MUTE)]
    for v in range(y_lo, y_hi + 1, 10):
        parts.append(line(px0, py(v), px1, py(v), HAIRLINE))
        parts.append(
            text(px0 - 10, py(v) + 4, f"{v}%", size=SIZE_SMALL, fill=MUTE, anchor="end")
        )
    for cost, label in [
        (0.01, "$0.01"),
        (0.03, "$0.03"),
        (0.1, "$0.10"),
        (0.3, "$0.30"),
        (1.0, "$1.00"),
    ]:
        parts.append(
            text(px(cost), py1 + 22, label, size=SIZE_SMALL, fill=MUTE, anchor="middle")
        )
    parts.append(
        text(
            px1,
            py1 + 44,
            "Cost per task, USD, log scale",
            size=SIZE_SMALL,
            fill=MUTE,
            anchor="end",
        )
    )
    settings = [(0.03, 58, "low"), (0.08, 66, "medium"), (0.21, 71, "high")]
    path = " ".join(
        f"{'M' if i == 0 else 'L'}{px(c):.1f} {py(s):.1f}"
        for i, (c, s, _) in enumerate(settings)
    )
    parts.append(
        f'<path d="{path}" fill="none" stroke="{ACCENT}" stroke-width="1.5" stroke-dasharray="2 4"/>'
    )
    for cost, score, label in settings:
        parts.append(circle(px(cost), py(score), 6.5, ACCENT))
        parts.append(
            text(px(cost) + 11, py(score) + 18, label, size=SIZE_SMALL, fill=ACCENT)
        )
    parts.append(
        text(
            px(0.21) + 12,
            py(71) - 10,
            "Model C 2.0",
            size=13.5,
            weight=800,
            fill=ACCENT,
        )
    )
    for cost, score, name in [(0.42, 64, "Model A"), (0.05, 49, "Model B")]:
        parts.append(circle(px(cost), py(score), 5.5, COMPARE_1))
        parts.append(text(px(cost) + 11, py(score) + 4, name, weight=600, fill=MUTE))
    return svg("".join(parts), py1 + 56)


def before_after() -> str:
    """Before and after: paired bars on one shared scale, after in the accent on top, before in
    gray below, values at the bar ends, the unit and good direction once at the top right."""
    rows = [("Build", 14.2, 6.1), ("Test suite", 9.8, 4.4), ("Deploy", 6.5, 5.9)]
    top = max(max(b, a) for _, b, a in rows)
    bar_x0, bar_x1 = 150.0, 620.0
    scale = (bar_x1 - bar_x0) / top if top else 0
    parts = [
        legend([("After", ACCENT), ("Before", COMPARE_1)]),
        corner_note("Minutes, lower is better"),
    ]
    y = 52.0
    for name, before, after in rows:
        parts.append(text(24, y + 24, name, size=SIZE_NAME, weight=600))
        for value, color, focus in [(after, ACCENT, True), (before, COMPARE_1, False)]:
            w = value * scale
            parts.append(rect(bar_x0, y, w, 18, color, r=3))
            parts.append(
                text(
                    bar_x0 + w + 8,
                    y + 14,
                    f"{value:.1f}",
                    size=13.5 if focus else SIZE_LABEL,
                    weight=800 if focus else 500,
                    fill=ACCENT if focus else MUTE,
                )
            )
            y += 22
        y += 22
    return svg("".join(parts), y)


def waterfall() -> str:
    """Run time and steps: one row per step, each bar starting where the previous step ended, the
    duration at the right, both runs on one time scale, the run in focus in the accent."""
    runs = [
        (
            "Before",
            False,
            [("Install", 130), ("Build", 220), ("Test", 410), ("Package", 90)],
        ),
        (
            "After",
            True,
            [("Install", 40), ("Build", 110), ("Test", 185), ("Package", 30)],
        ),
    ]
    longest = max(sum(s for _, s in steps) for _, _, steps in runs)
    bar_x0, bar_x1 = 120.0, 610.0
    scale = (bar_x1 - bar_x0) / longest if longest else 0

    def duration(seconds: int) -> str:
        return (
            f"{seconds // 60}m {seconds % 60:02d}s" if seconds >= 60 else f"{seconds}s"
        )

    parts: list[str] = []
    y = 34.0
    for name, focus, steps in runs:
        total = sum(s for _, s in steps)
        parts.append(text(24, y, name, size=SIZE_NAME, weight=700))
        parts.append(
            text(
                WIDTH - 24,
                y,
                duration(total),
                size=SIZE_NAME,
                weight=800,
                fill=ACCENT if focus else INK,
                anchor="end",
            )
        )
        y += 14
        start = 0
        for step, seconds in steps:
            parts.append(text(24, y + 16, step, size=SIZE_LABEL, fill=MUTE))
            parts.append(
                rect(
                    bar_x0 + start * scale,
                    y + 5,
                    seconds * scale,
                    16,
                    ACCENT if focus else COMPARE_2,
                    r=3,
                )
            )
            parts.append(
                text(
                    WIDTH - 24,
                    y + 17,
                    duration(seconds),
                    size=SIZE_SMALL,
                    fill=MUTE,
                    anchor="end",
                )
            )
            start += seconds
            y += 26
        y += 34
    return svg("".join(parts), y - 20)


def over_time(
    series: list[tuple[str, list[tuple[int, int]], bool]] | None = None,
) -> str:
    """Running totals at observed dates in March. Leave gaps between disconnected samples."""
    if series is None:
        # Each point is a synthetic (day, observed cumulative count) pair.
        series = [
            (
                "Sign-in failures",
                [
                    (4, 48),
                    (5, 261),
                    (6, 410),
                    (8, 690),
                    (15, 1090),
                    (22, 1190),
                    (29, 1220),
                    (30, 1230),
                    (31, 1240),
                ],
                True,
            ),
            (
                "Duplicate charges",
                [
                    (9, 20),
                    (10, 60),
                    (15, 202),
                    (22, 303),
                    (29, 360),
                    (30, 370),
                    (31, 380),
                ],
                False,
            ),
            (
                "Export timeouts",
                [(12, 10), (15, 31), (22, 70), (29, 85), (30, 88), (31, 90)],
                False,
            ),
        ]
    days = 31
    peak = max((count for _, points, _ in series for _, count in points), default=0)
    step = max(
        1, math.ceil(peak / 3 / 100) * 100 if peak >= 300 else math.ceil(peak / 3)
    )
    top = 3 * step
    px0, px1, py0, py1 = 64.0, 500.0, 64.0, 284.0

    def px(day: float) -> float:
        return px0 + (px1 - px0) * (day - 1) / (days - 1)

    def py(count: float) -> float:
        return py1 - (py1 - py0) * count / top

    parts = [text(24, 26, "Tickets, running total", size=SIZE_SMALL, fill=MUTE)]
    for v in range(0, top + 1, step):
        parts.append(line(px0, py(v), px1, py(v), HAIRLINE))
        parts.append(
            text(
                px0 - 10, py(v) + 4, f"{v:,}", size=SIZE_SMALL, fill=MUTE, anchor="end"
            )
        )
    for day, label in [
        (1, "Mar 1"),
        (8, "Mar 8"),
        (15, "Mar 15"),
        (22, "Mar 22"),
        (29, "Mar 29"),
    ]:
        parts.append(
            text(px(day), py1 + 22, label, size=SIZE_SMALL, fill=MUTE, anchor="middle")
        )
    parts.append(line(px(4), py0 - 8, px(4), py1, COMPARE_1, dash="3 4"))
    parts.append(
        text(
            px(4) + 6, py0 - 10, "Release, Mar 4", size=SIZE_SMALL, weight=600, fill=INK
        )
    )
    for index, (name, points, focus) in enumerate(series):
        if not points:
            raise ValueError(f"Missing observations for {name}")
        color = ACCENT if focus else COMPARE_1
        previous = None
        for day, count in points:
            if not 1 <= day <= days or count < 0:
                raise ValueError("Expected a March date and a nonnegative count")
            if previous is not None:
                last_day, last_count = previous
                if day <= last_day or count < last_count:
                    raise ValueError(
                        "Expected increasing dates and nondecreasing totals"
                    )
                if day == last_day + 1:
                    parts.append(
                        line(
                            px(last_day),
                            py(last_count),
                            px(day),
                            py(count),
                            color,
                            width=2,
                        )
                    )
            if index % 2:
                parts.append(rect(px(day) - 3, py(count) - 3, 6, 6, color))
            else:
                parts.append(circle(px(day), py(count), 4 if focus else 3.5, color))
            previous = day, count
        end, total = points[-1]
        value = f"{total:,}"
        size, weight = (15.0, 800) if focus else (13.0, 700)
        y_end = py(total) + 5
        parts.append(
            text(
                px(end) + 10,
                y_end,
                value,
                size=size,
                weight=weight,
                fill=ACCENT if focus else INK,
            )
        )
        parts.append(
            text(
                px(end) + 16 + text_width(value, size, weight=weight),
                y_end,
                name,
                weight=600 if focus else 500,
                fill=INK if focus else MUTE,
            )
        )
    return svg("".join(parts), py1 + 36)


def timeline() -> str:
    """Order or overlap of periods: one lane per workstream on a shared date axis, dots for events
    with labels above them, the lane in focus in the accent, dashed segments for planned time."""
    days = 28
    x0, x1 = 170.0, 690.0

    def x(day: float) -> float:
        return x0 + (x1 - x0) * day / days

    lanes = [  # (lane, start, end, planned from, focus, events as (day, label, key))
        (
            "Current system",
            0,
            12,
            None,
            False,
            [(0, "Freeze", False), (12, "Retired", False)],
        ),
        (
            "New system",
            5,
            28,
            None,
            True,
            [
                (5, "Pilot", False),
                (14, "Cutover", True),
                (24, "General availability", False),
            ],
        ),
        (
            "Security review",
            2,
            28,
            16,
            False,
            [(2, "Scoping", False), (16, "Report", False), (28, "Retest", False)],
        ),
    ]
    parts: list[str] = []
    top, gap = 52.0, 66.0
    axis_y = top + gap * (len(lanes) - 1) + 36
    for i, (name, start, end, planned_from, focus, events) in enumerate(lanes):
        y = top + i * gap
        parts.append(
            text(24, y + 5, name, size=SIZE_NAME, weight=700 if focus else 600)
        )
        color = ACCENT if focus else COMPARE_2
        solid_end = planned_from if planned_from is not None else end
        parts.append(
            line(
                x(start),
                y,
                x(solid_end),
                y,
                color,
                width=3 if focus else 2,
                cap="round",
            )
        )
        if planned_from is not None:
            parts.append(
                line(x(planned_from), y, x(end), y, COMPARE_2, width=2, dash="3 5")
            )
        for day, label, key in events:
            parts.append(
                circle(x(day), y, 6.5 if key else 5, ACCENT if focus else COMPARE_1)
            )
            anchor = "end" if day == days else "start" if day == 0 else "middle"
            parts.append(
                text(
                    x(day),
                    y - 13,
                    label,
                    size=13.5 if key else SIZE_LABEL,
                    weight=800 if key else 500,
                    fill=ACCENT if key else INK,
                    anchor=anchor,
                )
            )
            if key:
                parts.append(line(x(day), y + 9, x(day), axis_y, ACCENT, dash="2 3"))
    parts.append(line(x0, axis_y, x1, axis_y, HAIRLINE))
    for day, label in [
        (0, "Mar 2"),
        (7, "Mar 9"),
        (14, "Mar 16"),
        (21, "Mar 23"),
        (28, "Mar 30"),
    ]:
        key = day == 14
        parts.append(
            text(
                x(day),
                axis_y + 20,
                label,
                size=SIZE_SMALL,
                fill=INK if key else MUTE,
                weight=700 if key else 500,
                anchor="end" if day == days else "middle",
            )
        )
    return svg("".join(parts), axis_y + 36)


def rule() -> str:
    """Decision rule: one filled panel per case, what counts in an accent-face box and what does
    not in a white card, the row meaning written once at the left."""
    cases = [  # what counts as a solved task, per task kind
        ("Code task", "Hidden tests pass", "Only visible tests"),
        ("Data task", "Answer matches key", "Right method, off value"),
        ("Web task", "Goal state reached", "Stopped one step short"),
    ]
    label_w, pad, gap = 96.0, 20.0, 12.0
    col_w = (WIDTH - label_w - 2 * pad - 2 * gap) / 3
    parts = [
        text(pad, 92, "Counts", weight=700, fill=ACCENT),
        text(pad, 146, "Does not", weight=700, fill=MUTE),
        text(pad, 162, "count", weight=700, fill=MUTE),
    ]
    for i, (case, counts, does_not) in enumerate(cases):
        cx = pad + label_w + i * (col_w + gap)
        parts.append(rect(cx, 20, col_w, 168, PANEL, r=10))
        parts.append(text(cx + 14, 46, case, size=SIZE_NAME, weight=700))
        parts.append(rect(cx + 12, 70, col_w - 24, 34, ACCENT_FACE, r=6))
        parts.append(text(cx + 22, 92, counts, weight=600))
        parts.append(rect(cx + 12, 132, col_w - 24, 34, CARD, r=6))
        parts.append(text(cx + 22, 154, does_not, fill=MUTE))
    return svg("".join(parts), 208)


def breakdown() -> str:
    """One total split into states: a single stacked bar with each count inside its segment and
    the state's name under it, the state the page is about in the accent, the total once on top."""
    states = [
        ("Met", 3, ACCENT, WHITE),
        ("Built, never run", 6, COMPARE_1, INK),
        ("Not met", 6, COMPARE_2, INK),
    ]
    total = sum(n for _, n, _, _ in states)
    x0, span, gap = 24.0, WIDTH - 48.0, 3.0
    parts = [text(24, 26, f"Release criteria · {total}", size=SIZE_SMALL, fill=MUTE)]
    # When an inside label cannot fit, list all counts on separate lines.
    available = span - gap * (len(states) - 1)
    if not total or any(
        available * n / total
        < max(text_width(name, SIZE_LABEL), text_width(str(n), 15)) + 12
        for name, n, _, _ in states
    ):
        for i, (name, n, _, _) in enumerate(states):
            parts.append(text(24, 52 + i * 22, f"{name} · {n}"))
        return svg("".join(parts), 52 + len(states) * 22)

    x = x0
    for i, (name, n, fill, ink) in enumerate(states):
        w = available * n / total
        parts.append(rect(x, 40, w, 36, fill, r=5))
        parts.append(
            text(x + w / 2, 64, str(n), size=15, weight=800, fill=ink, anchor="middle")
        )
        parts.append(
            text(
                x + 2,
                100,
                name,
                weight=700 if i == 0 else 500,
                fill=ACCENT if i == 0 else MUTE,
            )
        )
        x += w + gap
    return svg("".join(parts), 116)


def ranking() -> str:
    """Where a total goes: causes sorted by size, one bar each from zero, the value at the bar end,
    the cause the page is about in the accent, the total once at the top right."""
    rows = [  # (cause, second line, count); synthetic failed agent tasks
        ("Never called a tool", "Answered from memory", 88),
        ("Wrong tool chosen", "Search instead of code run", 63),
        ("Tool error not retried", "Stopped at the first error", 39),
        ("Answer not checked", "Result never compared", 7),
        ("Timeout", "Hit the 15-minute limit", 4),
    ]
    most = max(n for _, _, n in rows)
    bar_x0, span = 260.0, 380.0
    parts = [corner_note(f"Failed tasks · {sum(n for _, _, n in rows)}")]
    y = 44.0
    for i, (cause, second, n) in enumerate(rows):
        focus = i == 0
        parts.append(line(24, y, WIDTH - 24, y, HAIRLINE))
        parts.append(text(24, y + 26, cause, size=SIZE_NAME, weight=700))
        parts.append(text(24, y + 45, second, size=SIZE_SMALL, fill=MUTE))
        w = span * n / most if most else 0
        parts.append(rect(bar_x0, y + 18, w, 16, ACCENT if focus else COMPARE_1, r=3))
        parts.append(
            text(
                bar_x0 + w + 8,
                y + 31,
                f"{n}",
                size=15 if focus else 13.5,
                weight=800 if focus else 700,
                fill=ACCENT if focus else INK,
            )
        )
        y += 60
    parts.append(line(24, y, WIDTH - 24, y, HAIRLINE))
    return svg("".join(parts), y + 10)


def architecture() -> str:
    """An ownership boundary and six components with original, provider-neutral symbols."""
    ink, boundary = "#232f3e", "#ca5600"
    parts = [
        "<title>Client and backend responsibilities</title>",
        (
            "<desc>The web app sends a request to the lead agent and receives its report. "
            "The backend contains the lead agent, optional memory access and three subagents.</desc>"
        ),
        (
            '<defs><marker id="head" viewBox="0 0 10 10" refX="9" refY="5" '
            'markerWidth="7" markerHeight="7" orient="auto">'
            f'<path d="M1 1L9 5L1 9" stroke="{ink}" stroke-width="1.5" fill="none"/>'
            "</marker></defs>"
        ),
        f'<rect x="163" y="18" width="537" height="330" fill="none" stroke="{boundary}" stroke-width="1.5"/>',
        rect(163, 18, 36, 36, boundary),
        '<path d="M176 30l-6 6 6 6m10-12 6 6-6 6m-3-16-4 20" fill="none" stroke="white" stroke-width="2"/>',
        text(211, 42, "Backend", size=18, weight=650, fill=ink),
    ]

    def label(x: int, y: int, name: str, size: int = 16, weight: int = 450) -> None:
        parts.append(
            text(x, y, name, size=size, weight=weight, fill=ink, anchor="middle")
        )

    def symbol(x: int, y: int, path: str) -> None:
        parts.append(
            f'<path transform="translate({x} {y})" d="{path}" fill="none" '
            f'stroke="{ink}" stroke-width="2.2"/>'
        )

    def link(path: str, optional: bool = False) -> None:
        dash = ' stroke-dasharray="6 5"' if optional else ""
        parts.append(
            f'<path d="{path}" fill="none" stroke="{ink}" stroke-width="1.5"'
            f' marker-end="url(#head)"{dash}/>'
        )

    symbol(
        78, 102, "M-24-18H24V18H-24Z M-24-7H24 M-19-12H-16M-13-12H-10 M-15 1H10M-15 8H0"
    )
    label(78, 150, "Web app", 18, 600)
    label(78, 173, "Client")
    symbol(
        430,
        102,
        "M-9-23H9V-9H-9Z M0-9V10 M-18 10V0H18V10 "
        "M-23 10h10v10h-10Z M-5 10h10v10h-10Z M13 10h10v10H13Z",
    )
    label(430, 150, "Lead agent", 18, 600)
    symbol(
        613,
        102,
        "M-18-15a18 7 0 1 0 36 0a18 7 0 1 0 -36 0V15a18 7 0 0 0 36 0V-15 "
        "M-18 0a18 7 0 0 0 36 0",
    )
    label(613, 150, "Memory", 18, 600)
    label(268, 82, "Request")
    link("M114 92H395")
    link("M395 112H114")
    label(268, 137, "Report")
    label(524, 90, "Read, write")
    link("M465 102H583", optional=True)

    parts.append(line(430, 164, 430, 207, ink, width=1.5))
    label(464, 189, "Tasks")
    parts.append(line(265, 207, 595, 207, ink, width=1.5))
    for x in (265, 430, 595):
        link(f"M{x} 207V242")
        symbol(x, 269, "M-20-16H20V16H-20Z M-13-7l8 7-8 7 M0 7H12")
        label(x, 316, "Subagent", 17, 550)
    return svg("".join(parts), 368)


FORMS: dict[str, Callable[[], str]] = {
    "comparison": comparison,
    "intervals": intervals,
    "tradeoff": tradeoff,
    "before-after": before_after,
    "waterfall": waterfall,
    "over-time": over_time,
    "timeline": timeline,
    "rule": rule,
    "breakdown": breakdown,
    "ranking": ranking,
    "architecture": architecture,
    "release-notes": release_notes.overview,
    "collection": release_notes.collection,
    "publication": release_notes.publication,
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--out", type=Path, required=True, help="directory for the HTML and PNG files"
    )
    parser.add_argument(
        "--only", nargs="+", choices=list(FORMS), help="draw only these forms"
    )
    parser.add_argument(
        "--html-only", action="store_true", help="write HTML without rendering PNG"
    )
    args = parser.parse_args()

    pages = [
        save(args.out / f"{name}.html", FORMS[name]())
        for name in args.only or list(FORMS)
    ]
    if args.html_only:
        print("\n".join(str(p) for p in pages))
        return 0
    import render  # imported here so --html-only needs no browser lookup

    sys.argv = ["render.py", *map(str, pages)]
    return render.main()


if __name__ == "__main__":
    sys.exit(main())
