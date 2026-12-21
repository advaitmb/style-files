# Figure design system

One form for each unit in every figure of the paper. `token_sheet.pdf` shows every unit, drawn by the same helpers in
`acm.py` that the figures use. This file records the decisions behind the sheet.

## Decisions

- **A state is a separate unit from a condition.** A state (relief, trust, an urge) is a step on a pathway. It
  changes, and the pathway passes through it, so it is drawn as an ellipse in line with the other steps. A condition
  (has OCD, C = a) is a fact that acts on a pathway from outside it. It is drawn as a purple rectangle that points
  onto the pathway, or as a purple frame around everything it applies to.
- **Valence and timing are two separate dimensions.** Valence is shown by color and mark: red with a cross for
  harmful, green with a check mark for protective or beneficial, and ink for an impact whose direction is not stated.
  Timing is shown in words ("now", "later") and, where a figure compares times, by the gray time band. Color never
  shows timing.
- **U, A and B boxes have no fill.** The letter in Inconsolata tells the sides apart, and every caption defines it.
  A navy fill for A would use color for a second meaning and would need white text. It would also make A look more
  important than U.

## Rules every figure keeps

- Draw at 506 pt, the acmart text width, and place the figure at `width=\linewidth`. No text is smaller than 7 pt.
- Text is ink `#1a1a1a` or secondary gray `#5c5c5c`. Color goes only on outlines and marks, which need 3:1 contrast.
- A dashed line means a limit or a boundary. A dashed box means one pathway only, or a missing behavior.
- A 1.75 pt outline marks the one part a figure points to.
- Square corners and no shadows. The only fills are the time band and illustrative bars.
