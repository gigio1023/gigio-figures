# gigio-figures

Use `gigio-figures` to draw or check a chart, diagram or evaluation figure for a particular document. Start from the question, data and destination. Keep the document’s own visual language, figure generator and accessibility requirements. Architecture diagrams use thin group outlines, monochrome symbols and labelled arrows. Dense workflows can be split into an overview and detailed views with the same handoff.

The skill checks whether labels, units, denominators and observed values survive export. The report or researcher determines the claim, comparison set and uncertainty method.

## Install

```bash
npx --yes skills add 'gigio1023/gigio-figures#main' --skill gigio-figures --agent claude-code codex cursor --global --yes
```

Add or swap `--agent` values for other Skills CLI agents. Manual paths are in the guides for [Claude Code](.claude/INSTALL.md), [Codex](.codex/INSTALL.md), [Cursor](.cursor/INSTALL.md), and [Gemini CLI](.gemini/INSTALL.md).

The scripts need Python 3.10+ and Google Chrome or Chromium, and use Pretendard when it is installed. They install nothing and use no network.

## Usage

Example requests

```text
Chart these eval results for the Notion page.
이 결과를 노션에 넣을 그림으로 그려줘.
Redraw the figures in this report in one style.
시스템 구성도를 그리고 복잡한 부분은 상세도로 나눠줘.
```

Run the examples from `skills/gigio-figures/`.

```bash
python3 scripts/examples.py --out /tmp/figures      # every example form, HTML and 2x PNG
python3 scripts/examples.py --out /tmp/figures --only release-notes collection publication
python3 scripts/render.py figure.html               # render and check one figure page
python3 scripts/render.py report.html --pdf         # also print a report page to PDF
```

`render.py` measures each page, flags clipped or overlapping SVG labels and text smaller than 11 CSS px at the rendered scale, checks explicitly required fonts and confirms the PNG is twice the drawn size.

## Release notes workflow

![Three sources feed one draft. Missing citations cause a revision. Approved notes reach the site and subscribers through a queue.](skills/gigio-figures/assets/examples/release-notes.png)

The [collection and storage](skills/gigio-figures/assets/examples/collection.png) and [review and publication](skills/gigio-figures/assets/examples/publication.png) views share one handoff. The folder labelled 결과 취합 marks the collected material in both diagrams. Rendering this example requires a font with Korean glyphs.

## Forms

Every value and name in the examples is synthetic. [Forms](skills/gigio-figures/references/forms.md) gives each form's construction and the public figure it borrows from.

| | |
| --- | --- |
| ![Pass rate per task set for three models, one row per task set](skills/gigio-figures/assets/examples/comparison.png)<br>**Evaluation comparison.** One row per target, a % bar per system, the run count once at the top right. | ![Pass rate estimates with intervals for four models](skills/gigio-figures/assets/examples/intervals.png)<br>**Point and range.** For claims that rest on an interval. |
| ![Pass rate against cost per task on a log axis](skills/gigio-figures/assets/examples/tradeoff.png)<br>**Score against cost.** Settings of the subject joined, comparisons as gray dots. | ![Running ticket totals for three ticket types over a month](skills/gigio-figures/assets/examples/over-time.png)<br>**Running totals over time.** Observed counts by date with gaps between samples. |
| ![Build, test, and deploy minutes before and after](skills/gigio-figures/assets/examples/before-after.png)<br>**Before and after.** Paired bars on one scale, the good direction stated once. | ![CI steps of two runs on one time scale](skills/gigio-figures/assets/examples/waterfall.png)<br>**Run time and steps.** Each step starts where the previous one ended. |
| ![Three workstreams on a shared date axis with a cutover event](skills/gigio-figures/assets/examples/timeline.png)<br>**Order or overlap of periods.** Only when the sequence is the claim. | ![What counts as a solved task for three task kinds](skills/gigio-figures/assets/examples/rule.png)<br>**Decision rule.** Counts and does not count, per case. |
| ![Fifteen release criteria split into met, built but never run, and not met](skills/gigio-figures/assets/examples/breakdown.png)<br>**Breakdown of one total.** One stacked bar, counts in the segments. | ![Failed tasks by the step where they stopped, largest first](skills/gigio-figures/assets/examples/ranking.png)<br>**Ranking.** Where a total goes, largest first. |
| ![A client sends a request to a backend containing a lead agent, memory and three subagents](skills/gigio-figures/assets/examples/architecture.png)<br>**Structure and flow.** One ownership boundary, direct labels and a branch for parallel work. | ![Typing can resume before the preview finishes rendering](skills/gigio-figures/assets/examples/typing.svg)<br>**Event order.** The same completion marker anchors both rows. |

## Repository layout

- `skills/gigio-figures/SKILL.md`: figure selection, data integrity, rendering and redrawing
- `skills/gigio-figures/references/forms.md`: construction and source of each form
- `skills/gigio-figures/scripts/`: `figkit.py` tokens and SVG helpers, `render.py` renderer and label check, `examples.py` example generator, `release_notes.py` shared layouts for the workflow
- `skills/gigio-figures/assets/examples/`: the rendered examples
- `.claude/`, `.codex/`, `.cursor/`, `.gemini/`: harness installation guides

## Markdown authoring

Keep each natural-language Markdown paragraph on one source line, including prose within list items. Do not wrap prose to a column width; use editor soft wrapping.
