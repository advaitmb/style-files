---
name: design-language
description: Design language for every visual, including figures, charts, plots, diagrams, pages, slides and HTML artifacts. Use it before making or restyling any of them. Its rules replace your own design defaults and any other design or chart guidance.
---

# Design language

These rules apply to every visual a project makes: pages, charts, diagrams, paper figures and slides. A chart should be able to move from a meeting page into a paper unchanged. They replace your own design defaults, and any other chart or design skill that is loaded.

Paths below are relative to this skill's folder:

| Path | Contents |
|---|---|
| `style/design.mplstyle` | Chart style |
| `style/design.css` | Page style |
| `charts/example.py` | Chart example |
| `diagrams/px.py` and `diagrams/example.py` | Diagram helpers and an example |
| `COLORS.md` | Template for a project's color list |

## Look

- Everything looks like a figure from a systems paper: a white background, black text, thin gray lines, and plain shapes with square corners. Color appears only where it carries meaning.
- Visuals are light only. Pages stay white in dark mode, like printed paper.
- Sections are separated by headings, white space and the occasional thin rule. They are never separated by cards, shadows, gradients or rounded boxes.

## Type

- **Source Serif 4** sets all reading text: titles, prose, chart labels, buttons and captions. Figure text is at least 7 pt at print size.
- **IBM Plex Mono** sets code and exact names: table names, task or file names, shell commands and paths.
- These two are the only fonts.

## Color

- Black and grays are the default for everything.
- Every color comes from Tableau 10: blue `#4e79a7`, orange `#f28e2b`, red `#e15759`, teal `#76b7b2`, green `#59a14f`, yellow `#edc948`, purple `#b07aa1`, pink `#ff9da7`, brown `#9c755f`, gray `#bab0ac`.
- Green means pass and red means fail. Always pair them with ✓ and ✗, because red and green look alike to colorblind readers.
- Each thing that needs a color gets one fixed color the first time it needs one, and keeps that color everywhere.
  - The color is recorded in the project's `COLORS.md`, at the project root. That file is the only source of truth for colors.
  - If the project has no `COLORS.md`, copy this skill's `COLORS.md` template to the project root before assigning the first color.
  - A project that keeps a glossary may move the list into the glossary.
- A color is unique within its group (for example models, systems, or diagram parts). A chart colors at most one group, and shows any other group by position, label or line style.
- The grays:

  | Use | Color |
  |---|---|
  | Ink | `#1a1a1a` |
  | Secondary text | `#5c5c5c` |
  | Dimmed text | `#9b9b9b` |
  | Faded marks | `#cfcfcf` |
  | Rules | `#d6d6d6` |
  | Time bands | `#ececea` |

## Words

- Use one fixed name for each thing. If the project has a glossary, every term on a page, label or caption comes from it. When a visual needs a term the glossary lacks, ask the owner first, then add the agreed term.
- Named things (models, products, systems) appear under their full official name. Use a fixed short name only where the full name doesn't fit. Internal IDs and vendor routes never appear in a figure.
- Text stands on its own. Read every label and caption as if the page around it were gone, and rewrite anything that sounds like part of a conversation ("the other four models", "same run as above").
- Labels inside figures are precise noun phrases that name the thing.
- Axis names use title case, with the unit in parentheses: "Peak Memory Use (GiB)", "Time (min)".
- A caption is "**Figure N.**" followed by complete sentences.
  - The first sentence states the finding.
  - Later sentences add only what the figure cannot show, written into the sentence: "..., in one run of the build task on an 8-core machine."
  - A caption leaves out what the axes, ticks and labels already show. Often the finding sentence is the whole caption.
- All other prose (descriptions, notes, introductions) is in complete sentences. Only headings and labels inside figures may be bare noun phrases.

## Numbers and units

