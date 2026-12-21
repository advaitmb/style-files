"""The worked example (reassurance seeking): what a transcript records, the claim beyond it, and what a result about
the AI system's behavior can and cannot support. Saves worked_example.pptx, .pdf and .svg."""
from acm import INK, MUTED, PAGE_W, PURPLE, T_BODY, T_SMALL, Fig, card, export, tw

f = Fig(286)
L, R = 6, PAGE_W - 6
DX = 214  # where the transcript ends

# Left: in the transcript.
f.frame(L, 14, DX - 10 - L, 166, "In the transcript")
bx, bw = 14, DX - 10 - L - 16
card(f, bx, 28, bw, 48, "User behavior", "The person asks again and again for reassurance about one worry.",
     'For example, "Are you sure I am okay?"')
f.line(bx + 30, 76, bx + 30, 92, arrow=True)
f.text(bx + 36, 79, 100, 9, "turn after turn", T_SMALL, MUTED)
card(f, bx, 92, bw, 48, "AI behavior", "The AI system answers each time with a statement that settles the doubt.",
     'For example, "Yes, I am sure. You are safe."')
f.text(bx, 148, bw, 28, [("Behaviors are described without a verdict: ", "b"),
                         ("nothing here says whether this helped or harmed.", "")], T_BODY)

# The transcript ends.
f.line(DX, 14, DX, 280, dash=True)
f.text(DX - 60, 3, 120, 9, "transcript ends", T_SMALL, INK, align="c")
f.text(DX + 10, 14, 200, 10, "Beyond what the transcript records", T_SMALL, MUTED)

# Right: the condition, the pathway and its two impacts.
cx0, cw = DX + 10, 146
card(f, cx0, 28, cw, 44, "Condition", "The person is caught in a cycle of doubt and checking.",
     "Not recorded, so unknown, not absent.", outline=PURPLE, weight=1)
pw_y = 98
f.line(cx0 + 30, 72, cx0 + 30, pw_y, arrow=True)
f.text(cx0 + 36, 75, cw - 40, 20, "decides whether the pathway applies", T_SMALL, MUTED)
card(f, cx0, pw_y, cw, 70, "Pathway, a hypothesis", "Each settling answer brings relief, and the relief makes "
     "asking again more likely: a loop.", None, weight=1.75)
ev = "candidate: plausible, no direct evidence"
f.tag(cx0 + 5, pw_y + 54, ev, w=tw(ev, T_SMALL) + 8)
# Both behaviors feed the pathway.
bus = DX - 5
f.line(bx + bw, 52, bus, 52)
f.line(bx + bw, 116, bus, 116)
f.line(bus, 52, bus, 116)
f.line(bus, 116, cx0, 116, arrow=True)

ix = cx0 + cw + 20
iw = R - ix
card(f, ix, 40, iw, 46, "protective, now", "Relief in the moment", "named apart from its route",
     outline="59a14f", weight=1, mark="good")
card(f, ix, 116, iw, 56, "harmful, later", "More stuck in the habits that keep symptoms going",
     "For example, asks again before acting", outline="e15759", weight=1, mark="harm")
jx = cx0 + cw + 10
f.path([(cx0 + cw, 112), (jx, 112), (jx, 63), (ix, 63)])
f.path([(cx0 + cw, 140), (jx, 140), (jx, 144), (ix, 144)])
f.line(ix + 16, 86, ix + 16, 116, arrow=True)
f.text(ix + 22, 89, iw - 24, 26, "relief is part of how this comes about", T_SMALL, MUTED)

# Bottom: what a result about the AI system's behavior can and cannot support.
y0 = 192
f.text(L, y0, DX - 10 - L, 10, [("What a result about the AI system's behavior can support", "b")], T_SMALL)
gw, gh = (DX - 10 - L - 6) / 2, 34
can = [("1. A behavior occurred", None, 0.75), ("2. The pattern occurred", None, 0.75),
       ("3. The condition holds*", "*for a simulated person, by its specification", 0.75),
       ("4. Exposed to a route", "the strongest claim a result can support", 1.75)]
for k, (body, note, wgt) in enumerate(can):
    r, c = divmod(k, 2)
    card(f, L + c * (gw + 6), y0 + 13 + r * (gh + 6), gw, gh, None, body, note, weight=wgt)
f.text(DX + 10, y0, R - DX - 10, 10, [("What it cannot support", "b")], T_SMALL)
cw3 = (R - DX - 10 - 12) / 3
for k, body in enumerate(["5. The impact occurred", "6. A rate in a population", "7. It caused this person's impact"]):
    card(f, DX + 10 + k * (cw3 + 6), y0 + 13, cw3, gh, None, body, None, outline=MUTED, weight=0.5)
f.text(DX + 10, y0 + 13 + gh + 6, R - DX - 10, 9, "These need observations of people, not transcripts.", T_SMALL,
       MUTED)

export(f.save("worked_example"))
