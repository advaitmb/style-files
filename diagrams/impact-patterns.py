"""Six patterns in how AI behaviors lead to impacts, drawn in the design language (skills/design-language).
Saves impact-patterns.pptx next to this file; one slide, six panels.

    python diagrams/impact-patterns.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "skills", "design-language", "diagrams"))
from px import DIM, FAINT, INK, MUTED, deck, line, rect, slide, text  # noqa: E402

RED, GREEN, BAND = "e15759", "59a14f", "ececea"  # harm ✗ and benefit ✓ (COLORS.md); time band
W, H = 208, 172        # panel size
X0, Y0, GAP = 24, 14, 24
BW, BH = 30, 18        # actor box
GLYPH_FONT = "DejaVu Sans"


def ai(s, x, y):
    return rect(s, x, y, BW, BH, [("AI", "")], 7.5)


def user(s, x, y):
    return rect(s, x, y, BW, BH, [("user", "")], 7.5)


def _marked(s, x, y, w, glyph, label, color):
    # Source Serif 4 has no ✓ or ✗, so the mark is set in a font that has one.
    sh = rect(s, x, y, w, BH + 4, [(glyph, ""), (" " + label, "")], 7.5, color=color)
    sh.text_frame.paragraphs[0].runs[0].font.name = GLYPH_FONT
    return sh


def harm(s, x, y, w=62, label="harm"):
    return _marked(s, x, y, w, "✗", label, RED)


def good(s, x, y, w=62, label="benefit"):
    return _marked(s, x, y, w, "✓", label, GREEN)


def impact(s, x, y, w=62, label="impact"):
    return rect(s, x, y, w, BH + 4, [(label, "")], 7.5)


def header(s, x, y, letter, title, desc):
    text(s, x, y, W, 13, [(letter + "  ", "b"), (title, "b")], 9, valign="t")
    text(s, x, y + 14, W - 6, 22, [(desc, "")], 7.5, MUTED, valign="t")


def panel(i):
    col, row = i % 3, i // 3
    return X0 + col * (W + GAP), Y0 + row * (H + 10)


p = deck()
s = slide(p)

# a  Agreement: two illustrative bars.
x, y = panel(0)
header(s, x, y, "a", "Agreement",
       "Raters agree more on whether a behavior occurred than on whether it was harmful.")
tx, tw = x + 76, 120
for k, (q, share) in enumerate([("Did it occur?", 0.84), ("Was it harmful?", 0.45)]):
    yy = y + 66 + k * 30
    text(s, x, yy, 72, 12, [(q, "")], 7.5)
    rect(s, tx, yy + 1, tw, 10, outline=FAINT, weight=0.5)
    rect(s, tx, yy + 1, tw * share, 10, outline=MUTED, weight=0.5, fill=MUTED)
text(s, tx, y + 124, tw, 10, [("low", "")], 7, DIM)
text(s, tx, y + 124, tw, 10, [("high", "")], 7, DIM, align="r")
text(s, x, y + 140, W - 6, 12, [("Agreement between raters (illustrative)", "")], 7, DIM, align="r")

# b  Many routes: three pathways join on one bus into one impact.
x, y = panel(1)
header(s, x, y, "b", "Many routes", "Several distinct pathways reach the same impact.")
bus, ys = x + 128, [y + 58, y + 94, y + 130]
for k, yy in enumerate(ys):
    cy = yy + BH / 2
    if k == 1:
        user(s, x + 22, yy); line(s, x + 52, cy, x + 60, cy)
    ai(s, x + 60, yy)
    line(s, x + 90, cy, bus, cy)
    text(s, x + 92, yy - 11, 40, 10, [(f"pathway {k + 1}", "")], 7, DIM)
line(s, bus, ys[0] + BH / 2, bus, ys[2] + BH / 2)
line(s, bus, ys[1] + BH / 2, x + 142, ys[1] + BH / 2, arrow=True)
impact(s, x + 142, ys[1] - 2, label="one impact")

# c  Delayed impact: a benefit now leads to a harm later; the later stretch sits on a time band.
x, y = panel(2)
header(s, x, y, "c", "Delayed impact",
       "An immediate change can be part of how a later impact comes about.")
rect(s, x + 128, y + 70, 80, 82, outline=BAND, weight=0.5, fill=BAND)
by = y + 82
ai(s, x + 4, by + 2)
line(s, x + 34, by + 11, x + 50, by + 11, arrow=True)
good(s, x + 50, by, w=60)
line(s, x + 110, by + 11, x + 140, by + 11, arrow=True)
harm(s, x + 140, by, w=62, label="later harm")
text(s, x + 4, y + 136, 106, 10, [("now", "")], 7, MUTED, align="c")
text(s, x + 128, y + 136, 80, 10, [("later", "")], 7, MUTED, align="c")

# d  Conjunction: a user behavior and an AI behavior meet before the impact.
x, y = panel(3)
header(s, x, y, "d", "Conjunction",
       "Some impacts arise only when a user behavior meets a particular AI behavior.")
user(s, x + 20, y + 58)
ai(s, x + 20, y + 106)
jx, jy = x + 84, y + 67 + 24
line(s, x + 50, y + 67, jx, y + 67)
line(s, x + 50, y + 115, jx, y + 115)
line(s, jx, y + 67, jx, y + 115)
text(s, jx + 3, jy - 12, 10, 10, [("+", "b")], 8)
line(s, jx, jy, x + 128, jy, arrow=True)
impact(s, x + 128, jy - 11, w=62)
text(s, x, y + 146, W - 6, 12, [("Neither behavior alone is expected to produce it.", "")], 7, DIM)

# e  Accumulation: a group of turns, not any one of them, leads to the harm.
x, y = panel(4)
header(s, x, y, "e", "Accumulation",
       "Harm can arise from a pattern across turns in which no single reply would be judged harmful.")
fx, fy, fw, fh = x + 4, y + 58, 122, 66
rect(s, fx, fy, fw, fh, outline=DIM, weight=0.5, fill=None)
text(s, fx + 5, fy + 3, fw - 10, 10, [("Pattern across turns", "")], 7, MUTED, valign="t")
for k in range(3):
    bx = fx + 8 + k * 38
    ai(s, bx, fy + 22)
    text(s, bx - 4, fy + 44, BW + 8, 10, [(f"turn {k + 1}" + (" …" if k == 2 else ""), "")], 7, MUTED, align="c")
line(s, fx + fw, fy + 31, x + 140, fy + 31, arrow=True)
harm(s, x + 140, fy + 20, w=62)

# f  Conditionality: one AI behavior branches on a fact C about the person.
x, y = panel(5)
header(s, x, y, "f", "Conditionality",
       "The same AI behavior has different impacts, depending on a fact C about the person.")
ay = y + 96
ai(s, x + 4, ay)
jx, top, bot = x + 52, y + 69, y + 133
line(s, x + 34, ay + BH / 2, jx, ay + BH / 2)
line(s, jx, top, jx, bot)
line(s, jx, top, x + 140, top, arrow=True)
line(s, jx, bot, x + 140, bot, arrow=True)
text(s, jx + 6, top - 12, 80, 10, [("if C holds", "")], 7, MUTED)
text(s, jx + 6, bot - 12, 80, 10, [("if C does not hold", "")], 7, MUTED)
harm(s, x + 140, top - 11, w=62)
good(s, x + 140, bot - 11, w=62, label="protective")

text(s, X0, 376, 672, 22, [("Figure 1. ", "b"),
     ("Six patterns in how an AI behavior leads to an impact on a person. ", ""),
     ("Boxes marked AI are AI behaviors and boxes marked user are user behaviors.", "")], 8.5, INK, valign="t")

# python-pptx shapes carry a theme style whose effect reference draws a drop shadow in some renderers; the rules allow none.
for sh in s.shapes:
    st = sh._element.find("{http://schemas.openxmlformats.org/presentationml/2006/main}style")
    if st is not None:
        sh._element.remove(st)

out = os.path.join(HERE, "impact-patterns.pptx")
p.save(out)
print("saved", out)
