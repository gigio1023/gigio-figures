#!/usr/bin/env python3
"""Render figure HTML pages to 2x PNG with headless Chrome and check the text in them.

For each page: open it once to measure its height and check every SVG text box (clipped at the
figure edge, overlapping another label, smaller than 11 px, or missing a required font), then take
a screenshot at device scale 2 and confirm the PNG is exactly twice the measured size.

Usage:
    python3 render.py figure.html [more.html ...] [--width 720] [--pdf]

Writes figure.png beside each page (and figure.pdf with --pdf). Exit status: 0 when every page
rendered with no check finding, 1 when a check found a problem or a render failed, 2 when no
browser was found. Needs Python 3.10+ and Google Chrome or Chromium, found on PATH, at the macOS
application path, or through the CHROME environment variable. Nothing is installed.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

CHECK_SCRIPT = r"""
<script>
document.fonts.ready.then(() => {
  const out = {width: Math.ceil(document.documentElement.scrollWidth),
               height: Math.ceil(document.body.getBoundingClientRect().height), issues: []};
  const ctx = document.createElement('canvas').getContext('2d');
  const sample = 'Figure 0123 가나다';
  const widthIn = font => { ctx.font = `40px ${font}`; return ctx.measureText(sample).width; };
  const required = new Set([...document.querySelectorAll('svg[data-required-font]')]
    .map(svg => svg.dataset.requiredFont));
  for (const family of required) {
    if (['monospace', 'serif'].every(base => widthIn(base) === widthIn(`"${family}", ${base}`))) {
      out.issues.push(`Required font unavailable: ${family}`);
    }
  }
  const boxes = [...document.querySelectorAll('svg text')].map(t => {
    // Map the local em height through the viewBox and any transforms into CSS pixels.
    const matrix = t.getScreenCTM();
    const scale = matrix ? Math.hypot(matrix.c, matrix.d) : 1;
    return {
      s: t.textContent.trim(), r: t.getBoundingClientRect(),
      svg: t.ownerSVGElement.getBoundingClientRect(),
      size: parseFloat(getComputedStyle(t).fontSize) * scale
    };
  });
  for (const b of boxes) {
    if (b.r.left < b.svg.left - 0.5 || b.r.right > b.svg.right + 0.5 ||
        b.r.top < b.svg.top - 0.5 || b.r.bottom > b.svg.bottom + 0.5) {
      out.issues.push(`clipped at the figure edge: "${b.s}"`);
    }
    if (b.size < 11) out.issues.push(`smaller than 11 px (${b.size}px): "${b.s}"`);
  }
  for (let i = 0; i < boxes.length; i++) {
    for (let j = i + 1; j < boxes.length; j++) {
      const a = boxes[i].r, b = boxes[j].r;
      const w = Math.min(a.right, b.right) - Math.max(a.left, b.left);
      const h = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (w > 1 && h > 3) out.issues.push(`labels overlap: "${boxes[i].s}" and "${boxes[j].s}"`);
    }
  }
  document.body.setAttribute('data-figure-check', JSON.stringify(out));
});
</script>
"""


@dataclass
class Result:
    page: Path
    png: Path | None = None
    pdf: Path | None = None
    size: tuple[int, int] | None = None
    issues: list[str] = field(default_factory=list)


def find_chrome() -> str | None:
    if configured := os.environ.get("CHROME"):
        return configured if os.access(configured, os.X_OK) else None
    for name in (
        "google-chrome",
        "google-chrome-stable",
        "chromium",
        "chromium-browser",
        "chrome",
    ):
        if found := shutil.which(name):
            return found
    for path in (
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
    ):
        if Path(path).exists():
            return path
    return None


def run_chrome(
    chrome: str, args: list[str], url: str
) -> subprocess.CompletedProcess[str]:
    with tempfile.TemporaryDirectory() as profile:
        return subprocess.run(
            [
                chrome,
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                "--no-first-run",
                "--no-default-browser-check",
                f"--user-data-dir={profile}",
                "--virtual-time-budget=3000",
                *args,
                url,
            ],
            capture_output=True,
            text=True,
            timeout=90,
            check=False,
        )


def measure(chrome: str, page: Path, width: int) -> dict[str, object]:
    """Open a copy of the page with the check script appended and read the result from the DOM.
    The copy sits beside the page so relative images and fonts still resolve."""
    source = page.read_text(encoding="utf-8")
    checked = re.sub(
        r"</body>", CHECK_SCRIPT + "</body>", source, count=1, flags=re.IGNORECASE
    )
    if checked == source:
        checked = source + CHECK_SCRIPT
    probe = page.with_name(f".{page.stem}.check.html")
    probe.write_text(checked, encoding="utf-8")
    try:
        done = run_chrome(
            chrome,
            ["--dump-dom", f"--window-size={width},4000"],
            probe.resolve().as_uri(),
        )
    finally:
        probe.unlink(missing_ok=True)
    found = re.search(r'data-figure-check="([^"]*)"', done.stdout)
    if done.returncode != 0 or found is None:
        detail = done.stderr.strip().splitlines()[-1:] or ["no output"]
        raise RuntimeError(
            f"Chrome could not measure {page.name} (exit {done.returncode}): {detail[0]}"
        )
    return json.loads(html.unescape(found.group(1)))


def png_size(path: Path) -> tuple[int, int]:
    with path.open("rb") as f:
        header = f.read(24)
    return struct.unpack(">II", header[16:24])


def render(chrome: str, page: Path, width: int, pdf: bool) -> Result:
    result = Result(page)
    report = measure(chrome, page, width)
    result.issues.extend(str(issue) for issue in report["issues"])  # type: ignore[union-attr]
    content_width, height = int(report["width"]), int(report["height"])  # type: ignore[arg-type]
    if content_width > width:
        result.issues.append(
            f"content is {content_width} px wide, wider than the {width} px window"
        )
    png = page.with_suffix(".png")
    shot = run_chrome(
        chrome,
        [
            f"--window-size={width},{height}",
            "--force-device-scale-factor=2",
            f"--screenshot={png}",
        ],
        page.resolve().as_uri(),
    )
    if shot.returncode != 0 or not png.exists():
        detail = shot.stderr.strip().splitlines()[-1:] or ["no output"]
        raise RuntimeError(
            f"Chrome did not render {page.name} (exit {shot.returncode}): {detail[0]}"
        )
    result.png, result.size = png, png_size(png)
    if result.size != (width * 2, height * 2):
        result.issues.append(
            f"{png.name} is {result.size[0]}x{result.size[1]}, expected "
            f"{width * 2}x{height * 2}; this Chrome sizes headless windows differently"
        )
    if pdf:
        out = page.with_suffix(".pdf")
        printed = run_chrome(
            chrome,
            ["--no-pdf-header-footer", f"--print-to-pdf={out}"],
            page.resolve().as_uri(),
        )
        if printed.returncode != 0 or not out.exists():
            result.issues.append(
                f"Chrome did not print {out.name} (exit {printed.returncode})"
            )
        else:
            result.pdf = out
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "pages", nargs="+", type=Path, help="HTML pages, each holding one figure"
    )
    parser.add_argument(
        "--width", type=int, default=720, help="drawn width in CSS px (default 720)"
    )
    parser.add_argument(
        "--pdf", action="store_true", help="also print each page to PDF"
    )
    args = parser.parse_args()

    chrome = find_chrome()
    if chrome is None:
        print(
            "Chrome or Chromium not found; set CHROME to a browser binary.",
            file=sys.stderr,
        )
        return 2
    failed = False
    for page in args.pages:
        try:
            result = render(chrome, page, args.width, args.pdf)
        except (OSError, RuntimeError, subprocess.TimeoutExpired, ValueError) as error:
            print(f"{page}: {error}", file=sys.stderr)
            failed = True
            continue
        size = f"{result.size[0]}x{result.size[1]}" if result.size else "no PNG"
        print(f"{result.png} {size}" + (f" + {result.pdf.name}" if result.pdf else ""))
        for issue in result.issues:
            print(f"  {issue}", file=sys.stderr)
        failed = failed or bool(result.issues)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
