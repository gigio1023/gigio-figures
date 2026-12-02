---
name: gigio-figures
description: >
  Set the look of every figure and chart in Notion pages, Claude artifacts, PDF reports, and repository docs: the form chosen by the claim and borrowed from a public figure, one vivid blue accent with gray comparisons on white, noun-phrase labels and no title inside the figure, percentages with each denominator shown once, a one-line caption, and HTML/SVG rendered by headless Chrome to a 2x PNG with a baked white background. Use for "draw a figure for this", "chart these results", "그림 그려줘", "차트로 보여줘", "노션에 넣을 그림 만들어줘", "보고서 그림 다시 그려줘". NOT for what a results report may claim (results-report) or Notion page layout and upload (write-notion).
---

# Gigio Figures

Every figure and chart in a set of documents looks like one system, whatever the medium: a form that fits the claim, one blue accent on the subject, gray for everything compared with it, few words, and a PNG or inline SVG that reads at the width it is shown. This skill is the one place that sets figure color, type, labels, number formats, forms, and rendering; other skills decide what a figure claims and point here for how it looks.

When the harness also loads `dataviz` or `artifact-design`, this skill sets the color and form of figures and charts and theirs give way; `artifact-design` still sets the rest of an artifact page.

An established style at the destination comes first: a repository that keeps its own figure sources and generator, or a page whose other figures already share a look. Match it and apply only the rules here that it leaves open. What a results figure claims, which interval it draws, and how strongly the text may state it come from the report, through `results-report` when installed.

## Form by claim

Name the one claim the figure makes before choosing its form, then borrow the form of a public figure that makes the same kind of claim well. [Forms](references/forms.md) gives the construction and the source of each form; read the entry before drawing that form.

| Claim | Form | Borrowed from |
| --- | --- | --- |
| How each system scores on each target | One row per target, a % bar per system | Gemini 3 and Claude Opus 4.5 launch bars |
| Where each estimate lies and how sure it is | Point and range on one scale | Notion model router quality dot plot |
| What each setting buys at what cost | Score against log cost, settings joined | Notion model router scatter, Opus 4.5 effort chart |
| What changed between before and after | Paired bars on one scale | Google Research Agile Deliberation, Linear CI histogram |
| Where run time goes | Step waterfall, two runs on one scale | Linear CI job-step waterfall |
| When each item started and how much of it came | Running totals on a date axis, totals at the line ends | Linear CI machine-time line, Gemini 3 Vending-Bench 2 line |
| How one total splits into states | One stacked bar, counts in the segments | FT Visual Vocabulary part-to-whole bar |
| Where a total goes, largest first | Bars sorted by size, the focus cause in the accent | Linear CI percent-reduction bars |
| Order or overlap of periods | Lanes on a shared date axis | Anthropic three-issues postmortem timeline |
| What counts and what does not | One panel per case, an accent-face box and a white card | Google Research Agile Deliberation |
| Who owns what and how requests flow | Owner panels, component cards, labelled arrows | Anthropic multi-agent research system |

- Data is drawn as a chart: marks on a value or time axis that the eye compares by position or length. A table-like figure that sets large numbers in cells, with or without small bars beside them, reads as a table and is not used; values the reader will look up rather than compare go in a real table in the medium.
- A lane timeline only when order or overlap is itself the claim, such as a cutover that must land before a review ends. "When each started, and how much" is the running-total chart: each line starts on its first day and ends in its total.
- An interval claim is drawn as point and range. A rate shown without an interval, such as a mean of three runs, is a % bar that starts at zero, with its value at the bar end. A bar with an error bar on it is not used.
- One claim per figure. Score, cost, and time are separate figures or small panels that share row order, never one axis.
- A claim with no row here keeps the style below and borrows the form of a public figure that makes the same claim, such as a figure in a NeurIPS, ICLR, ICML, or ACL paper from the last two years or in a frontier lab's model report; note the source beside the figure's script.

## Style

**Color.** White background. The subject of the figure takes the accent; the rest is gray, light enough that the accent reads first and distinct enough that two comparisons stay apart. A muted or desaturated palette does not read at a glance.

| Token | Value | For |
| --- | --- | --- |
| Accent | `#2563EB` | The system, item, event, or path the page is about |
| Accent tint | `#A9C1F5` | An earlier version of the subject |
| Comparison 1 | `#9AA3B2` | The first compared item; arrows, lines, and non-focus dots |
| Comparison 2 | `#D5DAE2` | The second compared item's bars and further non-focus areas |
| Ink | `#111827` | Names and values |
| Muted text | `#6B7280` | Second lines, column heads, units, ticks |
| Hairline | `#EEF0F3` | Row separators and value gridlines |
| Panel | `#F3F4F6` | A group or owner |
| Accent face | `#E3ECFD` | A box that holds what counts or passes; what does not is a white card |

Thin marks, such as dots, ranges, and lines, of every compared item use Comparison 1 when each mark carries its own label; Comparison 2 is too light for them. No other hue appears: a pass or fail meaning uses the accent face and a white card rather than green and red.

**Type.** Pretendard for Korean and Latin, falling back to Noto Sans KR. Row and panel names 14 px, values and labels 12.5 to 13.5 px, second lines and ticks 11.5 px, nothing below 11 px at the drawn width. Bold for names and for the subject's values. No monospace except for literal code.

