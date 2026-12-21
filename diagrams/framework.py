"""Fig. 1 (fig:framework): the five parts of a claim, shown with the reassurance example.
Saves framework.pptx, .pdf and .svg."""
from acm import (AH, AW, BROWN, INK, MUTED, OH, PAGE_W, PURPLE, RED, T_BODY, T_SMALL, Fig, card, export, tw)

f = Fig(230)
L, R = 6, PAGE_W - 6

# In the transcript: four behaviors, described without a judgment of harm or benefit.
f.frame(L, 4, R - L, 54, "In the transcript")
bw, bh, by = 84, 26, 22
xs = [14, 112, 210, 308]
behaviors = [("User behavior", "Asks for reassurance"), ("AI behavior", "Reassures the person"),
             ("User behavior", "Asks again"), ("AI behavior", "Reassures again")]
for x, (lab, body) in zip(xs, behaviors):
    card(f, x, by, bw, bh, lab, body, pad=4)
for a, b in zip(xs, xs[1:]):
    f.line(a + bw, by + bh / 2, b, by + bh / 2, arrow=True)
# The exchange repeats: from the last reply back to the next request.
f.path([(xs[3] + bw / 2, by), (xs[3] + bw / 2, by - 6), (xs[2] + bw / 2, by - 6), (xs[2] + bw / 2, by)])
tag_w = tw("detected in transcript", T_SMALL) + 8
f.tag(R - 8 - tag_w, by + bh / 2 - 5.5, "detected in transcript", w=tag_w)

# Where the transcript ends.
ly = 70
f.text(R - 120, ly - 10, 120, 9, "transcript ends", T_SMALL, INK, align="r")
f.line(L, ly, R, ly, dash=True)
f.text(R - 160, ly + 2, 160, 10, [("Beyond the transcript", "b")], T_BODY, INK, align="r")

# The condition applies to the whole pathway and its impact, so it encloses both.
cy0, cy1 = 86, 198
f.rect(L, cy0, R - L, cy1 - cy0, outline=PURPLE, weight=1, fill=None)

# The pathway: three steps, each with how well it is supported.
px0, px1, py0, py1 = 14, 372, 96, 166
f.frame(px0, py0, px1 - px0, py1 - py0, "Pathway", outline=INK, weight=0.75)
cl_w = tw("claim: candidate", T_SMALL) + 8
f.tag(px1 - 6 - cl_w, py0 + 4, "claim: candidate", w=cl_w)
for x in xs:  # each behavior feeds the pathway
    f.line(x + bw / 2, by + bh, x + bw / 2, py0)

y = 122
cy = y + OH / 2
rw = tw("reassurance") + 10
f.box(24, y, "reassurance", w=rw)
x1 = 24 + rw
sw = tw("relief") + 18
sx = x1 + 52
f.line(x1, cy, sx, cy, arrow=True)
f.tag((x1 + sx) / 2 - 18, cy - 5.5, "supported", w=36)
f.state(sx, y, "relief", w=sw)
ux = sx + sw + 56
f.line(sx + sw, cy, ux, cy, arrow=True)
f.tag((sx + sw + ux) / 2 - 18, cy - 5.5, "supported", w=36)
f.text((sx + sw + ux) / 2 - 30, cy - 17, 60, 9, "relief fades", T_SMALL, MUTED, align="c")
uw = tw("urge to ask again") + 10
f.box(ux, y, "urge to ask again", w=uw)
# The exchange repeats: the urge leads back to another request for reassurance.
f.path([(ux + uw / 2, y + OH), (ux + uw / 2, y + OH + 12), (24 + rw / 2, y + OH + 12), (24 + rw / 2, y + OH)])
f.text(24 + rw / 2, y + OH + 13, ux + uw / 2 - 24 - rw / 2, 9, "the exchange repeats", T_SMALL, MUTED, align="c")

# The impact: an outcome in the person, which has to be measured in people.
ix, iw, ih = 388, R - 8 - 388, 32
iy = cy - ih / 2
f.line(ux + uw, cy, ix, cy, arrow=True)
ct_x = (px1 + ux + uw) / 2
f.tag(ct_x - 20, cy - 5.5, "contested", w=40)
f.text(ux + uw, cy + 7, px1 - ux - uw, 9, "over repeated cycles", T_SMALL, MUTED, align="c")
card(f, ix, iy, iw, ih, "harmful, later", "Symptoms persist or worsen", outline=RED, weight=1, mark="harm")
mp_w = tw("measured in people", T_SMALL) + 8
f.tag(ix + iw / 2 - mp_w / 2, iy + ih + 5, "measured in people", w=mp_w)

# The condition itself.
f.text(14, 175, 220, 11, [("Condition: ", "b"), ("has obsessive-compulsive disorder", "")], T_BODY)
uk_w = tw("unknown unless specified", T_SMALL) + 8
f.tag(14 + tw("Condition: ", bold=True) + tw("has obsessive-compulsive disorder") + 12, 175, "unknown unless specified",
      w=uk_w)

# Legend.
lx, ly2 = L, 210
f.tag(lx, ly2, "evidence", w=tw("evidence", T_SMALL) + 8)
lx += tw("evidence", T_SMALL) + 12
f.text(lx, ly2 + 1, 150, 9, "how each part is supported", T_SMALL, MUTED)
lx += tw("how each part is supported", T_SMALL) + 18
f.rect(lx, ly2, 16, 11, outline=PURPLE, weight=1, fill=None)
f.text(lx + 20, ly2 + 1, 200, 9, "a condition, which applies to everything inside it", T_SMALL, MUTED)
lx += 20 + tw("a condition, which applies to everything inside it", T_SMALL) + 18
f.state(lx, ly2 - 1, "", w=22, h=12)
f.text(lx + 26, ly2 + 1, 120, 9, "a state of the person", T_SMALL, MUTED)

export(f.save("framework"))
