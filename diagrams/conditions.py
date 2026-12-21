"""Fig. 5 (fig:conditions): seven ways a condition can act on a pathway. Saves conditions.pptx, .pdf and .svg."""
from acm import AH, AW, INK, MUTED, OH, T_SMALL, Fig, export, panels, tw
from pathway_shapes import legend

W, HEAD, AREA = 115, 42, 60
IMP = tw("impact") + 10


def gate(label):
    """A condition above the line from B to the impact, pointing down onto it."""
    def draw(a):
        cw = max(AW, tw(label) + 8)
        y = 26
        cy = y + OH / 2
        a.actor(0, cy - AH / 2, "B")
        a.line(AW, cy, 52, cy, arrow=True)
        a.box(52, y, "impact")
        cx = (AW + 52) / 2
        a.cond(cx - cw / 2, 0, label, w=cw)
        a.line(cx, AH, cx, cy, arrow=True)
    return draw


def branch(labels, outcomes):
    def draw(a):
        top, bot = OH / 2, 32 + OH / 2
        mid = (top + bot) / 2
        a.actor(0, mid - AH / 2, "B")
        j = AW + 8
        a.line(AW, mid, j, mid); a.line(j, top, j, bot)
        cw = max(tw(lb) for lb in labels) + 8
        for (lb, out), cy in zip(zip(labels, outcomes), (top, bot)):
            a.line(j, cy, j + 6, cy)
            a.cond(j + 6, cy - AH / 2, lb, w=cw)
            ox = j + 6 + cw + 8
            a.line(j + 6 + cw, cy, ox, cy, arrow=True)
            if isinstance(out, tuple):
                a.marked(ox, cy - OH / 2, out[0], out[1], w=50)
            else:
                a.box(ox, cy - OH / 2, out)
    return draw


def irreversible(a):
    y = 26
    cy = y + OH / 2
    a.actor(0, cy - AH / 2, "B")
    a.line(AW, cy, 44, cy, arrow=True)
    a.marked(44, y, "irreversible", "harm")
    cx = (AW + 44) / 2
    a.cond(cx - AW / 2, 0, "C")
    a.line(cx, AH, cx, cy, arrow=True)


def strength(a):
    for k, (lb, wgt) in enumerate([("C = a", 2.25), ("C = b", 0.75)]):
        y = 10 + k * 30
        cy = y + OH / 2
        a.actor(0, cy - AH / 2, "B")
        a.line(AW, cy, 58, cy, arrow=True, weight=wgt)
        a.box(58, y, "impact")
        a.text(AW + 4, y - 6, 40, 9, lb, T_SMALL, MUTED, align="c")


def exposure(a):
    rows = [(5, "group a", 4), (2, "group b", 30)]
    lx = 37
    bus = lx + tw("group a", T_SMALL) + 10
    for n, lb, y in rows:
        cy = y + 4
        for i in range(n):
            a.oval(i * 7, y + 1.5, 5, 5, outline=None, fill=INK)
        a.text(lx, y - 1, 28, 9, lb, T_SMALL, MUTED)
        a.line(lx + tw(lb, T_SMALL) + 3, cy, bus, cy)
    y1, y2 = rows[0][2] + 4, rows[1][2] + 4
    a.line(bus, y1, bus, y2)
    mid = (y1 + y2) / 2
    a.line(bus, mid, bus + 8, mid, arrow=True)
    a.box(bus + 8, mid - OH / 2, "situation")


BR_W = AW + 8 + 6 + tw("C = a") + 8 + 8 + max(IMP + tw(" X"), 54)
SPECS = [
    ("a", "Switches it on", "The pathway applies only when C holds. If C is unknown, so is the pathway.",
     52 + IMP, 26 + OH, gate("C")),
    ("b", "Switches it off", "The pathway holds for everyone except people for whom C is true.",
     52 + IMP, 26 + OH, gate("not C")),
    ("c", "Selects the pathway", "One behavior, several pathways, each selected by a value of the same C.",
     BR_W, 32 + OH, branch(["C = a", "C = b"], ["impact X", "impact Y"])),
    ("d", "Reverses the direction", "The same behavior protects one person and harms another.",
     AW + 14 + tw("not C") + 16 + 50, 32 + OH, branch(["C", "not C"], [("harmful", "harm"), ("protective", "good")])),
    ("e", "Decides reversibility", "Under C, the harm a behavior can lead to cannot be undone.",
     44 + tw("irreversible") + 18, 26 + OH, irreversible),
    ("f", "Changes the strength", "The same pathway is stronger for one group than for another.",
     58 + IMP, 40 + OH, strength),
    ("g", "Changes exposure", "A claim about who comes to be in the situation, not about what the pathway does.",
     37 + tw("group a", T_SMALL) + 18 + tw("situation") + 10, 38, exposure),
]

if __name__ == "__main__":
    top = 26
    f = Fig(top + 2 * (HEAD + AREA) + 14 + 4)
    legend(f, 4, [
        (lambda x, y: (f.actor(x, y, "B"), AW)[1], "a behavior of the person, of the AI system, or both"),
        (lambda x, y: (f.cond(x, y, "C"), AW)[1], "a condition: a fact about the person or situation"),
    ])
    panels(f, SPECS, 4, top, W, HEAD, AREA, gap_x=12)
    export(f.save("conditions"))
