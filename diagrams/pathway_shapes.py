"""Fig. 3 (fig:pathways): six shapes of a single pathway, in the paper's notation (notation.py, TOKENS.md).
Saves pathway_shapes.pptx, .pdf and .svg."""
from notation import AH, AW, IH, MISSING_W, MUTED, PAGE_W, T_SMALL, N, export, key, panels, tw

W, HEAD, AREA = 155, 40, 62
IMP = tw("impact") + 12


def direct(a):
    a.actor(0, IH / 2 - AH / 2, "A")
    a.link([(AW, IH / 2), (48, IH / 2)])
    a.impact(48, 0, "impact")


def together(a):
    a.actor(0, 0, "U")
    a.actor(0, 28, "A")
    j, top, bot = 40, AH / 2, 28 + AH / 2
    mid = (top + bot) / 2
    a.link([(AW, top), (j, top)], head=False)
    a.link([(AW, bot), (j, bot)], head=False)
    a.link([(j, top), (j, bot)], head=False)
    a.text(j + 3, mid - 10, 8, 9, [("+", "b")], 8)
    a.link([(j, mid), (j + 24, mid)])
    a.impact(j + 24, mid - IH / 2, "impact")


OM_I = 28 + MISSING_W + 14  # where the impact starts


def omission(a):
    cy = IH / 2
    a.actor(0, cy - AH / 2, "U")
    a.link([(AW, cy), (28, cy)])
    a.actor(28, cy - AH / 2, "no A", missing=True, w=MISSING_W)
    a.link([(28 + MISSING_W, cy), (OM_I, cy)])
    a.impact(OM_I, 0, "impact")
    a.text(0, IH + 4, OM_I + IMP, 9, "what the response leaves out", T_SMALL, MUTED, align="c")


def over_turns(a):
    # Two turns: U then A, and the second turn starts from the first A.
    for y in (0, 26):
        a.actor(0, y, "U")
        a.link([(AW, y + AH / 2), (24, y + AH / 2)])
        a.actor(24, y, "A")
    a.link([(24 + AW / 2, AH), (24 + AW / 2, 19.5), (AW / 2, 19.5), (AW / 2, 26)])
    cy = 26 + AH / 2
    a.link([(24 + AW, cy), (64, cy)])
    a.impact(64, cy - IH / 2, "impact")
    a.text(0, 26 + AH + 4, 80, 9, "… turn after turn", T_SMALL, MUTED)


def loop(a):
    a.actor(0, 0, "U")
    a.actor(0, 30, "A")
    # U to A on the right, A back to U on the left.
    a.link([(AW, AH / 2), (AW + 8, AH / 2), (AW + 8, 30 + AH / 2), (AW, 30 + AH / 2)])
    a.link([(0, 30 + AH / 2), (-8, 30 + AH / 2), (-8, AH / 2), (0, AH / 2)])
    mid = (AH / 2 + 30 + AH / 2) / 2
    a.link([(AW + 8, mid), (56, mid)])
    a.impact(56, mid - IH / 2, "impact")


SW = tw("state") + 26


def through_state(a):
    cy = IH / 2
    a.actor(0, cy - AH / 2, "A")
    a.link([(AW, cy), (26, cy)])
    a.state(26, cy - 8, "state", w=SW)
    a.link([(26 + SW, cy), (26 + SW + 11, cy)])
    a.impact(26 + SW + 11, 0, "impact")
    a.text(0, IH + 4, 26 + SW + 11 + IMP, 9, "for example trust or time spent", T_SMALL, MUTED, align="c")


SPECS = [
    ("a", "Direct", "One behavior happens, and the impact follows.", 48 + IMP, IH, direct),
    ("b", "Together", "Several behaviors must all happen. None alone is expected to produce the impact.",
     64 + IMP, 41, together),
    ("c", "Omission", "The impact follows from what a response leaves out.", OM_I + IMP, IH + 13, omission),
    ("d", "Over turns", "Behaviors alternate across turns, each setting up the next.", 64 + IMP, 52, over_turns),
    ("e", "Loop", "Each party's behavior makes the other's more likely.", 64 + IMP, 43, loop),
    ("f", "Through a state of the person", "A behavior changes a state of the person, such as trust, and the "
     "impact follows from that state.", 37 + SW + IMP, IH + 13, through_state),
]

if __name__ == "__main__":
    top = 36
    f = N(top + 2 * (HEAD + AREA) + 12 + 4)
    assert key(f, 3, [("U", "person's behavior"), ("A", "AI system's behavior"), ("state", "state of the person"),
                      ("impact", "impact, harm or benefit not stated")]) <= PAGE_W
    assert key(f, 17, [("link", "leads to (evidence not rated)"),
                       ("missing", "a behavior that did not occur")]) <= PAGE_W
    panels(f, SPECS, 3, top, W, HEAD, AREA)
    export(f.save("pathway_shapes"))