**Text in the figure.** Noun phrases only: names, values, units, column heads, and short arrow labels. No title, sentence, or takeaway inside the image. Label marks directly; a legend appears only when labels cannot sit on the marks, as one line at the top with the subject first in bold ink. Text stays horizontal; long names call for horizontal bars. Names in the figure follow the destination's glossary when it has one, such as a repository's terminology file: the term the surrounding text uses, and none the glossary rules out.

**Read without the page.** A figure gets copied into slides, threads, and other pages without the text around it, so the image alone says what is compared, on what metric, and in what unit. A model appears under its full published name and variant, such as `Claude Opus 5.5` or `Gemma 3 27B IT (FP8)`, never a size or nickname; a system under its product or version name. Run IDs, experiment aliases, PR numbers, internal codenames, and run dates stay out of the image. The top-right line or column head names the metric with its unit, such as "Median latency (s) · 500 requests", and a legend entry uses the same full name as the text.

**Numbers.** A mark carries one value, such as `67%`, never a fraction such as `12/18` beside it. Each denominator appears once: per row in the gray second line, such as "40 items", or per figure at the top right, such as "Pass rate · mean of 3 runs". Only a mark with a different count carries a small gray tag, such as "2 runs"; a system without data shows "no runs" in its place. A unit is written once, in a column head or the top-right line.

**Surfaces.** Fills instead of outlines: panels in `#F3F4F6`, white cards inside them, radius 8 to 14 px, spacing to separate groups. No borders, shadows, gradients, icons, or emoji. The white background is baked into the image, so a figure reads as a white card on a dark page; a transparent PNG with dark text disappears there.

**Caption.** One line of text in the medium, outside the image: what the figure shows and its n, such as "Pass rate per task set, mean of 3 runs". The conclusion is the sentence above the figure, not the caption and not a title.

## Media

| Medium | Drawn width | Deliver | Caption |
| --- | --- | --- | --- |
| Notion | 720 px; 960 on a full-width page | 2x PNG, uploaded | The image caption, `![caption](file-upload://<id>)`; `write-notion` covers the upload |
| Claude artifact | 720 px; the inline SVG scales to the column | The SVG inline inside the page, or the 2x PNG | A line of text under the figure |
| PDF report | 720 px; the inline SVG scales to the text column | The SVG inline in the report's HTML, printed by `render.py --pdf` | A line of text under the figure |
| Repository docs | 720 px | 2x PNG committed beside the script that draws it | A line of text under the image |

One light image per figure in every medium: no dark variant, because the baked white card reads on both themes.

## Draw, render, check

The scripts need Python 3.10+ and Google Chrome or Chromium, found on `PATH`, at the macOS application path, or through `CHROME`; they install nothing. Without Pretendard installed the text falls back and the check says so.

1. Copy the function for the form from [scripts/examples.py](scripts/examples.py) into a figure script beside a copy of [scripts/figkit.py](scripts/figkit.py), or run it with `PYTHONPATH` set to this skill's `scripts`. Replace the data and labels; keep the tokens and helpers from `figkit`. The rendered examples are in `assets/examples/`.
2. Write the page with `figkit.save(path, figkit.svg(body, height))`. For an artifact or a PDF report, put the `figkit.svg(...)` element into the page instead.
3. Render and check:

```bash
python3 scripts/render.py figure.html            # figure.png at 2x, beside the page
python3 scripts/render.py *.html --width 960     # a full-width figure
python3 scripts/render.py report.html --pdf      # also print the page to PDF
python3 scripts/examples.py --out <dir>          # every example form
```

`render.py` measures the page height, then checks every label: clipped at the figure edge, overlapping another label, smaller than 11 px, or set without Pretendard. It exits 1 on any finding and confirms the PNG is exactly twice the drawn size. The check does not see a label covering a mark, a wrong color, or a figure that answers the wrong question, so open the PNG at about the width it is shown and read every label before delivering, as someone who has only the image: what is compared, on what metric and unit, and which mark is the subject. Render again whenever a label or number changes.

## Redrawing existing figures

Redrawing old figures in this style changes their look, never their values.

- Take each value from the source data when it exists, such as the results file or measurement record behind the figure. Without it, take only the numbers printed as labels in the old figure. Never estimate a value from a bar length or a dot position.
- An old chart with neither source data nor number labels stays as it is. A structure or flow diagram is redrawn from the words in it. For example, a bar chart labelled 41% and 58% is redrawn from those two labels, and the same chart without labels is left alone.
- When the old caption states a conclusion, the new caption keeps only what the figure shows and its n, and the conclusion moves into the text above the figure.
- A set that spans several forms starts with one redrawn figure per form, shown beside its original. Draw the rest after the owner approves those.

## Gotchas

- A plotting library's default chart, such as a matplotlib PNG, carries its own fonts, frame, ticks, and colors; document owners rejected it repeatedly as a report figure even after restyling. Draw the SVG with `figkit` instead.
- A Chromium PDF of Pretendard text with tabular figures or other OpenType features enabled lost the text layer for those glyphs: digits copied as private-use characters. `figkit` sets no `font-variant-numeric` or `font-feature-settings` and turns ligatures off; keep it that way for any figure that ends in a PDF.
