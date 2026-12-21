"""Fig. 4 (fig:connections): how pathways connect, in the paper's notation (notation.py, TOKENS.md). Each pathway has
a row, numbered at its first step; a step that pathways share spans their rows.
Saves pathway_connections.pptx, .pdf and .svg."""
from notation import AH, AW, IH, MUTED, PAGE_W, RULE, T_SMALL, N, export, key, panels, tw

W, HEAD, AREA = 155, 30, 84
X = 10       # the first step of a pathway that starts with U
S = 10       # an arrow between two boxes
AX = X + AW + S   # A, in every row
H2 = 26      # row height with two rows
H3 = 24      # row height with three rows

# (a) Chain
I1 = tw("impact 1") + 12
GL = tw("[if impact 1]", T_SMALL) + 8
CH_W = max(X + 2 * AW + 2 * S + I1, X + AW + GL + tw("impact 2") + 12)


def chain(a):
    y1, y2 = H2 / 2, H2 + H2 / 2
    a.number(X, y1, 1)
    a.actor(X, y1 - AH / 2, "U")
    a.link([(X + AW, y1), (AX, y1)])
    a.actor(AX, y1 - AH / 2, "A")
    a.link([(AX + AW, y1), (AX + AW + S, y1)])
    a.impact(AX + AW + S, y1 - IH / 2, "impact 1")
    a.seg(0, H2, CH_W, H2, color=RULE, weight=0.5)
    a.number(X, y2, 2)
    a.actor(X, y2 - AH / 2, "A")
    a.link([(X + AW, y2), (X + AW + GL, y2)])
    a.guard(X + AW + GL / 2, y2 - 11.5, "if impact 1")
    a.impact(X + AW + GL, y2 - IH / 2, "impact 2")


# (b) Join at the impact
JI_I = AX + AW + 26
JI_W = JI_I + tw("impact") + 12


def join_impact(a):
    ys = [H2 / 2, H2 + H2 / 2]
    a.number(AX, ys[0], 1)
    a.number(X, ys[1], 2)
    a.actor(X, ys[1] - AH / 2, "U")
    a.link([(X + AW, ys[1]), (AX, ys[1])])
    for y in ys:
        a.actor(AX, y - AH / 2, "A")
        a.link([(AX + AW, y), (JI_I, y)])
    a.seg(0, H2, JI_I - 4, H2, color=RULE, weight=0.5)
    a.impact(JI_I, 3, "impact", w=JI_W - JI_I, h=2 * H2 - 6)
    a.text(JI_I - 20, -9, JI_W - JI_I + 40, 9, "shared by 1 and 2", T_SMALL, MUTED, align="c")


# (c) Join at a shared step
TOP = 12                 # room for "shared by 1, 2 and 3"
SX = AX + AW + 20        # the shared state
SEW = tw("state") + 22   # its width
SI = SX + SEW + 9        # the shared impact
JS_W = SI + tw("impact") + 12


def join_shared(a):
    ys = [TOP + H3 / 2 + k * H3 for k in range(3)]
    eh = 3 * H3 - 6
    ecy = TOP + 1.5 * H3
    for k, y in enumerate(ys):
        if k == 1:
            a.number(X, y, 2)
            a.actor(X, y - AH / 2, "U")
            a.link([(X + AW, y), (AX, y)])
        else:
            a.number(AX, y, k + 1)
        a.actor(AX, y - AH / 2, "A")
        # The arrow ends on the ellipse's edge at this row's height.
        dy = (y - ecy) / (eh / 2)
        edge = SX + SEW / 2 - SEW / 2 * (1 - dy * dy) ** 0.5
        a.link([(AX + AW, y), (edge, y)])
    for k in (1, 2):
        a.seg(0, TOP + k * H3, SX - 3, TOP + k * H3, color=RULE, weight=0.5)
    a.state(SX, TOP + 3, "state", w=SEW, h=eh)
    a.link([(SX + SEW, ecy), (SI, ecy)])
    a.impact(SI, TOP + 3, "impact", w=JS_W - SI, h=eh)
    a.text(SX - 4, 0, JS_W - SX + 4, 9, "shared by 1, 2 and 3", T_SMALL, MUTED, align="c")


SPECS = [
    ("a", "Chain", "The impact of one pathway becomes a condition of the next.", CH_W, 2 * H2, chain),
    ("b", "Join at the impact", "Several pathways reach the same impact and share nothing before it.",
     JI_W, 2 * H2, join_impact),
    ("c", "Join at a shared step", "Pathways join at a step and share the steps after it.",
     JS_W, TOP + 3 * H3, join_shared),
]

if __name__ == "__main__":
    top = 48
    f = N(top + HEAD + AREA + 4)
    rows = [[("U", "person's behavior"), ("A", "AI system's behavior"), ("state", "state of the person"),
             ("impact", "impact, harm or benefit not stated")],
            [("link", "leads to (evidence not rated)"), ("guard", "the link holds only if C is true")],
            [("rows", "one row per pathway, numbered at its first step; a step drawn across rows is one they share")]]
    for k, items in enumerate(rows):
        assert key(f, 3 + 14 * k, items) <= PAGE_W, k
    for s in SPECS:
        assert s[3] <= W, (s[0], s[3])
    panels(f, SPECS, 3, top, W, HEAD, AREA, gap_x=16)
    export(f.save("pathway_connections"))
