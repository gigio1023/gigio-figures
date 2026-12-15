"""An overview and two detail views of a fictional release notes workflow.

The same symbols, labels and routes appear at two scales. Coordinates use the
center of the icon. Vertical edges start below the label or end above the icon.
"""

from __future__ import annotations

from figkit import esc, rect, svg, text

INK = "#232f3e"
ACCENT = "#ca5600"
SECONDARY = "#596b7e"

# Each pair contains a direct label and an original SVG path centered at (0, 0).
NODES = {
    "plan": (
        "작업 배정",
        "M-7-21H7V-7H-7Z M0-7V4 M-16 10V4H16V10 M-22 10h12v12h-12Z M-6 10h12v12h-12Z M10 10h12v12h-12Z",
    ),
    "pr": (
        "병합된 PR",
        "M-12-13v26 M-12-13a5 5 0 1 1 .01 0 M-12 13a5 5 0 1 0 .01 0 M12 13a5 5 0 1 0 .01 0 M12 13V-3Q12-15 0-15 M6-21l-6 6 6 6",
    ),
    "issues": ("종료된 이슈", "M-21-17H21V12H0L-11 21V12H-21Z M-11-3l7 7 14-14"),
    "changes": (
        "변경 문서",
        "M-11-21H8L18-11V14H-11Z M8-21V-11H18 M-18-14V21H11 M-4-3H11 M-4 4H7",
    ),
    "join": ("결과 취합", "M-22-17H-6L0-11H22V17H-22Z M-22-6H22"),
    "draft": (
        "초안 작성",
        "M-16-21H5L16-10V21H-16Z M5-21V-10H16 M-9-2H9 M-9 5H9 M-9 12H3",
    ),
    "check": (
        "출처 검증",
        "M-5-21a16 16 0 1 0 0 32a16 16 0 1 0 0-32 M6 7L21 22 M-13-5l5 5 10-10",
    ),
    "editor": (
        "편집자 검토",
        "M0-21a11 11 0 1 0 0 22a11 11 0 1 0 0-22 M-20 21a20 20 0 0 1 40 0Z",
    ),
    "state": (
        "작업 상태 DB",
        "M-17-15a17 6 0 1 0 34 0a17 6 0 1 0 -34 0V15a17 6 0 0 0 34 0V-15 M-17 0a17 6 0 0 0 34 0",
    ),
    "store": ("원문 저장소", "M-21-17H21V-6H-21Z M-18-6V19H18V-6 M-7 2H7"),
    "queue": (
        "발행 큐",
        "M-22-20h44v9h-44Z M-22-4h44v9h-44Z M-22 12h44v9h-44Z M-16-15h6 M-16 1h6 M-16 17h6",
    ),
    "web": (
        "문서 사이트",
        "M0-21a21 21 0 1 0 0 42a21 21 0 1 0 0-42 M0-21C-13-11-13 11 0 21C13 11 13-11 0-21 M-19-8H19 M-19 8H19",
    ),
    "mail": (
        "구독자 메일",
        "M-22-15H22V15H-22Z M-22-15L0 4L22-15 M-22 15L-6-1 M22 15L6-1",
    ),
}


def _frame(x: int, y: int, w: int, h: int, name: str, mark: str, color: str) -> str:
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{color}" stroke-width="1.6"/>'
        + rect(x, y, 36, 36, color)
        + f'<path transform="translate({x + 2} {y + 2})" d="{mark}" stroke="white" fill="none" stroke-width="2"/>'
        + text(x + 46, y + 25, name, size=19, weight=700, fill=INK)
    )


def _node(key: str, x: int, y: int) -> str:
    name, path = NODES[key]
    return (
        f'<path transform="translate({x} {y})" d="{path}" stroke="{INK}" fill="none" stroke-width="2.2"/>'
        + text(x, y + 50, name, size=18, weight=600, fill=INK, anchor="middle")
    )


def _edge(path: str, *, tip: bool = True, retry: bool = False) -> str:
    marker = ' marker-end="url(#tip)"' if tip else ""
    dash = ' stroke-dasharray="6 4"' if retry else ""
    return f'<path class="edge" d="{path}" fill="none" stroke="{INK}" stroke-width="1.75"{marker}{dash}/>'


def _label(x: int, y: int, name: str) -> str:
    return text(x, y, name, size=17, fill=INK, anchor="middle")


