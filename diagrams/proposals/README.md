# Three ways to draw the paper's figures

The paper's figures name the same nine things again and again: who acts, the transcript, a state of the person, an
impact, its timing, a condition, evidence, pathways that share steps, and people. This folder asks whether the current
way of drawing each one is the best, tries the alternatives, and turns the best of them into three complete notations
to choose from. Each notation draws the same three test figures, so only the notation differs.

- `ink.py`, `hue.py` and `grid.py` draw the three notations; `out/` holds the slides, PDFs and 300 dpi PNGs.
- `../study/round1.md` tests the current figures and the original drafts; `../study/round2.md` tests the three
  notations. The prompts, coded answers and tallies are in `../study/`.
- The notation picked from these, unit by unit, is in `../TOKENS.md`; `../study/round3.md` tests it on all six
  figures.

## The criteria

Each form was judged on eight tests. The first six come from Moody's "Physics of Notations" (IEEE Transactions on
Software Engineering, 2009), cut to what matters for figures in a paper; the last two are practical.

1. **One meaning per form.** A form never stands for two things, and a thing never takes two forms.
2. **Tell apart at a glance.** Kinds of things differ in more than one visual variable, at print size.
3. **Form suggests meaning.** A reader could guess the meaning before reading the key.
4. **Same form in every figure.** A reader learns it once.
5. **Few forms to learn.** About six kinds of mark at most.
6. **Words with the picture.** Every form also has a label or a mark, so no reader depends on the shape alone.
7. **Survives print.** 7 pt text at 4.5:1, marks at 3:1, readable in black and white and with red-green color
   blindness.
8. **Easy to draw the same way.** A coauthor can follow the rule in PowerPoint without the scripts.

## The alternatives, unit by unit

"Tested" means the form appears in one of the three notations and went through round 2.

**1. Who acts, the person or the AI system**

| Form | Strong on | Weak on | Verdict |
| --- | --- | --- | --- |
| Empty boxes with letters U and A (current) | 5, 8 | 2, 3: the letter is the only cue | replace |
| White box for the person, black box for the AI | 2, 7: decoded at a glance, even in gray | 3: black reads as emphasis | tested (Ink) |
| Orange for the person, blue for the AI | 2, 3 | 7: needs a lightness gap to survive gray | tested (Color) |
| A lane per actor | 2, 3 | 4: abstract figures have no lanes, so they fall back on letters | tested (Grid) |
| Chat bubbles, the person's on the right | 3 for transcript excerpts | 4: only works for transcripts; 8 | not tested |
| Icons for a person and a computer | 3 | 5, 8; the design language rules out decoration | ruled out |

**2. In the transcript or not**

| Form | Strong on | Weak on | Verdict |
| --- | --- | --- | --- |
| Dashed line labeled "transcript ends" (current) | 8 | 1: dashes meant four things in the drafts | replace |
| Gray band behind the transcript | 2, 3 | 1 if gray also marks anything else | tested (Ink) |
| Thin frame around the transcript | 8 | 2: a frame is a weak cue | tested (Color) |
| Lanes above a heavy rule | 2, 3, 6: the lanes say so in words | uses height | tested (Grid) |

**3. A state of the person**

| Form | Strong on | Weak on | Verdict |
| --- | --- | --- | --- |
| Ellipse (the convention for unobserved variables in structural equation models) | 2, 3 | | tested (Ink, Color) |
| The same box as everything else, told apart by its lane | 5 | 2: three of three readers could not tell it from a behavior | tested (Grid) |
| Words on the line, no box | 5 | a pathway passes through a state, so it needs a node | ruled out |

**4. An impact, and whether it harms or helps**

| Form | Strong on | Weak on | Verdict |
| --- | --- | --- | --- |
| Box with a red or green outline and ✗ or ✓ (current) | 6 | 7: red and green alone fail for color-blind readers | keep the marks |
| Double outline, with ✗ or ✓ in ink | 2, 3: read as "outcome" at a glance; 7 | | tested (Ink) |
| Red or teal fill, with ✗ or ✓ | 2, 3 | 1: fills already mean "who acts" | tested (Color) |
| Plain box in the impact row | 5 | 2 | tested (Grid) |

