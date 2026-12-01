# gigio-figures

One figure style for coding agents. The `gigio-figures` skill sets the look of every figure and chart in Notion pages, Claude artifacts, PDF reports, and repository docs: the form chosen by the claim and borrowed from a public figure, one vivid blue accent with gray comparisons on white, noun-phrase labels without a title, percentages with each denominator shown once, a one-line caption outside the image, and HTML/SVG rendered by headless Chrome to a 2x PNG with the white background baked in.

Other skills decide what a figure claims and point here for how it looks, such as [`results-report`](https://github.com/gigio1023/gigio-skills/tree/main/skills/minimal/results-report) for the claims and intervals of a results report and [`write-notion`](https://github.com/gigio1023/gigio-skills/tree/main/skills/minimal/write-notion) for uploading figures to Notion.

## Install

```bash
npx --yes skills add 'gigio1023/gigio-figures#main' --skill gigio-figures --agent claude-code codex cursor --global --yes
```

Add or swap `--agent` values for other Skills CLI agents. Manual paths are in the guides for [Claude Code](.claude/INSTALL.md), [Codex](.codex/INSTALL.md), [Cursor](.cursor/INSTALL.md), and [Gemini CLI](.gemini/INSTALL.md).

The scripts need Python 3.10+ and Google Chrome or Chromium, and use Pretendard when it is installed. They install nothing and use no network.

## Usage

Ask naturally:

```text
Chart these eval results for the Notion page.
이 결과를 노션에 넣을 그림으로 그려줘.
Redraw the figures in this report in one style.
```

From `skills/gigio-figures/`:

```bash
python3 scripts/examples.py --out /tmp/figures      # every example form, HTML and 2x PNG
python3 scripts/render.py figure.html               # render and check one figure page
python3 scripts/render.py report.html --pdf         # also print a report page to PDF
```

`render.py` measures each page, flags labels that are clipped, overlap, are smaller than 11 px, or fell back from Pretendard, and confirms the PNG is twice the drawn size.

## Forms

Every value and name in the examples is synthetic. [Forms](skills/gigio-figures/references/forms.md) gives each form's construction and the public figure it borrows from.

| | |
| --- | --- |
| ![Pass rate per task set for three models, one row per task set](skills/gigio-figures/assets/examples/comparison.png)<br>**Evaluation comparison.** One row per target, a % bar per system, the run count once at the top right. | ![Pass rate estimates with intervals for four models](skills/gigio-figures/assets/examples/intervals.png)<br>**Point and range.** For claims that rest on an interval. |
| ![Pass rate against cost per task on a log axis](skills/gigio-figures/assets/examples/tradeoff.png)<br>**Score against cost.** Settings of the subject joined, comparisons as gray dots. | ![Running ticket totals for three ticket types over a month](skills/gigio-figures/assets/examples/over-time.png)<br>**Running totals over time.** When each item started and how much of it came. |
| ![Build, test, and deploy minutes before and after](skills/gigio-figures/assets/examples/before-after.png)<br>**Before and after.** Paired bars on one scale, the good direction stated once. | ![CI steps of two runs on one time scale](skills/gigio-figures/assets/examples/waterfall.png)<br>**Run time and steps.** Each step starts where the previous one ended. |
| ![Three workstreams on a shared date axis with a cutover event](skills/gigio-figures/assets/examples/timeline.png)<br>**Order or overlap of periods.** Only when the sequence is the claim. | ![What counts as a solved task for three task kinds](skills/gigio-figures/assets/examples/rule.png)<br>**Decision rule.** Counts and does not count, per case. |
| ![Fifteen release criteria split into met, built but never run, and not met](skills/gigio-figures/assets/examples/breakdown.png)<br>**Breakdown of one total.** One stacked bar, counts in the segments. | ![Failed tasks by the step where they stopped, largest first](skills/gigio-figures/assets/examples/ranking.png)<br>**Ranking.** Where a total goes, largest first. |
| ![Client and backend panels with a lead agent, memory, and subagents](skills/gigio-figures/assets/examples/architecture.png)<br>**Structure and flow.** Owner panels, white cards, one accent card. | |

## Repository layout

- `skills/gigio-figures/SKILL.md`: forms by claim, style tokens, media, rendering, redrawing existing figures
- `skills/gigio-figures/references/forms.md`: construction and source of each form
- `skills/gigio-figures/scripts/`: `figkit.py` tokens and SVG helpers, `render.py` renderer and label check, `examples.py` one example per form
- `skills/gigio-figures/assets/examples/`: the rendered examples
- `.claude/`, `.codex/`, `.cursor/`, `.gemini/`: harness installation guides

## Markdown authoring

Keep each natural-language Markdown paragraph on one source line, including prose within list items. Do not wrap prose to a column width; use editor soft wrapping.
