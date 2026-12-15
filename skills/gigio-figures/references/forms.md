# Forms

The layouts below use synthetic examples. [examples.py](../scripts/examples.py) generates the charts and architecture diagrams. Adapt the chart type, palette, dimensions, typography and annotation to the destination. The public figures are design references. They supply no measurements for these examples.

## Contents

- [Technical views](#technical-views), [structure and flow](#structure-and-flow) and [overview and detail views](#overview-and-detail-views)
- [Evaluation comparison](#evaluation-comparison), [point and range](#point-and-range), [score against cost](#score-against-cost) and [before and after](#before-and-after)
- [Run time and steps](#run-time-and-steps), [running totals over time](#running-totals-over-time) and [order or overlap of periods](#order-or-overlap-of-periods)
- [Breakdown of one total](#breakdown-of-one-total), [ranking](#ranking) and [decision rule](#decision-rule)

## Evaluation comparison

`comparison`, after the evaluation bars in Google's [Gemini 3 launch](https://blog.google/products/gemini/gemini-3/) and Anthropic's [Claude Opus 4.5 launch](https://www.anthropic.com/news/claude-opus-4-5): the subject first and in its own color, competitors in neutrals, values printed on the bars, no y-axis.

- Check measured zero, a tiny positive value and missing data separately. A zero gets a label and no bar. Keep proportional widths even below a pixel. An undefined rate gets a reason such as “no runs”.
- One row per target: its name in bold, then a gray line with its kind and denominator, such as "Public benchmark · 120 items". Every target that was scored appears, including those where a system has no runs, so the reader sees where the comparison is thin.
- Horizontal bars, one per system in legend order, starting at zero on one scale across all rows. The subject in the accent, an earlier version of it in the accent tint, two comparison systems in the two grays.
- The value at each bar end is a percentage only, bold in the accent for the subject. The run count appears once at the top right, such as "Pass rate · mean of 3 runs"; only a bar with a different count carries a small tag, such as "2 runs". A system without runs shows "no runs" in its place.
- No y-axis and no gridlines. Score, cost, and time are separate figures, or column panels in one figure that share the row order, each panel headed by its measure and unit once, such as "Cost per finding · USD". A row where no system has a value says so once across the panels.

## Point and range

`intervals`, after the overall quality dot plot in Notion's [model router post](https://www.notion.com/blog/inside-notions-upgraded-model-router-auto): names at the left, a dot with its interval on one scale, the value at the right, no legend.

- Use it when the claim rests on an interval: two systems whose ranges overlap or do not, or an estimate against a threshold. Without an interval, use bars.
- One row per system, sorted by the claim's order or by estimate. The interval is a 3 px line in the system's color, the estimate a dot on it with a white ring.
- The value at the right of the range, a percentage only. The scale's unit and n once at the top right, such as "Pass rate · 180 items"; the caption names the interval, such as "95% Wilson interval".
- Light vertical gridlines at round values and tick labels below. A dot scale need not start at zero; a bar scale must.

## Score against cost

`tradeoff`, after the quality against cost scatter in Notion's [model router post](https://www.notion.com/blog/inside-notions-upgraded-model-router-auto) and the effort chart in Anthropic's [Claude Opus 4.5 launch](https://www.anthropic.com/news/claude-opus-4-5).

- Cost on a log x-axis, named as such in the axis line at the bottom right: "Cost per task, USD, log scale". Score on the y-axis with its name written horizontally above the axis at the top left.
- The subject's settings, such as effort levels, as accent dots joined by a dotted accent line, each labelled with its setting; the system name once, bold, beside its strongest point.
- Each comparison system as a gray dot with its name beside it. No legend.
- Horizontal gridlines only. Time against score is the same form with time on the x-axis, as a separate figure.

## Before and after

Use this form for comparable **measurements**. For a change to a structure, sequence or set of properties, see [technical views](#technical-views).

`before_after`, after the paired bars in Google Research's [Agile Deliberation](https://research.google/blog/agile-deliberation-how-ai-helps-humans-define-the-gray-areas/) and the histogram in Linear's [CI rework post](https://linear.app/now/ci-bottleneck-reworked).

- After in the accent and before in gray on one shared scale; the after bar on top, the value at each bar end.
- Paired horizontal bars when several metrics share one unit. An overlaid histogram when the claim is about one metric's distribution.
- One line at the top: the legend for after and before, and at the right the unit and the good direction, such as "Minutes, lower is better".

## Run time and steps

`waterfall`, after the job-step waterfall in Linear's [CI rework post](https://linear.app/now/ci-bottleneck-reworked).

- One row per step with its name at the left and its duration right-aligned in gray. Each bar starts where the previous step ended.
- Two runs stacked on the same time scale, each headed by its name and total. The run the page is about is in the accent, the other in light gray.

## Running totals over time

`over_time`, after the end-labelled lines in Linear's [CI rework post](https://linear.app/now/ci-bottleneck-reworked) and the Vending-Bench 2 line chart in Google's [Gemini 3 launch](https://blog.google/products/gemini/gemini-3/).

- Plot the observed count at each sample date. In this daily example, connect only consecutive dates. A single observation on the last day gets one dot. Leave missing dates empty.
- Label the last observed point with the count and series name. Mark the release date separately. The first observation need not be the first occurrence.
- Use one shared date axis. Distinguish series by shape, direct labels or separate panels when color alone is ambiguous.
- When totals differ by more than about 30 times, small multiples with their own y-scales replace one panel, each labelled with its scale.

## Breakdown of one total

`breakdown`, after the part-to-whole stacked bar in the [FT Visual Vocabulary](https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary).

- Derive the total from mutually exclusive counts. Use a list of counts when the total is zero or a label cannot fit in a segment.
- Use it when one total splits into a few states, such as criteria met, built but never run, and not met. More than about five states go in a ranking instead.
- One bar across the width, a segment per state with a 3 px gap, the count inside each segment, and the state's name under its segment's left edge.
- The state the page is about in the accent with white text; the others in the two grays with ink text, since white text on `#9AA3B2` falls below 3:1. The total once at the top left, such as "Release criteria · 15".

## Ranking

`ranking`, after the sorted percent bars in Linear's [CI rework post](https://linear.app/now/ci-bottleneck-reworked).

- Use it for where a total goes, such as the step at which failed tasks stopped, or any one measure across many items, sorted largest first unless the items have their own order, such as pipeline stages.
- One row per item: its name in bold and a gray second line that says what it means. One bar per row from zero, the value at the bar end.
- The item the page is about in the accent; the others in Comparison 1. The total once at the top right, such as "Failed tasks · 201".

## Order or overlap of periods

`timeline`, after the timeline in Anthropic's [postmortem of three recent issues](https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues). Use it only when the sequence or the overlap is itself the claim.

- One lane per workstream with the lane name at the left and one shared date axis at the bottom.
- A dot for each event with its label above it. The event the page is about is larger, in the accent, with a dotted drop line to its date, which is bold on the axis.
- The lane the page is about is in the accent; other lanes are light gray with gray dots. A dashed segment marks planned time.

## Decision rule

`rule`, after the in-scope and out-of-scope lists in Google Research's [Agile Deliberation](https://research.google/blog/agile-deliberation-how-ai-helps-humans-define-the-gray-areas/).

- One filled panel per case with its name at the top.
- Inside each panel, what counts sits in an accent-face box `#E3ECFD` with ink text and what does not in a white card with muted text. The row meaning is written once at the left, "Counts" in the accent. A case with no does-not-count row leaves the space empty; a short muted note may sit under a card.
- At most three cases and two outcomes per figure, each bar one short noun phrase. A larger rule is split into figures or goes in a table.

## Technical views

Pick the view that lets the reader answer the primary question directly. Retain the requested detail in the document. Keep exceptions that could change the answer beside the relevant element.

| Reader question | View | What stays aligned |
|---|---|---|
| Which settings changed? | Table with previous and current values | One property per row |
| Which connection changed? | Paired diagrams | Same component positions, changed link marked in place |
| What do these roles share? | One common element with a labelled grouping or connections | Peer roles at the same level |
| When can work resume? | Aligned lanes | Same reference event across lanes |
| Who acts next? | Sequence or swimlanes | Participants and message order |

In the [paired lanes example](../assets/examples/typing.svg), an editor may block typing until a preview finishes rendering. In a later version, typing can resume while the preview renders. Align the start and completion of rendering in both rows and mark when typing is available. State that the drawing shows order only. Keep measured latency and implementation settings in their own text or table. For the separate question of which clients share the renderer, show the renderer once.

A list of old problems and a list of new components can suggest false matches. Pair them only when the source connects them. Use arrows for a specific event, dependency or transfer a reader can name. Label what moves or what one element does to another. Keep shared implementation distinct from shared runtime state.

For a new relationship or a style study, inspect a relevant original figure at reading size. Borrow the alignment, emphasis or order of disclosure that solves the same problem. Carry over only those decisions. Leave out the source’s brand palette, decorative framing, corner radii and UI styling. Use the destination typography and verified facts. Skip a fresh search when an existing example fits.

- In [Anthropic's Rust migration, figure 2](https://www.anthropic.com/research/migrating-api-to-rust), both versions follow the same sequence. The three crossings are marked at the boundaries. Later diagrams isolate individual feedback loops while keeping the others in view.
- In [OpenAI's Performance Factory](https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast/), the workflow identifies the participant at each step. For a static export, keep the handoff visible without playback.

## Structure and flow

The [architecture example](../assets/examples/architecture.png) borrows the division of responsibilities from [Anthropic’s multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) and the group outlines and open arrowheads from the [AWS architecture toolkit](https://aws.amazon.com/architecture/icons/). The symbols are original and need no downloads.

- Draw a boundary only when it explains ownership, deployment or a shared responsibility. Name that relationship if readers might mistake shared code for shared runtime state. Use service logos only when the source identifies the provider and service.
- Place the client outside the backend. Separate the request and report arrows, mark optional memory access with a dashed arrow and give the three parallel tasks a common branch. Keep vertical connectors clear of the label beneath each icon.
- Keep text off group borders. Move long explanations to the caption. For a single relationship, a direct connection and short label can be enough.

## Overview and detail views

In the [release notes overview](../assets/examples/release-notes.png), four boundaries organize thirteen components. Three sources feed one draft. A missing citation sends the draft back for revision. An editor approves publication to two channels. The two details in [release_notes.py](../scripts/release_notes.py) reuse the same components and routes.

- [Collection and storage](../assets/examples/collection.png) ends at 결과 취합, where the three inputs meet. The extra space lets the diagram label both the requests and the results.
- [Review and publication](../assets/examples/publication.png) starts with 결과 취합 just outside the review boundary. Keep the revision loop and the approval condition visible so the reader can tell which drafts reach the queue.

At 720 CSS px the overview fits. At 540 CSS px its smallest label falls below 9 px. Use the two detail views at that width. On narrower screens, lay out the flow vertically and check again. Keep the labels, symbols and direction of each transfer consistent. In an interactive document, let readers switch between the overview and details. In print, place the details next to the discussion they support.
