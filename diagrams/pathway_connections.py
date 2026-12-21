"""Fig. 4 (fig:connections): how pathways connect. Saves pathway_connections.pptx, .pdf and .svg."""
from acm import AH, AW, MUTED, OH, T_SMALL, Fig, export, panels, tw
from pathway_shapes import legend

W, HEAD, AREA = 155, 30, 92
IMP = tw("impact") + 10
P = 4  # padding inside a dashed outline


def chain(a):
    # First pathway: U -> A -> impact.
    a.frame(0, 0, 3 * P + AW * 2 + 20 + IMP + 6, OH + 2 * P, dash=True)
    y = P + OH / 2
    a.actor(P, y - AH / 2, "U"); a.line(P + AW, y, P + AW + 8, y, arrow=True)
    a.actor(P + AW + 8, y - AH / 2, "A"); a.line(P + 2 * AW + 8, y, P + 2 * AW + 20, y, arrow=True)
    ix = P + 2 * AW + 20
    a.box(ix, P, "impact")
    # Second pathway: C + A -> impact. Its condition is the first pathway's impact.
    y2 = 46
    a.frame(0, y2 - P - OH / 2, 3 * P + AW * 2 + 30 + IMP, OH + 2 * P, dash=True)
    a.cond(P, y2 - AH / 2, "C")
    a.text(P + AW + 1, y2 - 6, 8, 9, [("+", "b")], 8)
    a.actor(P + AW + 10, y2 - AH / 2, "A"); a.line(P + 2 * AW + 10, y2, P + 2 * AW + 22, y2, arrow=True)
    a.box(P + 2 * AW + 22, y2 - OH / 2, "impact")
    a.path([(ix + IMP / 2, P + OH), (ix + IMP / 2, 26), (P + AW / 2, 26), (P + AW / 2, y2 - AH / 2)])


def meet_at_impact(a):
    y1, y2 = P + AH / 2, 40 + P + AH / 2
    a.frame(0, 0, AW + 2 * P, AH + 2 * P, dash=True)
    a.actor(P, P, "A")
    a.frame(0, 40, 2 * AW + 8 + 2 * P, AH + 2 * P, dash=True)
    a.actor(P, 40 + P, "U"); a.line(P + AW, y2, P + AW + 8, y2, arrow=True); a.actor(P + AW + 8, 40 + P, "A")
    bus = 64
    a.line(P + AW, y1, bus, y1); a.line(P + 2 * AW + 8, y2, bus, y2); a.line(bus, y1, bus, y2)
    mid = (y1 + y2) / 2
    a.line(bus, mid, bus + 14, mid, arrow=True)
    a.box(bus + 14, mid - OH / 2, "impact")


def meet_partway(a):
    ys = [0, 24, 48]
    w2 = 2 * AW + 8 + 2 * P
    for k, y in enumerate(ys):
        if k == 1:
            a.frame(0, y, w2, AH + 2 * P, dash=True)
            a.actor(P, y + P, "U"); a.line(P + AW, y + P + AH / 2, P + AW + 8, y + P + AH / 2, arrow=True)
            a.actor(P + AW + 8, y + P, "A")
        else:
            a.frame(AW + 8, y, AW + 2 * P, AH + 2 * P, dash=True)
            a.actor(AW + 8 + P, y + P, "A")
    bus = w2 + 6
    cys = [y + P + AH / 2 for y in ys]
    for cy in cys:
        a.line(w2 - P, cy, bus, cy)
    a.line(bus, cys[0], bus, cys[2])
    mid = cys[1]
    sw = tw("state") + 16
    sx = bus + 12
    a.frame(sx - 5, mid - OH / 2 - 14, sw + 10 + IMP + 10, OH + 19, "shared steps")
    a.line(bus, mid, sx, mid, arrow=True)
    a.state(sx, mid - OH / 2, "state", w=sw)
    a.line(sx + sw, mid, sx + sw + 10, mid, arrow=True)
    a.box(sx + sw + 10, mid - OH / 2, "impact")


SPECS = [
    ("a", "Chain", "The impact of one pathway becomes a condition of the next.",
     3 * P + AW * 2 + 30 + IMP, 46 + P + OH / 2, chain),
    ("b", "Meet at the impact", "Several pathways reach the same impact and share nothing before it.",
     78 + IMP, 40 + AH + 2 * P, meet_at_impact),
    ("c", "Meet partway", "Pathways join at a step and share the steps after it.",
     2 * AW + 8 + 2 * P + 6 + 12 - 5 + tw("state") + 16 + 10 + IMP + 10, 48 + AH + 2 * P, meet_partway),
]

if __name__ == "__main__":
    top = 26
    f = Fig(top + HEAD + AREA + 4)
    legend(f, 4, [
        (lambda x, y: (f.actor(x, y, "U"), AW)[1], "person's behavior"),
        (lambda x, y: (f.actor(x, y, "A"), AW)[1], "AI system's behavior"),
        (lambda x, y: (f.state(x, y - 1, "state"), tw("state") + 16)[1], "state of the person"),
        (lambda x, y: (f.cond(x, y, "C"), AW)[1], "condition"),
        (lambda x, y: (f.frame(x, y - 1, 18, 15, dash=True), 18)[1], "steps of one pathway only"),
    ])
    panels(f, SPECS, 3, top, W, HEAD, AREA)
    export(f.save("pathway_connections"))
