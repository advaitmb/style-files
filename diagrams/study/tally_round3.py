"""Round 3 tallies: accuracy, what readers named at a glance, ratings, and confusions, from the coded answers below.

Round 3 tested the final notation on all six figures. Readers: P1 HCI reviewer (color), P2 clinical psychologist
(color), P3 ML engineer (grayscale printout), P4 public-health researcher with deuteranopia (simulated images). J is
the notation reviewer, who answered different questions and is counted apart. The coding (which reader raised which
point) was done by reading each reply; round3.md gives the gist.

  python3 tally_round3.py [OUTDIR]     writes round3_*.csv to OUTDIR (default: this folder)
"""
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
READERS = ["P1", "P2", "P3", "P4"]
VIEW = {"P1": "color", "P2": "color", "P3": "grayscale", "P4": "deuteranopia"}

# 36 questions with a known answer. Every reader answered every one as intended.
ITEMS = ([f"F{i}" for i in range(1, 10)] + [f"P{i}" for i in range(1, 6)] + [f"S{i}" for i in range(1, 6)]
         + [f"N{i}" for i in range(1, 5)] + [f"C{i}" for i in range(1, 8)] + [f"W{i}" for i in range(1, 7)])
WRONG = set()  # (reader, item) pairs answered against the key: none

# Glance (50 dpi, before the full figures): did the reader name what each unit stands for? Digits are P1..P4.
GLANCE = {
    "person vs AI system, by fill": "1111",
    "state of the person, ellipse": "1111",
    "impact, double outline": "1111",
    "harm vs benefit": "1101",  # P3 (grayscale) saw marked impacts but could not say which was which
    "in the transcript, gray band": "1111",
    "during vs later, columns": "1111",
    "evidence, line style": "1111",  # P4 grouped dashed and dotted as "uncertain"
    "condition, brackets on a link": "1111",
    "pathways, rows": "1111",
    "people, dots": "1111",
}

# Clarity ratings, 1 to 7, per figure.
RATINGS = {r: {"framework": 5, "propositions": 5, "pathway_shapes": 6, "pathway_connections": 6, "conditions": 5,
               "worked_example": 5} for r in READERS}

# Confusions: 1 where the reader raised the point in any answer. Digits are P1..P4, then J.
# The last field says what changed after round 3.
CODES = [
    ("solid links in figures that rate no evidence: does the style mean anything, is it supported?", "1111 1",
     "key: leads to (evidence not rated)"),
    ("dotted (contested) hard to tell from dashed or solid", "1111 1", "round dots, 3 widths apart"),
    ("white impact beside tinted ones: inconsistent, or read as no impact", "1111 1",
     "key: impact, harm or benefit not stated"),
    ("worked example: dashed bracket into the pathway hard to follow", "1111 1", "one link, from the band"),
    ("agreement panel (bars) is a different kind of figure; what the bars measure", "1111 1",
     "axis says illustrative"),
    ("exposure panel (dots) is the hardest; a different kind of claim", "1111 1", "none: all answered C6 right"),
    ("rows and steps spanning rows needed the key", "1111 0", "shared by 1 and 2 on connections b"),
    ("loop panel: the arrow to the impact leaves the loop's side; looks like the turns panel", "1111 0", "none"),
    ("dashed box (did not occur) vs dashed line (candidate)", "1011 1", "white box named no A"),
    ("does the arrow from the urge mean it causes the next ask?", "0111 1", "none: all answered F8 right"),
    ("key shows candidate but no link is candidate; what 'Whole claim: candidate' means", "1110 1",
     "none: the caption says it"),
    ("asterisk on claim 3", "1110 0", "note under the claim, no asterisk"),
    ("switch-on vs switch-off, or lasting vs passing harm, are subtle", "1110 0", "none"),
    ("fills of different units look alike in gray or deuteranopia", "0011 0",
     "person's orange deepened to #f8cda3, 8 L* below the band"),
    ("harm vs benefit told apart by the marks and words more than the tint", "0101 0", "none: by design"),
    ("scope of [if OCD]: one link or the whole pathway", "1010 0", "line under the figure: from this link on"),
    ("ellipse or impact stretched across rows looks like a different shape", "0110 1", "none"),
    ("the key differs from figure to figure", "1010 0",
     "same words for a unit in every key; each figure keys only what it uses"),
    ("gray used for several things (band, text, links)", "1100 0", "none"),
    ("chain: the condition [if impact 1] sits on the arrow, not on impact 1", "0110 0", "none"),
    ("'+' is small, or 'both needed' unclear", "1010 0", "none"),
    ("which dashed line goes to which impact (worked example)", "0101 0", "bracket removed"),
    ("relief is part of how this comes about: a link or a note?", "0010 1", "none"),
    ("accumulation band named 'Pattern across turns', not 'In the transcript'", "0000 1", "renamed"),
    ("line weight for strength could read as emphasis", "0000 1", "none: one panel, with words"),
    ("condition wording varies ([only if C], [unless C], [if C = a])", "0000 1", "none: intended"),
    ("gray text or fill faint", "0100 0", "none: gray text is 6.7:1 on white"),
]


def tables():
    acc = pd.DataFrame([{"reader": r, "view": VIEW[r], "item": it, "correct": int((r, it) not in WRONG)}
                        for r in READERS for it in ITEMS])
    glance = pd.DataFrame([{"reader": r, "view": VIEW[r], "unit": u, "named": int(b)}
                           for u, bits in GLANCE.items() for r, b in zip(READERS, bits)])
    ratings = pd.DataFrame([{"reader": r, "view": VIEW[r], **v} for r, v in RATINGS.items()])
    rows = []
    for name, bits, change in CODES:
        readers, judge = bits.split()
        rows.append({"confusion": name, **{r: int(b) for r, b in zip(READERS, readers)},
                     "readers": sum(map(int, readers)), "reviewer": int(judge), "change": change})
    conf = pd.DataFrame(rows).sort_values(["readers", "reviewer"], ascending=False, kind="stable")
    return acc, glance, ratings, conf


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else HERE
    acc, glance, ratings, conf = tables()
    acc.to_csv(os.path.join(out, "round3_accuracy.csv"), index=False)
    glance.to_csv(os.path.join(out, "round3_glance.csv"), index=False)
    ratings.to_csv(os.path.join(out, "round3_ratings.csv"), index=False)
    conf.to_csv(os.path.join(out, "round3_confusions.csv"), index=False)
    print("accuracy:", acc["correct"].sum(), "of", len(acc))
    print(acc.groupby("reader")["correct"].agg(["sum", "count"]).to_string())
    print("glance:", glance["named"].sum(), "of", len(glance))
    print(glance.groupby("unit")["named"].sum().to_string())
    print(ratings.to_string(index=False))
    print(conf[["readers", "reviewer", "confusion", "change"]].to_string(index=False))
