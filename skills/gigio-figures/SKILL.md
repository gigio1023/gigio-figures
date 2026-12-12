---
name: gigio-figures
description: >
  Draw, redraw or verify data charts and technical diagrams for reports, slides, artifacts or documentation. Use for “chart these results”, “check this figure”, “이 결과를 차트로 보여줘”, “보고서 그림을 다시 그려줘” or “한글 그래프 내보내기 확인해줘”. Preserve the destination style and check data fidelity, Korean labels and export quality. Leave research conclusions, statistical methods, page design and publishing to the surrounding task.
---

# Gigio Figures

## Figure selection

Start with the question the reader needs to answer and the space available. Follow the user’s brief, venue requirements and existing document or repository conventions. Keep the project’s plotting code when it fits. The palette, typeface and 720 px canvas in [the examples](scripts/examples.py) are optional. A request for consistent styling applies to the requested set.

- Use a table for precise lookup, paired marks for matched comparisons, and points with ranges when the report supplies uncertainty. Retain the stated interval type and coverage.
- Show trade-offs on separate, labelled axes. For time series, preserve observation dates, gaps and any distinction between measured and projected values.
- Use a diagram for relationships or flow. Check arrow direction and ownership against the source. Use text when a picture would add no information.
- Consult the relevant [form and source](references/forms.md) for a starting layout. Choose labels, contrast, shapes and annotations for the actual background and reading width. Make series identifiable without hue alone.

## Source and denominator checks

- Match names, variants, units, direction of improvement and populations to the source. For a redraw, use raw records or explicit numbers in the original. If neither is available, retain the figure and identify the missing source. Never infer measurements from pixel positions.
- Give each rate a denominator where it applies. Distinguish items from repeated runs and label exceptions beside the relevant mark. Identify the aggregation method. Check that parts are mutually exclusive before summing them.
- Preserve missing observations, undefined rates and measured zeros separately. A measured 0% has no filled length. A 0.1% bar occupies 0.001 of the full scale, even below one pixel. Keep the numeric label legible. Handle all-zero scales and singleton series explicitly.
- Check every label against the plotted value and each total against the underlying counts. Preserve qualifications in the caption or adjacent text. Include a text alternative that conveys the comparison.

## SVG and export checks

Use the destination’s native format where possible. For a custom SVG, copy the appropriate function from [examples.py](scripts/examples.py) and adapt its data and layout. [figkit.py](scripts/figkit.py) accepts a CSS font stack, background and width. For a mandatory face, set `required_font` to its family name alongside `font`. Run from the skill directory with Python 3.10+ and Chrome or Chromium on `PATH` or configured through `CHROME`.

```bash
python3 scripts/examples.py --out /tmp/figures --only comparison over-time
python3 scripts/render.py figure.html --width 960
python3 scripts/render.py report.html --pdf
```

[render.py](scripts/render.py) checks SVG text bounds, overlap, font sizes below 11 CSS px, availability of explicitly required fonts and 2x PNG dimensions. It exits 1 on a finding or render failure and 2 when the browser is missing.

Open the final output at its intended display size. Check label placement against marks, contrast, axes and cropping. For Korean, inspect Hangul alongside numbers, punctuation and units for missing glyphs or broken wrapping. A font availability check cannot confirm glyph coverage. For PDFs, copy or extract representative labels and digits to verify the text layer. If digits copy as private-use characters, disable numeric font features and ligatures, then re-export and recheck.