Teal replaces green in Color and Grid: red against teal survives red-green color blindness, red against green does
not.

**5. When an impact happens**

| Form | Strong on | Weak on | Verdict |
| --- | --- | --- | --- |
| The word "later" in the impact (current) | 6, 8 | 2 | tested (Ink, Color) |
| Columns headed "During the conversation" and "Later" | 2, 3 | needs a timeline layout | tested (Grid) |
| Gray time band (the propositions figure) | 2 | 1 if gray means anything else | keep where time is the point |

**6. A condition: a fact about the person or the situation that acts on a pathway**

| Form | Strong on | Weak on | Verdict |
| --- | --- | --- | --- |
| Purple box in line, or a purple frame (current) | 2 | 1: two forms; read as a step in round 1 | replace |
| The condition written on the link it governs, `[if C]` (a guard in UML) | 3, 5: no reader took it for a step | 2: small; two bracket forms in the framework | tested (Ink) |
| Purple box with an arrow onto the link, or a bar end where it blocks (a moderator, as in Baron and Kenny) | 2, 3 for readers who know moderators | 1: box and region; two of three read it as a step at first | tested (Color) |
| One row per group of people (strata) | 3, 4: all seven panels become one kind of diagram, and it says who the claim is silent about | uses space | tested (Grid) |
| Decision diamond | 3 for flowchart readers | reads as a choice in time, not a fact about a person | ruled out |

**7. Evidence for each link and for the whole claim**

| Form | Strong on | Weak on | Verdict |
| --- | --- | --- | --- |
| Brown tag boxes (current) | 6 | 1, 2: read as steps in round 1 | replace |
| Line style: solid supported, dashed candidate, dotted contested | 2, 7: sits on the link itself | 3: two of three needed the key; dashes then mean nothing else | tested (Ink) |
| Filled, half and hollow dots (Harvey balls) | 3: fuller means stronger | 1: dots also mean people; which link a dot rates is unclear | tested (Color) |
| An evidence strip under the links, with spans | 3, 6 | 4: three of three could not tell which link a span rates | tested (Grid) |
| Line weight | 2 | 1: weight already means strength | ruled out |

**8. Several pathways and the steps they share**

| Form | Strong on | Weak on | Verdict |
| --- | --- | --- | --- |
| Dashed outline around each pathway (current) | 3 | 1: dashes again | replace |
| Numbers 1, 2, 3 and arrows that converge | 5, 8 | 2: three of three found the numbers small or far away | tested (Ink) |
| Gray wash behind each pathway's own steps | 2 | 1: in gray print it matches the condition region | tested (Color) |
| One row per pathway; a shared step spans the rows | 2, 3 | 4: rows meant other things in other figures | tested (Grid) |
| Metro-map lines, one per pathway, running together through shared steps | 2, 3 for many pathways | needs a hue per pathway; 8 | not tested |

**9. People, and how many are exposed**

| Form | Strong on | Weak on | Verdict |
| --- | --- | --- | --- |
| Dots, one per person (current) | 3 | 4: a different kind of diagram from its neighbors, in every notation | tested (all) |
| Filled and hollow dots for two groups | 2, 7 | | tested (Color) |
| A fraction or a bar ("1 in 5") | precise | abstract in a schematic | for real data only |

## The three notations

| Unit | Ink: shape and line | Color: hue for roles | Grid: position in a labeled grid |
| --- | --- | --- | --- |
| Who acts | white box, person; black box, AI | orange, person; blue, AI | a lane each |
| Transcript | gray band | thin frame | lanes above a heavy rule |
| State | ellipse | pale orange ellipse | box in the state lane |
| Impact | double outline, ✗ or ✓ | red or teal fill, ✗ or ✓ | box in the impact lane, ✗ or ✓ |
| Timing | word | word | column |
| Condition | `[if C]` on the link; a bracket under a span | purple box and arrow (bar end: blocks); purple wash over a span | a row per group, "people without it" included |
| Evidence | solid, dashed, dotted link | ● ◐ ○ beside the link | strip of spans under the links |
| Shared steps | numbered pathways, converging arrows | gray wash per pathway | rows; shared steps span them |
| People | dots | filled and hollow dots | dots in rows |

