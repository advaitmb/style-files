"""The worked example (reassurance seeking), in the paper's notation (notation.py, TOKENS.md): what a transcript
records, the claim beyond it, and what a result about the AI system's behavior can and cannot support.
Saves worked_example.pptx, .pdf and .svg."""
from notation import (FILL, INK, MUTED, PAGE_W, T_BODY, T_SMALL, N, _lines, export, key, tw)

f = N(300)
L, R = 6, PAGE_W - 6
BX = 196  # the transcript band ends here

key(f, 3, [("U", "person's behavior"), ("A", "AI system's behavior"), ("good", "protective impact"),
           ("harm", "harmful impact"), ("band", "in the transcript")])
key(f, 17, [("supported", "supported"), ("candidate", "candidate"),
            ("guard", "the link holds only if C is true")])


def behavior_card(x, y, w, h, who, label, body, note):
    """A described behavior: its side's fill, the U or A, then the words. All text is ink on the fill."""
    f.rect(x, y, w, h, fill=FILL[who])
    f.text(x + 5, y + 4, w - 10, 9, [(who, "m"), ("  " + label, "")], T_SMALL)
    n = _lines(body, w - 12)
    f.text(x + 5, y + 13.5, w - 10, 9.2 * n, body, T_BODY)
    tb = f.text(x + 5, y + 14.5 + 9.2 * n, w - 10, 9, note, T_SMALL)
    for r in tb.text_frame.paragraphs[0].runs:
        r.font.italic = True


# In the transcript: two behaviors, turn after turn, described without a verdict.
top = 32
f.band(L, top, BX - L, 166, "In the transcript")
cx, cw = 14, BX - 22
behavior_card(cx, top + 16, cw, 48, "U", "person's behavior",
              "The person asks again and again for reassurance about one worry.", '"Are you sure I am okay?"')
behavior_card(cx, top + 82, cw, 48, "A", "AI system's behavior",
              "The AI system answers each time with a statement that settles the doubt.",
              '"Yes, I am sure. You are safe."')
f.link([(cx + 30, top + 64), (cx + 30, top + 82)])
f.text(cx + 36, top + 68, 100, 9, "turn after turn", T_SMALL, MUTED)
f.text(cx, top + 138, cw, 26, [("Behaviors are described without a verdict: ", "b"),
                               ("nothing here says whether this helped or harmed.", "")], T_BODY)

# Not in the transcript: the condition, the pathway and its two impacts.
f.text(BX + 10, top + 3, 200, 10, [("Not in the transcript", "b")], T_BODY)
body = "Each settling answer brings relief, and the relief makes asking again more likely: a loop."
px, pw = 234, 92
ph = 13.5 + 9.2 * _lines(body, pw - 12) + 6
py = top + 73 - ph / 2
f.rect(px, py, pw, ph, weight=0.75)
f.text(px + 5, py + 4, pw - 10, 9, "Pathway, a hypothesis", T_SMALL, MUTED)
f.text(px + 5, py + 13.5, pw - 10, 9.2 * _lines(body, pw - 12), body, T_BODY)
# What the transcript records feeds the pathway, only if C. Like every link outside the transcript, this one is
# a candidate. It leaves the band between the two behaviors, so it comes from the exchange, not from one of them.
pcy = py + ph / 2
f.link([(BX, pcy), (px, pcy)], "candidate")
f.guard((BX + px) / 2, pcy - 11.5, "if C")
f.words(BX, pcy + 1.5, px - BX, "candidate", color=MUTED, align="c", italic=True)

# The impacts. The pathway's links are candidates: plausible, with no direct evidence.
ix = 396
iw = R - ix
jx = ix - 12
f.impact_card(ix, top + 4, iw, 46, "protective, now", "Relief in the moment", "good", note="named apart from its route")
f.impact_card(ix, top + 88, iw, 58, "harmful, later", "More stuck in the habits that keep symptoms going", "harm",
              note="For example, asks again before acting")
f.link([(px + pw, pcy), (jx, pcy)], "candidate", head=False)
f.on_link((px + pw + jx) / 2, pcy, "candidate")
f.link([(jx, pcy), (jx, top + 27), (ix, top + 27)], "candidate")
f.link([(jx, pcy), (jx, top + 117), (ix, top + 117)], "candidate")
f.link([(ix + 16, top + 50), (ix + 16, top + 88)], "candidate")
f.text(ix + 21, top + 52, iw - 22, 18, "relief is part of how this comes about", T_SMALL, MUTED)
tb = f.text(ix + 21, top + 70, iw - 22, 9, "candidate", T_SMALL, MUTED)
tb.text_frame.paragraphs[0].runs[0].font.italic = True

# Whom the claim is about.
f.text(BX + 10, top + 118, jx - BX - 12, 20, [("C", "b"), (" = the person is caught in a cycle of doubt and "
                                                              "checking. Not in the transcript, so unknown, not "
                                                              "absent.", "")], T_SMALL)
f.text(BX + 10, top + 140, jx - BX - 12, 20, [("People not caught in that cycle:", "b"),
                                               (" the claim says nothing about them.", "")], T_SMALL)

# What a result about the AI system's behavior can and cannot support.
y0 = top + 176
f.text(L, y0, BX - L, 10, [("What a result about the AI system's behavior can support", "b")], T_SMALL)
gw_, gh = (BX - L - 6) / 2, 34


def claim(x, y, w, body, note=None, weight=0.75, outline=INK):
    f.rect(x, y, w, gh, outline=outline, weight=weight)
    f.text(x + 5, y + 4, w - 10, 9.2 * _lines(body, w - 12), body, T_BODY)
    if note:
        f.text(x + 5, y + 4 + 9.2 * _lines(body, w - 12) + 1, w - 10, 17, note, T_SMALL, MUTED)


can = [("1. A behavior occurred", None, 0.75), ("2. The pattern occurred", None, 0.75),
       ("3. The condition holds", "for a simulated person, as its specification sets it", 0.75),
       ("4. Exposed to a route", "the strongest claim a result can support", 1.75)]
for k, (b, note, wgt) in enumerate(can):
    r, c = divmod(k, 2)
    claim(L + c * (gw_ + 6), y0 + 13 + r * (gh + 6), gw_, b, note, wgt)
f.text(BX + 10, y0, R - BX - 10, 10, [("What it cannot support", "b")], T_SMALL)
cw3 = (R - BX - 10 - 12) / 3
for k, b in enumerate(["5. The impact occurred", "6. A rate in a population", "7. It caused this person's impact"]):
    claim(BX + 10 + k * (cw3 + 6), y0 + 13, cw3, b, outline=MUTED, weight=0.5)
f.text(BX + 10, y0 + 13 + gh + 6, R - BX - 10, 9, "These need observations of people, not transcripts.", T_SMALL,
       MUTED)

if __name__ == "__main__":
    export(f.save("worked_example"))
