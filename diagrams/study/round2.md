# Synthetic reader study, round 2: three proposed notations

Each of the three proposals in `../proposals/` (Ink, Color, Grid) drew the same three figures: the framework, the
seven ways a condition acts on a pathway, and the three ways pathways connect. Nine simulated readers (Claude Sonnet
subagents) each saw one notation only, under a neutral name (X = Ink, Y = Color, Z = Grid), with the same three
personas as round 1:

| Persona | What they saw |
| --- | --- |
| P1, HCI reviewer | color images |
| P2, clinical psychologist | color images |
| P3, ML engineer with a black-and-white printout | grayscale images |

Each reader first looked at the figures at 50 dpi, where the 7 pt words should not be readable, and said what kinds of
marks they could tell apart and what each might mean (G1 to G4). Then they read the full-size figures and answered 20
questions with a known answer, rated each figure, and said what confused them. The prompts are
`prompts/r2_*.txt`. A tenth subagent, briefed as a notation researcher, compared all three systems unit by unit
(`prompts/r2_judge.txt`).

`tally_round2.py` holds the coding and makes the tables below (`round2_*.csv`).

## Limits

- The readers are one language model wearing three personas. They read every word, so they answer almost everything
  right and rate everything alike. The useful signal is what they say confused them.
- One reader per persona and notation: a count of 3 means all three readers, 1 means one of them. Treat the counts
  as pointers, not measurements.
- At 50 dpi the readers could still make out some words, so the glance task tests shape and fill only in part.

## Accuracy and ratings

| | Ink | Color | Grid |
| --- | --- | --- | --- |
| Questions answered correctly | 57 of 60 | 57 of 60 | 60 of 60 |
| Clarity ratings (framework, conditions, connections) | 5, 5, 6 | 5, 5, 6 | 5, 5, 6 |

The one question that separated the notations was F5, "for whom does the claim hold, and what does the figure say
about everyone else?" All six Ink and Color readers read the note "unknown unless the data say so", which sits beside
the condition, as a statement about people without OCD. It means that the transcript does not show who has OCD. All
three Grid readers got both halves right, because Grid gives people without the condition a row of their own: "People
without it. The claim says nothing about them."

Every rating was 5, 5 and 6, whatever the notation, so the ratings carry no information.

## What confused readers

Readers out of 3 per notation who raised each point, in any answer.

| Confusion | Ink | Color | Grid |
| --- | --- | --- | --- |
| The behavior boxes are named differently in each figure (B in one, U and A in another, words in the framework) | 3 | 3 | 3 |
| The panel title "Meet partway" reads as a typo or an odd phrase | 3 | 3 | 3 |
| The exposure panel (dots for people) is a different kind of diagram from the other panels | 3 | 2 | 3 |
| There are two kinds of arrow: gray for "the conversation goes on" and black for "leads to" (Color adds purple) | 3 | 3 | 0 |
| The evidence marks needed the key before they made sense | 2 | 3 | 0 |
| The condition is drawn in two forms (Ink: a bracket on a link and one under the figure; Color: a box and a region) | 2 | 3 | 0 |
| It is unclear which link an evidence mark belongs to | 0 | 2 | 3 |
| The note "measured in people" is unclear, or reads as part of the impact box | 2 | 2 | 0 |
| One gray fill or wash stands for two things | 2 | 2 | 0 |
| The impact looks different in different figures | 0 | 3 | 1 |
| All boxes have one shape, so behaviors, states and impacts look alike | 0 | 0 | 3 |
| Rows mean different things in different figures (kinds of thing, groups of people, pathways) | 0 | 0 | 3 |
| The long arrow from "Reassures again" to the impact, and the "…", are unclear | 0 | 0 | 3 |
| A box that spans rows could be one thing or several | 0 | 0 | 3 |
| The pathway numbers are small or far from their steps | 3 | 0 | 0 |
| The condition read at first as one more step | 0 | 2 | 1 |
| A ✗ on "reversible" reads as odd | 2 | 0 | 1 |
| The evidence dots and the people dots look alike | 0 | 2 | 0 |
| "No impact" in gray text is easy to miss | 0 | 0 | 2 |
| The framework figure has no key | 0 | 0 | 2 |
| The thick and thin arrows of panel f are easy to miss | 1 | 1 | 0 |
| The switch-on and switch-off panels look alike | 0 | 1 | 1 |
| The gray "goes on" loop read as a supported link | 1 | 0 | 0 |
| Total, reader by point | 27 | 32 | 32 |

## At a glance

From the 50 dpi images, all Ink and Color readers named the person's and the AI's boxes, the state of the person
(the ellipse), the impact, and the transcript region correctly, and most guessed that the line styles (Ink) or the
filled, half and hollow dots (Color) rate evidence. Grid readers found the rows, the heavy rule that ends the
transcript and the "later" column, but could not tell a state from a behavior or an impact, because Grid gives every
box the same shape.

## The comparative reviewer

The reviewer preferred Color for learnability and for reading at a glance, Ink for black-and-white print and for the
least visual noise, and Grid for consistency across figures. Its picks, unit by unit: Color's fills with U and A
letters for who acts; Grid's lanes and heavy rule for the transcript; the ellipse for states; Color's tinted impacts
with Ink's double outline; Grid's time columns; Color's condition box with an arrow or a bar end; Color's evidence dots
with Ink's line styles as a print-safe second cue; Grid's boxes that span rows for shared steps; Color's filled and
hollow dots for two groups of people. It flagged as misleading: Color's purple used for three things; Color's
condition region overlapping the "not in the transcript" area; Ink's black boxes reading as emphasis; Ink's dashed
and dotted lines being hard to tell apart at print size; Grid's single box shape.