### Ink

![Ink, framework](out/ink_framework.png)
![Ink, conditions](out/ink_conditions.png)
![Ink, connections](out/ink_connections.png)

### Color

![Color, framework](out/color_framework.png)
![Color, conditions](out/color_conditions.png)
![Color, connections](out/color_connections.png)

### Grid

![Grid, framework](out/grid_framework.png)
![Grid, conditions](out/grid_conditions.png)
![Grid, connections](out/grid_connections.png)

## What worked and what did not

Details and counts are in `../study/round2.md`. In short:

- **No notation won outright.** Readers answered 57, 57 and 60 of 60 questions correctly and rated every figure
  alike. The words carry the facts; the notation decides how fast a reader finds them and what they misread.
- **Ink's shapes were the easiest to decode.** At a glance every Ink reader named the person's box, the AI's box, the
  state, the impact and the transcript, and guessed that the line style rates evidence. It printed in gray with
  nothing lost. Its weak spots were the second, gray arrow and the pathway numbers.
- **Color was the quickest to learn but the least consistent.** Its readers had the most to say about forms that
  change between figures (the condition as box or region, the impact tinted or white) and about dots that mean both
  evidence and people. Two of three first read its condition box as a step.
- **Grid said the most in words and was the only one to get "who the claim covers" right.** Its row for people
  without the condition fixed a misreading that all six other readers made. But one box shape for everything, and
  rows that mean different things in different figures, cost it at a glance.

## Fixes needed whatever we choose

1. **Name behaviors the same way everywhere.** All nine readers noticed B in one figure, U and A in another, and words
   in the framework. Drop B: use A where the claim is about the AI's behavior, or a box that says "behavior". In the
   framework, add the U or A to each behavior box.
2. **One kind of arrow.** The gray "the conversation goes on" arrow confused all six Ink and Color readers; Grid, with
   one arrow, had none of that. Show turn order by position, and draw the repeat as the next exchange.
3. **Say who the claim is silent about,** in its own row or line, and move "unknown unless the data say so" next to
   the condition it qualifies.
4. **Rename "Meet partway".** All nine readers read it as a typo. "Join at a shared step" says the same thing.
5. **Move "measured in people" to the caption,** and write "✗ harm that lasts" and "✗ harm that passes" in place of
   "irreversible" and "reversible".
6. **Rethink the exposure panel.** In every notation it reads as a different kind of diagram (8 of 9 readers). Grid's
   rows come closest; it could also leave the conditions figure.
7. **Put each pathway's number at its first step,** not in a margin.

## A starting point for our conversation

My recommendation is a hybrid with Ink as the base, because its forms were decoded at a glance and survive print:
the ellipse for states, the double outline for impacts, and the line style for evidence, with the word written on
any link that is not "supported". From Grid it would take the row for people the claim is silent about, the time
columns where a figure has a timeline, and boxes that span rows for shared steps. From Color it would take hue as an
optional second cue for the person and the AI on screen, never as the only cue.

The choices that are yours:

1. **Base:** shape and line (Ink) or hue (Color). I lean to Ink, with hue as a second cue.
2. **Conditions:** `[if C]` on the link (no reader took it for a step), the moderator box (the reviewer's pick, but two
   of three read it as a step at first), or rows of people (clearest about whom, but the most space).
3. **Evidence:** line style (on the link, survives print), dots (quick, but dots also mean people), or a strip (clear
   scale, but readers could not map it to links).
4. **Shared steps:** rows with spanning boxes (Grid) or converging arrows with numbers (Ink).
5. **The AI's box:** black (strongest in print, but reads as emphasis) or a mid gray or blue fill.