- Memory is in MiB below 1 GiB, and in GiB from 1 GiB up: "626 MiB", "15.6 GiB". MB and GB never appear, because they count in powers of ten.
- Time is in seconds below 2 minutes, in minutes below 2 hours, and in hours above that: "45 s", "13.6 min", "2.1 h".
- Numbers keep about 3 significant digits: "0.37 vCPUs", "1,284 s". Percentages are whole numbers: "74%".
- Counts read "448 of 540" where the total matters. Use commas from 1,000 up.

## Pages

- The default page is a minimal short paper. It has one narrow column, the finding as the opening sentence, and then the figure that shows it. Leave out experiment names, dates, setup lines, method paragraphs, footers and side remarks unless the reader asks for them.
- Four other layouts are allowed when the content calls for them:
  - a step-through story
  - visualization first
  - a lab notebook
  - an explorer (a page for browsing many runs or records)
- Visualization first means the real chart comes first, with the point to notice highlighted in it. Key numbers live inside a chart, written on the mark they belong to. A page never opens with a row of big standalone numbers.
- Page styles live in `style/design.css`. Pages that must be a single file inline it.

## Highlighting

Each figure makes one point, or a few closely related ones, and the caption's first sentence states it. Pick the technique by what is pointed at:

1. **A few items among many.** The few are black, or their group's color, and the rest are light gray `#cfcfcf`.
2. **One moment or value.** Everything keeps its normal look, and a short label sits at that spot.
3. **A limit.** A thin dashed line marks it.
4. **A stretch of time.** A light gray band `#ececea` covers it.
5. **One series among several.** That series is in its color, and the others are light gray.

## Repeated trials

How a chart shows repeated trials of the same thing is decided per chart. Three common cases:

- With 5 or fewer values per group, draw each trial as its own dot.
- With many values per group, show the whole distribution.
- For pass and fail, give each trial its own ✓ or ✗.

## Charts

- Charts are made with matplotlib and `style/design.mplstyle`. One script saves a PDF for the paper and an SVG for a page. `charts/example.py` shows the pattern.
- The style follows Nature figures:
  - bold lowercase panel letters **a**, **b**, **c** (`ax.set_title("a")` draws one)
  - thin lines
  - left and bottom axes only
  - no grid
  - soft, flat colors
- A chart that needs hovering or clicking is drawn by hand in its page and follows the same rules.

## Diagrams

- Finished diagrams live in one slide deck per project, one diagram per slide. A slide downloads as a PDF for the paper or as an SVG for a page. Hand-drawn sketch tools are for rough sketches only.
- `diagrams/px.py` draws diagrams with python-pptx in this style, and `diagrams/example.py` shows how to use it. Uploading the `.pptx` to Google Drive as a presentation converts it to Google Slides.
- A diagram is complete on its own. From the diagram alone, a reader knows what each element holds and how it gets there: who writes it, when, and through which file. A box that carries only a name is incomplete.
- Boxes are plain white rectangles with a thin black outline (0.75 pt). Names inside them are in IBM Plex Mono, and descriptions are in Source Serif 4.
- A group of boxes sits in a thin gray frame (0.5 pt), labeled with what the group is.
- Lines are straight, with right-angle bends. Arrowheads appear only where direction matters.
- The highlighted part gets a heavier outline (1.75 pt).

## Setup

**Fonts.** Install Source Serif 4 and IBM Plex Mono from Google Fonts. On Linux, put the `.ttf` files in `~/.local/share/fonts`, then delete `~/.cache/matplotlib` once. matplotlib only finds the fonts after they're installed.

**Charts.** Run `pip install matplotlib`, then `plt.style.use("<this skill's folder>/style/design.mplstyle")`.

**Diagrams.** Run `pip install python-pptx lxml`, then `python <this skill's folder>/diagrams/example.py`.

## Still open

These questions are not decided yet. Ask the owner before settling one.

- How to draw proposed parts of a diagram that aren't built yet.
- Heading case.
- Tables on pages.
- Chart sizes for a paper.
- Conventions for hovering and clicking.
- Whether diagrams stay generated by a script or are edited by hand. Regenerating a deck makes a new file, so hand edits would be lost.
