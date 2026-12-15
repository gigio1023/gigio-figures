---
name: gigio-figures
description: >
  Draw, redraw or verify data charts, architecture diagrams and technical flows for reports, slides, artifacts or documentation. Use for “chart these results”, “check this figure”, “이 결과를 차트로 보여줘”, “시스템 구성도를 그려줘”, “보고서 그림을 다시 그려줘” or “한글 그래프 내보내기 확인해줘”. Preserve the destination style and check data fidelity, Korean labels and export quality. Leave research conclusions, statistical methods, page design and publishing to the surrounding task.
---

# Gigio Figures

## Figure selection

Start with the question the reader needs to answer and the space available. Follow the user’s brief, venue requirements and existing document or repository conventions. Keep the project’s plotting code when it fits. Adapt the colors, type and dimensions in the [examples](scripts/examples.py) to the document. A request for consistent styling applies to the requested set.

- Use a table for precise lookup, paired marks for matched comparisons, and points with ranges when the report supplies uncertainty. Retain the stated interval type and coverage.
- Show trade-offs on separate, labelled axes. For time series, preserve observation dates, gaps and any distinction between measured and projected values.
- For a system change, match the same objects or events across versions. Use a table for a list of changes, [aligned lanes for timing](references/forms.md#technical-views) and a diagram for a relationship. Keep one question in focus. Move independent measurements and settings to adjacent text or a table.
- Consult the relevant [form and source](references/forms.md) for a starting layout. Choose labels, contrast, shapes and annotations for the actual background and reading width. Make series identifiable without hue alone.

## Architecture diagrams

- Default to the [cloud architecture layout](references/forms.md#structure-and-flow). Draw a thin, square-cornered outline around each meaningful group and name it at the upper left. Reserve accent color for the boundary and its corner symbol. Give each component a monochrome symbol and a short label on the page background. Avoid repeated cards, colored tiles and rounded panels.
- Use right-angle connectors with open arrowheads. Label transfers and branch conditions where they occur. Verify ownership, direction and endpoints against the source. Trace each route past labels, including the return path.
- When branches or labels compete for space, give an [overview and focused detail views](references/forms.md#overview-and-detail-views). Repeat the handoff in both details with the same name and symbol. At narrow widths, split the view or stack the flow vertically before shrinking the labels.

## Source and denominator checks

- Match names, variants, units, direction of improvement and populations to the source. For a redraw, use raw records or explicit numbers in the original. If neither is available, retain the figure and identify the missing source. Never infer measurements from pixel positions.
- Give each rate a denominator where it applies. Distinguish items from repeated runs and label exceptions beside the relevant mark. Identify the aggregation method. Check that parts are mutually exclusive before summing them.
- Preserve missing observations, undefined rates and measured zeros separately. A measured 0% has no filled length. A 0.1% bar occupies 0.001 of the full scale, even below one pixel. Keep the numeric label legible. Handle all-zero scales and singleton series explicitly.
- Check every label against the plotted value and each total against the underlying counts. Preserve qualifications in the caption or adjacent text. Include a text alternative that conveys the comparison.

## SVG and export checks

Use the destination’s native format where possible. For custom SVG, borrow geometry from [examples.py](scripts/examples.py) only when it expresses the same relationship. Otherwise use the primitives in [figkit.py](scripts/figkit.py). It accepts a CSS font stack, background and width. For a mandatory face, set `required_font` to its family name alongside `font`. Run from the skill directory with Python 3.10+ and Chrome or Chromium on `PATH` or configured through `CHROME`.

```bash
python3 scripts/examples.py --out /tmp/figures --only comparison over-time
python3 scripts/examples.py --out /tmp/figures --only architecture release-notes collection publication
python3 scripts/render.py figure.html --width 960
python3 scripts/render.py report.html --pdf
```

[render.py](scripts/render.py) checks SVG text bounds, overlap, text smaller than 11 CSS px after SVG scaling, availability of explicitly required fonts and 2x PNG dimensions. It exits 1 on a finding or render failure and 2 when the browser is missing.

Open the final output at its intended display size. For a diagram, point to the change or relationship without reading the supporting paragraphs. If only the text explains it, realign the shared elements, split the view, or use prose. Check label placement against marks, contrast, axes and cropping. For Korean, inspect Hangul alongside numbers, punctuation and units for missing glyphs or broken wrapping. A font availability check cannot confirm glyph coverage. For PDFs, copy or extract representative labels and digits to verify the text layer. If digits copy as private-use characters, disable numeric font features and ligatures, then re-export and recheck.
