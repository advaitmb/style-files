"""Fig. 1 (fig:framework): the five parts of a claim, shown with the reassurance example, in the paper's notation
(notation.py, TOKENS.md). Saves framework.pptx, .pdf and .svg."""
from notation import BH, PAGE_W, RULE, T_BODY, T_SMALL, N, export, key, mw, tw

f = N(170)
L, R = 6, PAGE_W - 6

key(f, 3, [("U", "person's behavior"), ("A", "AI system's behavior"), ("state", "state of the person"),
           ("harm", "harmful impact"), ("band", "in the transcript")])
key(f, 17, [("supported", "supported"), ("candidate", "candidate"), ("contested", "contested"),
            ("guard", "the link holds only if C is true")])

# Time: during the conversation, then later. The impact is the only thing that comes later.
IW = 80
ix = R - IW
T = ix - 7
top = 33
f.heading(L, top, T - L, "During the conversation")
f.heading(T, top, R - T, "Later")
f.seg(T, top - 1, T, 138, color="b5b5b5", weight=0.5)

# In the transcript: two exchanges. Order in time is left to right.
b0, bh = 44, 36
f.band(L, b0, T - 6 - L, bh, "In the transcript")
by = b0 + 16
cyb = by + BH / 2
u1x = 14
u1w = f.behavior(u1x, by, "U", "Asks for reassurance")
a1x = u1x + u1w + 14
a1w = f.behavior(a1x, by, "A", "Reassures the person")
f.link([(u1x + u1w, cyb), (a1x, cyb)], "supported")
f.text(11, b0 + bh + 5, 150, 10, [("Not in the transcript", "b")], T_BODY)

# The pathway: the reply brings relief, relief fades into the urge to ask again, and the person asks again.
sy = 114
cy = sy + BH / 2
rw = tw("relief") + 26
acx = a1x + a1w / 2
rx = acx - rw / 2
f.state(rx, sy, "relief", w=rw)
f.link([(acx, by + BH), (acx, sy)], "supported")
f.guard(acx + 4, (by + BH + sy) / 2 - 4.5, "if OCD", align="l")

gw = tw("urge to ask again") + 26
gx = rx + rw + 50
f.state(gx, sy, "urge to ask again", w=gw)
f.link([(rx + rw, cy), (gx, cy)], "supported")
f.text(rx + rw, cy - 11, gx - rx - rw, 9, "relief fades", T_SMALL, "5c5c5c", align="c")

gcx = gx + gw / 2
u2w = mw("U") + tw("  Asks again") + 10
u2x = gcx - u2w / 2
f.behavior(u2x, by, "U", "Asks again")
f.link([(gcx, sy), (gcx, by + BH)], "supported")
a2x = u2x + u2w + 14
a2w = f.behavior(a2x, by, "A", "Reassures again")
f.link([(u2x + u2w, cyb), (a2x, cyb)], "supported")
f.text(a2x + a2w + 3, by + 2, 14, 10, "…", T_BODY, "5c5c5c")
assert a2x + a2w + 17 < T - 6, (a2x + a2w + 17, T - 6)

# The impact, later: over repeated cycles, symptoms persist or worsen. This link is contested.
ih = 42
iy = cy - ih / 2
f.impact_card(ix, iy, IW, ih, "harmful", "Symptoms persist\nor worsen", "harm")
f.link([(gx + gw, cy), (ix, cy)], "contested")
f.on_link((gx + gw + ix) / 2, cy, "contested")
f.text(gx + gw, cy - 13, ix - gx - gw, 9, "over repeated cycles", T_SMALL, "5c5c5c", align="c")

# Whom the claim is about, and how well the whole claim is supported.
OCD_LINE = (" from this link on, the pathway holds only if the person has obsessive-compulsive disorder, which is "
            "unknown unless the data say so.")
f.text(11, 144, 440, 10, [("[if OCD]:", "b"), (OCD_LINE, "")], T_SMALL)
f.text(11, 155, 380, 10, [("People without OCD:", "b"), (" the claim says nothing about them.", "")], T_SMALL)
f.text(R - 150, 155, 150, 10, [("Whole claim: ", ""), ("candidate", "b")], T_SMALL, align="r")

if __name__ == "__main__":
    export(f.save("framework"))
