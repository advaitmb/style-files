# Synthetic reader study, round 1: current figures versus the original drafts

Six simulated readers (Claude Sonnet 5.5 subagents, one per persona and version) each read three figures: the
framework, the conditions figure and the connections figure. Three read the current versions (S0), and three read
the original drafts (D0). Each reader saw only the images and the questions in `prompts/r1_*.txt`.

| Persona | What they saw |
| --- | --- |
| P1, HCI reviewer | color images |
| P2, clinical psychologist | color images |
| P3, ML engineer with a black-and-white printout | grayscale images |

These are language models reading images, not people. They read every word, so they are good at finding
ambiguities and inconsistencies and bad at telling us what a person sees at a glance. Treat the findings as a list
of likely confusions to check, not as measured human performance.

## Accuracy

Every reader answered all 17 factual questions correctly in both versions (102 of 102 answers). The words in the
figures carry the content, so accuracy cannot tell the versions apart. Clarity ratings were 5 of 7 for nearly every
figure in both versions (S0 connections: 6, 5, 6; everything else: 5).

## What readers stumbled on

Counts are out of three readers per version.

| Confusion | S0 | D0 |
| --- | --- | --- |
| The vertical lines from the transcript behaviors down into the pathway have no stated meaning ("arrows without heads") | 3 | 3 |
| Dashed lines or outlines mean more than one thing (D0: condition, state, pathway group and region; S0: transcript end and pathway group) | 2 | 3 |
| Evidence tags look like nodes of the flow (S0 boxes, D0 pills like the pathway steps); in grayscale the brown tags and purple frame both become gray rectangles | 2 | 3 |
| The scope of "claim: candidate" is unclear (one step or the whole pathway) | 1 | 3 |
| The same thing has different forms in different figures ("User behavior" words in one figure, U and A letters in another; a condition as a frame in one and a box in another; impact sometimes colored) | 3 | 3 |
| The condition read at first as one more step of the pathway | 1 | 1 |
| A "not C" box looks like a C box, so the on and off panels are easy to mix up | 2 | 2 |
| Conditions are drawn two ways (arrow onto a link in some panels, a branch in others) | 1 | 0 |
| The dots panel (exposure) is a different kind of diagram from the other panels | 2 | 3 |
| The half-shaded B box (drafts only) is never explained | 0 | 3 |
| Where three pathways merge, it is hard to see whether they join at the state or before it | 2 | 1 |

## Also found

- In both versions, "urge to ask again" is drawn like a behavior or step, but it is a state of the person, the same
  kind of thing as relief.
- The framework repeats the AI behavior as a pathway step ("reassurance"), which is why it needs the unexplained
  vertical lines.
- Readers of the drafts inferred on their own that dashed means "not observed", and then found that the drafts use
  dashes for other things too.

## Requests, in the readers' words

- "Use one shared legend and consistent labels for the same element (and one line style meaning) across all three figures."
- "Give each kind of thing a distinct shape and color and use the same one everywhere (for example, evidence tags that don't look like behavior boxes)."
- "Give dashed outlines one meaning only ... because in grayscale I can't tell them apart."
