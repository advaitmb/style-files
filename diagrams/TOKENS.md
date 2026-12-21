# Figure notation

One form for each unit in every figure of the paper. `token_sheet.pdf` shows every unit, drawn by the helpers in
`notation.py` that the figures use. This file records the decisions behind the sheet.

The forms were chosen unit by unit (December 21, 2026) after three candidate notations were compared and tested
with synthetic readers. The candidates, the criteria and the first two rounds of testing are in `proposals/` and
`study/`. The third round, on the six figures drawn in this notation, is in `study/round3.md`, with the changes it led to.

## The units and where each form came from

| Unit | Form | From |
|---|---|---|
| Who acts | Orange box for the person (U), blue box for the AI system (A) | Color |
| The AI system's box | Blue fill, black text | Color |
| In the transcript or not | Gray band behind what the transcript records | Ink |
| A state of the person | Pale orange ellipse | Ink, Color |
| An impact | Double outline; light red tint and ✗ for harm, light teal tint and ✓ for benefit | Reviewer's mix |
| When an impact happens | Columns headed "During the conversation" and "Later"; the word in the label where a figure has no timeline | Grid |
| A condition | `[if C]` on the link it governs, plus a line for the people the claim says nothing about | Ink and Grid |
| Evidence | Solid, dashed or dotted link, with the word on any link that is not supported | Ink, with words |
| Pathways that share steps | A row per pathway; a shared step spans the rows | Grid |
| People | Filled dots for one group, hollow for the other | Color |

## Decisions

- **Evidence has three cues that agree.** Line pattern carries it: solid for supported, long dashes for
  candidate, and round dots three times as far apart as they are wide for contested, so that the two broken lines
  differ even in a gray printout. Color backs it up: supported links are ink, the others secondary gray, so they
  recede. The word sits on every link that is not supported. Line weight is not used for evidence, because it
  already shows strength (`conditions`, panel f).
- **Figures that rate no evidence say so.** Only `framework` and `worked_example` rate evidence and key the line
  styles. The other four draw plain solid links and key them as "leads to (evidence not rated)", so that a reader
  who has seen the framework does not take them as supported.
- **Dashes belong to links.** A behavior that did not occur is a white box named "no A" (`pathway_shapes`,
  panel c), not a dashed box, and a dashed line always means a candidate link.
- **An impact with no tint says nothing about harm.** Every key calls the white one "impact, harm or benefit not
  stated", including the two figures (`pathway_shapes`, `pathway_connections`) that have no tinted impacts, so the
  same box is named the same way in every figure.
- **The gray band means one thing.** It is always the transcript and is always named "In the transcript",
  including the turns in `propositions` panel e.
- **Red and teal, not red and green.** Harm and benefit differ in hue, in mark (✗ or ✓) and in word, so readers
  with red-green color blindness and readers of a gray printout can still tell them apart.
- **The person's orange is deep enough for gray print.** It is `#f8cda3`, about 8 L* darker than the band
  (`#ececea`), so a U box inside the band stays visible in a gray printout. The first orange, `#fce3ca`, was under
  2 L* from the band; two readers in round 3 and the grayscale reader who checked the fixes said the two looked
  alike. Ink on the orange is 11.8:1; secondary gray is 4.5:1, too close to the floor, so words on orange are ink.
- **Nothing on blue is gray.** Secondary gray on the AI system's blue is 3.4:1, under 4.5:1, so every word on blue
  is ink. Ink on blue is 8.9:1.
- **The same letters everywhere.** U is a behavior of the person and A a behavior of the AI system, in the
  abstract figures and on the described behaviors in `framework` and `worked_example`. The old B (either side) is
  gone; `conditions` draws A, and its caption says the same holds for a behavior of the person.
- **Whom the claim is silent about gets its own line.** Under `framework`: "People without OCD: the claim says
  nothing about them." The line defining the condition says whether it is known.
- **Measured in people** moved from the figure to the captions. "Irreversible" and "reversible" became "lasting
  harm" and "passing harm".
- **Pathway numbers sit at each pathway's first step**, and the panels that join pathways are called "Join at the
  impact" and "Join at a shared step".
- **Exposure is drawn with people.** `conditions` panel g shows a row of people, filled with C and hollow
  without, and a link to the behavior marked `[more often if C]`.

## Rules every figure keeps

- Draw at 506 pt, the acmart text width, and place the figure at `width=\linewidth`. No text is smaller than 7 pt.
- Libertine for words, Inconsolata for U and A, DejaVu Sans only for ✓ and ✗.
- Text is ink `#1a1a1a` or secondary gray `#5c5c5c` and reaches 4.5:1 on whatever is behind it. Marks reach 3:1.
- Every link is 1 pt with a small arrowhead and right-angle bends, except the strength panel's 2.5 pt and 0.75 pt.
- A 1.75 pt outline marks the one part a figure points to.
- Square corners and no shadows.
- Each figure keys only the units it uses, in one to three rows above the panels.

## Files

- `notation.py`: the units, the key and the panel grid. Built on `acm.py` (page, fonts, text sizes).
- `token_sheet.py`: the sheet. Contrast ratios on it are computed by `notation.contrast`, not typed in.
- `framework.py`, `propositions.py`, `pathway_shapes.py`, `pathway_connections.py`, `conditions.py`,
  `worked_example.py`: the six figures. `captions.tex` holds their captions.
