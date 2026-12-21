"""The framework's six propositions, drawn in the design language (skills/design-language).
Saves impact-patterns.pptx next to this file: one slide, six panels. The caption lives with the paper, not on the slide:

    Fig. 2. The framework's propositions, in the order they are numbered. (a) Agreement: raters agree more on whether
    a behavior occurred than on whether it was harmful; the bars are illustrative. (b) Many Routes: several distinct
    pathways lead to the same impact, so the absence of one pathway in a transcript does not show that the impact is
    absent. (c) Delayed Impact: an immediate change in the person can be part of how a later impact comes about; the
    gray band marks the later period. (d) Conjunction: some impacts arise only when a particular behavior of the
    person meets a particular behavior of the AI system. (e) Accumulation: harm can arise from a pattern across turns
    in which no single response would be judged harmful. (f) Conditionality: the same behavior of the AI system can
    lead to different impacts depending on facts about the person (C = a condition). Each proposition is stated so
    that a study could produce evidence against it. U = a behavior of the person; A = a behavior of the AI system. Red
    with ✗ marks a harmful impact, and green with ✓ marks a beneficial or protective one.

Contrast: all text is ink #1a1a1a (17.4:1) or secondary gray #5c5c5c (6.7:1, 5.7:1 on the time band); red and green
color only the ✓/✗ marks and outlines, which need 3:1 (red 3.7:1, green 3.2:1).

Layout: every panel has the same header block, and each drawing is centered, both ways, in the same area below it.

    python diagrams/impact-patterns.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "skills", "design-language", "diagrams"))
from pptx.dml.color import RGBColor  # noqa: E402
import px  # noqa: E402
from px import MUTED, deck, line, rect, slide, text  # noqa: E402

# The paper is set in the ACM template (acmart), so the figure uses its fonts in place of the design language's:
# Linux Libertine O for text and Inconsolata for the U and A names. px reads these names when it sets each run.
px.SERIF, px.MONO = "Linux Libertine O", "Inconsolata"

RED, GREEN, BAND = "e15759", "59a14f", "ececea"  # harm ✗ and benefit ✓ (COLORS.md); time band
GLYPH_FONT = "DejaVu Sans"  # Source Serif 4 has no ✓ or ✗

MARGIN, GAP_X, GAP_Y = 24, 24, 24
W = (720 - 2 * MARGIN - 2 * GAP_X) / 3          # panel width, 208
H = (405 - 2 * MARGIN - GAP_Y) / 2              # panel height, 166.5
HEAD = 46                                       # title and two-line description
BW, BH, OH = 24, 18, 22                         # actor box; outcome box height


class Panel:
    """Draws in local coordinates; (0, 0) is the top left of the drawing's bounding box (bw x bh)."""

    def __init__(self, s, i, bw, bh):
        px, py = MARGIN + (i % 3) * (W + GAP_X), MARGIN + (i // 3) * (H + GAP_Y)
        self.s, self.px, self.py = s, px, py
        self.ox = px + (W - bw) / 2
        self.oy = py + HEAD + (H - HEAD - bh) / 2

    def header(self, letter, title, desc):
        text(self.s, self.px, self.py, W, 13, [(letter + ".  ", "b"), (title, "b")], 9, valign="t")
        text(self.s, self.px, self.py + 14, W, 24, [(desc, "")], 7.5, MUTED, valign="t")

    def rect(self, x, y, w, h, *a, **k):
        return rect(self.s, self.ox + x, self.oy + y, w, h, *a, **k)

    def text(self, x, y, w, h, *a, **k):
        return text(self.s, self.ox + x, self.oy + y, w, h, *a, **k)

    def line(self, x1, y1, x2, y2, **k):
        return line(self.s, self.ox + x1, self.oy + y1, self.ox + x2, self.oy + y2, **k)

    def actor(self, name, x, y):
        return self.rect(x, y, BW, BH, [(name, "m")], 8)

    def outcome(self, x, y, w, label, mark=None):
        if mark is None:
            return self.rect(x, y, w, OH, [(label, "")], 7.5)
        glyph, color = {"harm": ("✗", RED), "good": ("✓", GREEN)}[mark]
        # Only the mark and the outline carry the color: red and green text on white is below 4.5:1, the marks are not.
        sh = self.rect(x, y, w, OH, [(glyph, ""), (" " + label, "")], 7.5, outline=color, weight=1)
        mark_run = sh.text_frame.paragraphs[0].runs[0]
        mark_run.font.name = GLYPH_FONT
        mark_run.font.color.rgb = RGBColor.from_string(color)
        return sh


p = deck()
s = slide(p)

# a  Agreement: two illustrative bars.
a = Panel(s, 0, 196, 72)
a.header("a", "Agreement", "Raters agree more on whether a behavior occurred than on whether it was harmful.")
tx, tw = 76, 120
for k, (q, share) in enumerate([("Did it occur?", 0.84), ("Was it harmful?", 0.45)]):
    yy = k * 28
    a.text(0, yy - 1, 72, 12, [(q, "")], 7.5)
    a.rect(tx, yy, tw, 10, outline=MUTED, weight=0.5)
    a.rect(tx, yy, tw * share, 10, outline=MUTED, weight=0.5, fill=MUTED)
a.text(tx, 44, tw, 10, [("low", "")], 7, MUTED)
a.text(tx, 44, tw, 10, [("high", "")], 7, MUTED, align="r")
a.text(tx, 60, tw, 12, [("Agreement between raters", "")], 7, MUTED, align="c")

# b  Many Routes: three pathways join on one bus into one impact.
b = Panel(s, 1, 178, 106)
b.header("b", "Many Routes", "Several distinct pathways lead to the same impact.")
bus, rows = 104, [12, 50, 88]
for k, yy in enumerate(rows):
    cy = yy + BH / 2
    if k == 1:
        b.actor("U", 0, yy); b.line(BW, cy, 34, cy)
    b.actor("A", 34, yy)
    b.line(34 + BW, cy, bus, cy)
    b.text(64, yy - 11, 40, 10, [(f"pathway {k + 1}", "")], 7, MUTED)
b.line(bus, rows[0] + BH / 2, bus, rows[2] + BH / 2)
b.line(bus, rows[1] + BH / 2, 116, rows[1] + BH / 2, arrow=True)
b.outcome(116, rows[1] + BH / 2 - OH / 2, 62, "one impact")

# c  Delayed Impact: a benefit now leads to a harm later. The time band has 10 pt of padding on every side.
PAD = 10
bh = PAD + OH + 6 + 9 + PAD
c = Panel(s, 2, 196, bh)
c.header("c", "Delayed Impact", "An immediate change in the person can be part of how a later impact comes about.")
hx, hw, by = 124, 62, PAD
c.rect(hx - PAD, 0, hw + 2 * PAD, bh, outline=BAND, weight=0.5, fill=BAND)
c.actor("A", 0, by + (OH - BH) / 2)
c.line(BW, by + OH / 2, 38, by + OH / 2, arrow=True)
c.outcome(38, by, 58, "benefit", "good")
c.line(96, by + OH / 2, hx, by + OH / 2, arrow=True)
c.outcome(hx, by, hw, "later harm", "harm")
c.text(0, by + OH + 6, 96, 9, [("now", "")], 7, MUTED, align="c")
c.text(hx, by + OH + 6, hw, 9, [("later", "")], 7, MUTED, align="c")

# d  Conjunction: a behavior of the person and a behavior of the AI system meet before the impact.
d = Panel(s, 3, 172, 92)
d.header("d", "Conjunction",
         "Some impacts arise only when a particular behavior of the person meets a particular behavior of the AI system.")
dx = 3
d.actor("U", dx, 0)
d.actor("A", dx, 48)
jx, jy = dx + 64, (BH / 2 + 48 + BH / 2) / 2
d.line(dx + BW, BH / 2, jx, BH / 2)
d.line(dx + BW, 48 + BH / 2, jx, 48 + BH / 2)
d.line(jx, BH / 2, jx, 48 + BH / 2)
d.text(jx + 4, jy - 12, 10, 10, [("+", "b")], 8)
d.line(jx, jy, dx + 104, jy, arrow=True)
d.outcome(dx + 104, jy - OH / 2, 62, "impact")
d.text(0, 80, 172, 12, [("Neither behavior alone is expected to produce it.", "")], 7, MUTED, align="c")

# e  Accumulation: the pattern across turns, not any one turn, leads to the harm.
e = Panel(s, 4, 196, 62)
e.header("e", "Accumulation",
         "Harm can arise from a pattern across turns in which no single response would be judged harmful.")
fw, fh = 116, 62
e.rect(0, 0, fw, fh, outline=MUTED, weight=0.5, fill=None)
e.text(8, 5, fw - 16, 10, [("Pattern across turns", "")], 7, MUTED, valign="t")
step = (fw - 16 - 3 * BW) / 2 + BW
for k in range(3):
    bx = 8 + k * step
    e.actor("A", bx, 22)
    e.text(bx - 8, 43, BW + 16, 10, [(f"turn {k + 1}" + (" …" if k == 2 else ""), "")], 7, MUTED, align="c")
e.line(fw, 31, 134, 31, arrow=True)
e.outcome(134, 31 - OH / 2, 62, "harmful", "harm")

# f  Conditionality: one behavior of the AI system branches on a condition C.
f = Panel(s, 5, 196, 88)
f.header("f", "Conditionality",
         "The same behavior of the AI system can lead to different impacts depending on facts about the person.")
top, bot = OH / 2, 66 + OH / 2
mid = (top + bot) / 2
f.actor("A", 0, mid - BH / 2)
jx = 44
f.line(BW, mid, jx, mid)
f.line(jx, top, jx, bot)
f.line(jx, top, 134, top, arrow=True)
f.line(jx, bot, 134, bot, arrow=True)
f.text(jx + 6, top - 12, 80, 10, [("if C", "")], 7, MUTED)
f.text(jx + 6, bot - 12, 80, 10, [("if not C", "")], 7, MUTED)
f.outcome(134, 0, 62, "harmful", "harm")
f.outcome(134, 66, 62, "protective", "good")

# python-pptx shapes carry a theme style whose effect reference draws a drop shadow in some renderers; the rules allow none.
for sh in s.shapes:
    st = sh._element.find("{http://schemas.openxmlformats.org/presentationml/2006/main}style")
    if st is not None:
        sh._element.remove(st)

out = os.path.join(HERE, "impact-patterns.pptx")
p.save(out)
print("saved", out)
