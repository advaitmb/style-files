# Synthetic reader study, round 3: the final notation on all six figures

Round 3 tested the notation picked unit by unit (`../TOKENS.md`), drawn in all six figures of the paper.
Four simulated readers (Claude Sonnet subagents) saw every figure, each through one persona and one view:

| Reader | Persona | What they saw |
| --- | --- | --- |
| P1 | HCI reviewer | color images |
| P2 | clinical psychologist | color images |
| P3 | ML engineer with a black-and-white printout | grayscale images |
| P4 | public-health researcher with deuteranopia | images with deuteranopia simulated (the matrix in `stimuli.py`) |

Each reader first looked at two figures at 50 dpi, where 7 pt words mostly cannot be read, and said what each kind
of mark might stand for. Then they read the six figures at full size, answered 36 questions with a known answer
(F1 to F9 on the framework, P1 to P5 on the propositions, S1 to S5 on the pathway shapes, N1 to N4 on the
connections, C1 to C7 on the conditions, W1 to W6 on the worked example), rated each figure from 1 to 7, and said what
confused them. A fifth subagent (J), briefed as a notation reviewer, answered its own questions about the notation as
a whole.

Files: `stimuli_round3.py` makes the images, `make_prompts_round3.py` writes the prompts (`prompts/r3_P1.txt` to
`r3_P4.txt`, `r3_judge.txt`, `r3_check.txt`), and `tally_round3.py` holds the coding and writes `round3_*.csv`.

## Limits

- The readers are one language model wearing four personas. They read every word, so they answer almost everything
  right and rate everything alike. The useful signal is what they say confused them.
- One reader per view: a count of 4 means every reader, 1 means one of them. Treat the counts as pointers, not
  measurements.
- The deuteranopia view is a simulation, and the grayscale view is a plain conversion, not a printout.

## Accuracy, glance and ratings

- **Accuracy: 144 of 144** known-answer questions, 36 for each reader (`round3_accuracy.csv`). F5, "for whom does the
  claim hold, and what does the figure say about everyone else?", which every Ink and Color reader missed in round 2,
  was right for all four. The line under the framework, "People without OCD: the claim says nothing about them",
  carries it.
- **Glance: 39 of 40** units named (`round3_glance.csv`). The one miss: the grayscale reader saw that two impacts were
  marked but could not say which was harm and which benefit. The deuteranopia reader grouped dashed and dotted links
  together as "uncertain".
- **Ratings:** every reader gave the framework 5, the propositions 5, the pathway shapes 6, the connections 6, the
  conditions 5 and the worked example 5 (`round3_ratings.csv`). They carry no information.

## What confused readers

Readers out of 4 who raised each point in any answer, whether the reviewer raised it, and what changed after round 3
(`round3_confusions.csv`).

| Confusion | Readers | Reviewer | Change |
| --- | --- | --- | --- |
| Solid links in figures that rate no evidence: does the style mean supported? | 4 | yes | Key says "leads to (evidence not rated)" |
| The dotted (contested) line is hard to tell from dashed or solid | 4 | yes | Round dots, three widths apart |
| A white impact beside tinted ones looks inconsistent, or reads as no impact | 4 | yes | Every key says "impact, harm or benefit not stated" |
| Worked example: the dashed bracket into the pathway is hard to follow | 4 | yes | One link, from the edge of the band |
| Agreement panel: a different kind of figure; what do the bars measure? | 4 | yes | Axis says "(illustrative)" |
| Exposure panel (dots for people) is the hardest, a different kind of claim | 4 | yes | None: all answered C6 right |
| Rows, and steps drawn across rows, needed the key | 4 | no | "shared by 1 and 2" on connections panel b |
| Loop panel: the arrow to the impact leaves the loop's side and looks like the turns panel | 4 | no | None |
| Dashed box (did not occur) against dashed line (candidate) | 3 | yes | A white box named "no A" |
| Does the arrow from the urge mean it causes the next ask? | 3 | yes | None: all answered F8 right |
| The key shows candidate, but no link is candidate; what "Whole claim: candidate" means | 3 | yes | None: the caption says it |
| The asterisk on claim 3 | 3 | no | A note under the claim, no asterisk |
| Switch on against switch off, and lasting against passing harm, are subtle | 3 | no | None |
| An ellipse or impact drawn across rows looks like a different shape | 2 | yes | None |
| Fills of different units look alike in gray or with deuteranopia | 2 | no | Person's orange deepened to #f8cda3 |
| Harm and benefit are told apart by the marks and words more than the tint | 2 | no | None: by design |
| Scope of [if OCD]: one link or the whole pathway? | 2 | no | Line under the figure says "from this link on" |
| The key differs from figure to figure | 2 | no | Same words for a unit in every key |
| Gray is used for several things (band, text, links) | 2 | no | None |
| Chain: [if impact 1] sits on the arrow, not on impact 1 | 2 | no | None |
| The "+" is small, or "both needed" is unclear | 2 | no | None |
| Which dashed line goes to which impact (worked example) | 2 | no | Bracket removed |
| "Relief is part of how this comes about": a link or a note? | 1 | yes | None |
| Gray text or fill is faint | 1 | no | None: gray text is 6.7:1 on white |
| The accumulation band is named "Pattern across turns", not "In the transcript" | 0 | yes | Renamed |
| Line weight for strength could read as emphasis | 0 | yes | None: one panel, with the words |
| Condition wording varies ([only if C], [unless C], [if C = a]) | 0 | yes | None: intended |

## Check after the fixes

One more reader, with the grayscale persona (P3), read the fixed figures in gray (`prompts/r3_check.txt`) and answered
ten questions aimed at the changes (K1 to K10). All ten were read as intended:

- At 50 dpi it told the three line styles apart.
- It read [if OCD] as covering the links after it, from the line under the figure.
- It read "leads to (evidence not rated)" correctly, read the gray band in propositions panel e as the transcript,
  and read the white double box as an impact whose harm or benefit is not stated.
- It read "no A" as a behavior that did not occur, and "shared by 1 and 2" as the step both pathways share.
- In the worked example it read both behaviors in the band as feeding the pathway.

What it still noted (K11 and K12):

- The scope of [if C] cannot be seen from the label alone; the line under the figure carries it.
- The link that starts at the edge of the band was confusing at first.
- It read the white impact box as "no harm" until it checked the key.
- U boxes and the band looked alike in gray. This led to the deeper orange.
- Solid means "supported" in two figures and "evidence not rated" in the other four. Each figure's key says which.

## Changes after the check

Two changes came after the check reader and were not tested by a reader again:

- The person's orange went from #fce3ca to #f8cda3. The old orange was under 2 L* from the gray band; the new one is
  about 8 L* below it. Ink on it is 11.8:1, so its words stay ink. The gray and simulated deuteranopia views were
  checked by eye after the change.
- `pathway_shapes` and `pathway_connections` now call their white impact "impact, harm or benefit not stated", like
  the other figures, instead of "impact on the person".
