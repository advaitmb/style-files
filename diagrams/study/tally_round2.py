"""Round 2 tallies: accuracy and confusions per notation, from the coded answers below.

The coding (which reader raised which confusion) was done by reading each reader's reply; the replies' gist is in
round2.md. Running this rewrites the four round2_*.csv files next to it.
"""
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
readers = [f"{s}-P{p}" for s in "XYZ" for p in (1, 2, 3)]
system = {"X": "Ink", "Y": "Color", "Z": "Grid"}

# Accuracy: 20 items with a ground truth per reader. All answers were right except F5b
# ("what does the figure say about everyone else?"), which every Ink and Color reader answered
# by misreading the note "unknown unless the data say so" as being about people without OCD.
items = ["F1", "F2", "F3", "F4", "F5a", "F5b", "F6", "F7", "F8"] + [f"C{i}" for i in range(1, 8)] + \
        [f"N{i}" for i in range(1, 5)]
acc = pd.DataFrame([{"reader": r, "system": system[r[0]], "item": it,
                     "correct": 0 if (it == "F5b" and r[0] in "XY") else 1} for r in readers for it in items])

# Confusions: 1 where the reader raised it anywhere in their answers. Digits are readers X-P1..P3, Y-P1..P3, Z-P1..P3.
codes = {
    "behavior letters differ between figures (B, U and A, words)": "111 111 111",
    "panel title 'Meet partway' read as a typo or odd": "111 111 111",
    "two kinds of arrow (goes on vs leads to, or purple vs black)": "111 111 000",
    "gray 'goes on' loop counted as a supported link": "001 000 000",
    "'measured in people' note unclear": "011 110 000",
    "needed the key to learn what the evidence marks mean": "011 111 000",
    "unclear which link an evidence mark rates": "000 101 111",
    "one fill or wash used for two meanings": "011 101 000",
    "dots mean both evidence and people": "000 101 000",
    "condition drawn in two different forms": "101 111 000",
    "condition first read as a step of the pathway": "000 110 100",
    "impact drawn differently in different figures": "000 111 001",
    "behaviors, states and impacts share one box shape": "000 000 111",
    "rows mean different things in different figures": "000 000 111",
    "long arrow and ellipsis to the impact unclear": "000 000 111",
    "box spanning rows unclear (one thing or several)": "000 000 111",
    "'no impact' gray text easy to miss": "000 000 101",
    "switch-on and switch-off panels look alike": "000 100 010",
    "cross on 'reversible' reads as odd": "101 000 001",
    "pathway numbers small or far from their steps": "111 000 000",
    "exposure panel (dots) is a different kind of diagram": "111 011 111",
    "thick vs thin arrow (strength) easy to miss": "001 010 000",
    "framework figure has no key": "000 000 101",
}
conf = pd.DataFrame([{"reader": r, "system": system[r[0]], "confusion": name, "raised": int(v)}
                     for name, bits in codes.items() for r, v in zip(readers, bits.replace(" ", ""))])
ratings = pd.DataFrame([{"reader": r, "system": system[r[0]], "framework": 5, "conditions": 5, "connections": 6}
                        for r in readers])
counts = conf.pivot_table(index="confusion", columns="system", values="raised", aggfunc="sum")[["Ink", "Color", "Grid"]]
counts["all"] = counts.sum(axis=1)
counts = counts.sort_values("all", ascending=False)

if __name__ == "__main__":
    acc.to_csv(os.path.join(HERE, "round2_accuracy.csv"), index=False)
    conf.to_csv(os.path.join(HERE, "round2_confusions.csv"), index=False)
    ratings.to_csv(os.path.join(HERE, "round2_ratings.csv"), index=False)
    counts.to_csv(os.path.join(HERE, "round2_confusion_counts.csv"))
    print(acc.groupby("system")["correct"].agg(["sum", "count"]).to_string())
    print(counts.to_string())
