"""Fig. 3 (fig:pathways): six shapes of a single pathway. Saves pathway_shapes.pptx, .pdf and .svg."""
from acm import AH, AW, MUTED, OH, T_SMALL, Fig, export, panels, tw

W, HEAD, AREA = 155, 40, 62


def legend(f, y, items, x=4):
    """items: [(draw(x, y) -> width, label)] in one row."""
    for draw, label in items:
        x += draw(x, y) + 4
        f.text(x, y + 1, tw(label) + 4, 10, label, 7.5)
        x += tw(label) + 18


def direct(a):
    a.actor(0, OH / 2 - AH / 2, "A")
    a.line(AW, OH / 2, 48, OH / 2, arrow=True)
    a.box(48, 0, "impact")


def together(a):
    a.actor(0, 0, "U"); a.actor(0, 28, "A")
    j, top, bot = 40, AH / 2, 28 + AH / 2
    mid = (top + bot) / 2
    a.line(AW, top, j, top); a.line(AW, bot, j, bot); a.line(j, top, j, bot)
    a.text(j + 3, mid - 10, 8, 9, [("+", "b")], 8)
    a.line(j, mid, j + 24, mid, arrow=True)
    a.box(j + 24, mid - OH / 2, "impact")


def omission(a):
    cy = OH / 2
    a.actor(0, cy - AH / 2, "U")
    a.line(AW, cy, 28, cy, arrow=True)
    a.actor(28, cy - AH / 2, "A?", dash=True, w=20)
    a.line(48, cy, 62, cy, arrow=True)
    a.box(62, 0, "impact")
    a.text(0, OH + 4, 100, 9, "what the response leaves out", T_SMALL, MUTED, align="c")


def over_turns(a):
    # Two turns: U then A, and the second turn starts from the first A.
    for k, y in enumerate([0, 26]):
        a.actor(0, y, "U"); a.line(AW, y + AH / 2, 24, y + AH / 2, arrow=True); a.actor(24, y, "A")
    a.path([(24 + AW / 2, AH), (24 + AW / 2, 19), (AW / 2, 19), (AW / 2, 26)])
    cy = 26 + AH / 2
    a.line(24 + AW, cy, 64, cy, arrow=True)
    a.box(64, cy - OH / 2, "impact")
    a.text(0, 26 + AH + 4, 80, 9, "… turn after turn", T_SMALL, MUTED)


def loop(a):
    a.actor(0, 0, "U"); a.actor(0, 30, "A")
    cx = AW / 2
    # U to A on the right, A back to U on the left.
    a.path([(AW, AH / 2), (AW + 8, AH / 2), (AW + 8, 30 + AH / 2), (AW, 30 + AH / 2)])
    a.path([(0, 30 + AH / 2), (-8, 30 + AH / 2), (-8, AH / 2), (0, AH / 2)])
    mid = (AH / 2 + 30 + AH / 2) / 2
    a.line(AW + 8, mid, 56, mid, arrow=True)
    a.box(56, mid - OH / 2, "impact")


def through_state(a):
    a.actor(0, OH / 2 - AH / 2, "A")
    a.line(AW, OH / 2, 26, OH / 2, arrow=True)
    sw = tw("state") + 16
    a.state(26, 0, "state", w=sw)
    a.line(26 + sw, OH / 2, 26 + sw + 11, OH / 2, arrow=True)
    a.box(26 + sw + 11, 0, "impact")
    a.text(0, OH + 4, 26 + sw + 11 + tw("impact") + 10, 9, "for example trust or time spent", T_SMALL, MUTED,
           align="c")


IMP = tw("impact") + 10
SPECS = [
    ("a", "Direct", "One behavior happens, and the impact follows.", 48 + IMP, OH, direct),
    ("b", "Together", "Several behaviors must all happen. None alone is expected to produce the impact.",
     64 + IMP, 41, together),
    ("c", "Omission", "The impact follows from what a response leaves out.", 100, OH + 13, omission),
    ("d", "Over turns", "Behaviors alternate across turns, each setting up the next.", 64 + IMP, 52, over_turns),
    ("e", "Loop", "Each party's behavior makes the other's more likely.", 64 + IMP, 43, loop),
    ("f", "Through a state of the person", "A behavior changes a state of the person, such as trust, and the "
     "impact follows from that state.", 37 + tw("state") + 16 + IMP, OH + 13, through_state),
]

if __name__ == "__main__":
    top = 26
    f = Fig(top + 2 * (HEAD + AREA) + 14 + 4)
    legend(f, 4, [
        (lambda x, y: (f.actor(x, y, "U"), AW)[1], "a behavior of the person"),
        (lambda x, y: (f.actor(x, y, "A"), AW)[1], "a behavior of the AI system"),
        (lambda x, y: (f.box(x, y - 1, "impact"), IMP)[1], "an impact on the person"),
    ])
    panels(f, SPECS, 3, top, W, HEAD, AREA)
    export(f.save("pathway_shapes"))