def _collection(detail: bool) -> str:
    # Spread out the two fan junctions to make room for transfer labels in the detail view.
    start, mid, end, y, gap = (
        (122, 380, 642, 192, 110) if detail else (95, 246, 397, 190, 104)
    )
    width, height = (724, 354) if detail else (455, 340)
    left, right = (start + mid) // 2, (mid + end) // 2
    db, store, row = (202, 562, 507) if detail else (150, 350, 520)
    track = 396 if detail else 386
    parts = [
        _frame(
            18,
            18,
            width,
            height,
            "병렬 수집",
            "M5 7h5v5H5z M5 20h5v5H5z M22 7h5v5h-5z M22 20h5v5h-5z M10 9.5h12 M16 9.5v13 M10 22.5h12",
            ACCENT,
        ),
        _frame(
            18,
            420 if detail else 414,
            width,
            169 if detail else 223,
            "작업 기록",
            "M5 6h22v6H5z M7 12v14h18V12 M13 17h6",
            SECONDARY,
        ),
        _node("plan", start, y),
        _node("join", end, y),
        _edge(f"M{start + 37} {y}H{left} M{left} {y - gap}V{y + gap}", tip=False),
        _edge(f"M{right} {y - gap}V{y + gap} M{right} {y}H{end - 38}"),
        _node("state", db, row),
        _node("store", store, row),
        _edge(f"M{start} {y + 63}V{track}H{db}V{row - 38}"),
        _edge(f"M{end} {y + 63}V{track}H{store}V{row - 38}"),
    ]
    for offset, key in enumerate(("pr", "issues", "changes"), start=-1):
        level = y + offset * gap
        parts.extend(
            [
                _edge(f"M{left} {level}H{mid - 38}"),
                _node(key, mid, level),
                _edge(f"M{mid + 37} {level}H{right}", tip=False),
            ]
        )
    if detail:
        parts.extend([_label(204, 178, "요청"), _label(557, 178, "수집 결과")])
    return "".join(parts)


def _publication(detail: bool) -> str:
    x, width = (161, 581) if detail else (521, 501)
    draft, check, editor, y = (253, 452, 651, 169) if detail else (598, 767, 945, 190)
    queue, dest, row, gap = (335, 631, 469, 58) if detail else (670, 924, 520, 54)
    hub = (queue + dest) // 2
    track = 322 if detail else 386
    # The collection view ends at this node. Repeat it only when it is outside the crop.
    join = 72 if detail else 397
    return "".join(
        [
            _frame(
                x,
                18,
                width,
                275 if detail else 340,
                "원고 작성과 검토",
                "M8 4h12l5 5v19H8z M19 4v7h6 M12 19l3 3 6-7",
                ACCENT,
            ),
            _frame(
                x,
                351 if detail else 414,
                width,
                246 if detail else 223,
                "비동기 발행",
                "M6 18v8h20v-8 M16 21V5 M9 12l7-7 7 7",
                SECONDARY,
            ),
            _node("join", join, y) if detail else "",
            _edge(f"M{join + 37} {y}H{draft - 38}"),
            _label(132 if detail else 497, y - 12, "근거"),
            _node("draft", draft, y),
            _edge(f"M{draft + 38} {y}H{check - 38}"),
            _node("check", check, y),
            _edge(f"M{check} {y - 36}V94H{draft}V{y - 36}", retry=True),
            _label((draft + check) // 2, 83, "출처 누락 시 수정"),
            _edge(f"M{check + 38} {y}H{editor - 38}"),
            _label((check + editor) // 2, y - 11, "통과"),
            _node("editor", editor, y),
            _edge(f"M{editor} {y + 63}V{track}H{queue}V{row - 38}"),
            _label((editor + queue) // 2, track - 6, "승인된 원고"),
            _node("queue", queue, row),
            _edge(
                f"M{queue + 37} {row}H{hub} M{hub} {row - gap}V{row + gap}", tip=False
            ),
            _edge(f"M{hub} {row - gap}H{dest - 37}"),
            _edge(f"M{hub} {row + gap}H{dest - 37}"),
            _node("web", dest, row - gap),
            _node("mail", dest, row + gap),
        ]
    )


def _drawing(body: str, description: str, width: int, height: int) -> str:
    return svg(
        f"<title>릴리스 노트 작성과 발행</title><desc>{esc(description)}</desc>"
        '<defs><marker id="tip" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="7" markerHeight="7" orient="auto">'
        f'<path d="M1 1L9 5L1 9" fill="none" stroke="{INK}" stroke-width="1.6"/>'
        "</marker></defs>" + body,
        height,
        width=width,
    )


def overview() -> str:
    """Trace the whole release, including the retry and asynchronous delivery."""
    return _drawing(
        _collection(False) + _publication(False),
        "세 곳에서 자료를 모아 초안을 만든다. 출처가 빠지면 다시 쓰고, 편집자가 승인하면 사이트와 메일로 발행한다.",
        1040,
        655,
    )


def collection() -> str:
    """Show where parallel inputs meet and which records are kept."""
    return _drawing(
        _collection(True),
        "PR, 이슈, 문서는 동시에 수집한다. 진행 상태는 DB에, 원문은 별도 저장소에 남긴다.",
        760,
        607,
    )


def publication() -> str:
    """Keep the input visible when isolating the review loop and publication queue."""
    return _drawing(
        _publication(True),
        "취합한 자료로 쓴 원고에 출처가 빠지면 편집자 검토 전에 수정한다. 승인된 원고는 큐를 거쳐 두 채널로 발행된다.",
        760,
        615,
    )
