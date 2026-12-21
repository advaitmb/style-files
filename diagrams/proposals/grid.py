"""Proposal 3, Labeled grid. Where a thing sits says what it is. Every figure is a grid whose rows are named at the
left: the framework's rows are who or what (person, AI system, the person's state, impact), the conditions figure's
rows are groups of people, and the connections figure's rows are pathways. A box that spans rows is shared by them.
Every box has the same shape. Time runs left to right, and evidence sits in its own strip under the links it rates.
"""
from base import (AH, AW, CONDITION_PANELS, CONNECTION_PANELS, INK, MUTED, PAGE_W, RULE, T_BODY, T_SMALL, P, export,
                  grid_panels, legend, tw)

HARM_MARK, GOOD_MARK = "b8322f", "2f7f79"
BH = 16


def box(f, x, y, label, w=None, h=BH, mono=False):
    w = w or tw(label) + 10
    f.rect(x, y, w, h, [(label, "m" if mono else "")], inset=(2, 0))
    return w


def actor(f, x, y, name):
    f.rect(x, y, AW, AH, [(name, "m")], inset=(1, 0))


def outcome(f, x, y, label, kind=None, w=None, h=BH):
    """A box with ✗ (harm) or ✓ (benefit or protection) before its label."""
    if kind is None:
        return box(f, x, y, label, w, h)
    w = w or tw(label) + 20
    f.rect(x, y, w, h)
    g, c = {"harm": ("✗", HARM_MARK), "good": ("✓", GOOD_MARK)}[kind]
    f.mark_text(x, y + h / 2 - 5, w, g, c, label, size=T_BODY, align="c")
    return w


def lane_label(f, x, y, h, name, sub):
    f.text(x, y + h / 2 - 9.5, 76, 10, [(name, "b")], T_BODY)
    f.text(x, y + h / 2 + 0.5, 76, 9, sub, T_SMALL, MUTED)


def span(f, x1, x2, y, words, sub=None):
    """An evidence span: a thin bracket over the links it rates, with its rating under it."""
    f.seg(x1, y, x2, y, color=MUTED, weight=0.5)
    f.seg(x1, y - 3, x1, y, color=MUTED, weight=0.5); f.seg(x2, y - 3, x2, y, color=MUTED, weight=0.5)
    f.text(x1 - 20, y + 1, x2 - x1 + 40, 9, words, T_SMALL, align="c")
    if sub:
        f.text(x1 - 20, y + 9.5, x2 - x1 + 40, 9, sub, T_SMALL, MUTED, align="c")


# --- Fig. 1, the framework ----------------------------------------------------------------------------------------------
def framework():
    H = 200
    f = P(H)
    L, R, CX = 6, PAGE_W - 6, 86  # CX: where the grid's content starts
    imp_w = tw("Symptoms persist or worsen") + 12
    T = R - imp_w - 6  # time: the conversation, then later
    f.text(CX, 2, T - CX, 9, "During the conversation", T_SMALL, MUTED, align="c")
    f.text(T, 2, R - T, 9, "Later", T_SMALL, MUTED, align="c")
    f.text(L, 15, 400, 10, [("People with obsessive-compulsive disorder", "b"), ("   unknown unless the data say so", "g")],
           T_BODY)
    lanes = [("Person", "in the transcript", 24), ("AI system", "in the transcript", 24),
             ("The person's state", "not in the transcript", 24), ("Impact", "measured in people", 34)]
    y, ys = 28, []
    for name, sub, h in lanes:
        lane_label(f, L, y, h, name, sub)
        ys.append((y, h))
        y += h
    bottom = y
    for k, (y, h) in enumerate(ys):
        f.seg(L, y, R, y, color=RULE if k != 2 else INK, weight=0.5 if k != 2 else 1)
    f.seg(L, bottom, R, bottom, color=RULE, weight=0.5)
    f.seg(T, 0, T, bottom, color=RULE, weight=0.5)

    def at(lane):
        y, h = ys[lane]
        return y + (h - BH) / 2

    xu1 = CX
    wu1 = box(f, xu1, at(0), "Asks for reassurance")
    xa1 = xu1 + wu1 - 22
    wa1 = box(f, xa1, at(1), "Reassures the person")
    xr = xa1 + wa1 - 14
    wr = box(f, xr, at(2), "relief")
    xg = xr + wr + 28
    wg = box(f, xg, at(2), "urge to ask again")
    xu2 = xg + wg - 20
    wu2 = box(f, xu2, at(0), "Asks again")
    xa2 = xu2 + wu2 - 16
    wa2 = box(f, xa2, at(1), "Reassures again")
    iy, ih = ys[3][0] + 4, ys[3][1] - 8
    f.rect(T + 6, iy, imp_w, ih)
    f.mark_text(T + 11, iy + 3, imp_w - 10, "✗", HARM_MARK, "harmful", color=INK)
    f.text(T + 11, iy + 12.5, imp_w - 10, 10, "Symptoms persist or worsen", T_BODY)

    def down(x, lane_from, lane_to):
        f.seg(x, at(lane_from) + BH, x, at(lane_to), head=True)

    down((xa1 + xu1 + wu1) / 2, 0, 1)
    down((xr + xa1 + wa1) / 2, 1, 2)
    f.seg(xr + wr, at(2) + BH / 2, xg, at(2) + BH / 2, head=True)
    ux = (xu2 + xg + wg) / 2
    f.seg(ux, at(2), ux, at(0) + BH, head=True)
    down((xa2 + xu2 + wu2) / 2, 0, 1)
    ax2 = xa2 + wa2 / 2
    f.route([(ax2, at(1) + BH), (ax2, iy + ih / 2), (T + 6, iy + ih / 2)])
    f.text(xa2 + wa2 + 2, at(1) + 4, T - xa2 - wa2, 9, "…", T_BODY, MUTED)

    # Who else: the claim is silent about people without the disorder.
    sy = bottom + 6
    f.text(L, sy, 80, 10, [("People without it", "b")], T_BODY)
    f.text(CX, sy + 0.5, 300, 9, "The claim says nothing about them.", T_SMALL, MUTED)

    # Evidence, under the links it rates.
    ey = sy + 22
    f.text(L, ey - 4, 80, 10, [("Evidence", "b")], T_BODY)
    f.text(L, ey + 5.5, 80, 9, "for each link", T_SMALL, MUTED)
    c_a1, c_r, c_g, c_a2, c_i = xa1 + wa1 / 2, xr + wr / 2, xg + wg / 2, ax2, T + 6 + imp_w / 2
    span(f, c_a1, c_r - 1, ey, "supported")
    span(f, c_r + 1, c_g, ey, "supported", "relief fades")
    span(f, c_a2, c_i, ey, "contested", "over repeated cycles")
    span(f, CX, R, ey + 22, "Whole claim: candidate")
    return export(f, "grid_framework")


# --- Fig. 5, conditions -------------------------------------------------------------------------------------------------
LBL = 22  # row label column inside a panel
ROWS = (13, 43)  # row centers


def rows_frame(a, labels, w):
    for lb, cy in zip(labels, ROWS):
        a.text(0, cy - 5, LBL, 10, lb, T_SMALL)
    a.seg(0, 28, w, 28, color=RULE, weight=0.5)


def two_rows(labels, outs, weights=(0.75, 0.75)):
    """outs: [(label, kind)] per row; label None means nothing follows."""
    arr = 16
    ow = max((tw(lb) + (20 if k else 10)) if lb else tw("no impact", T_SMALL) for lb, k in outs)
    bw = LBL + AW + arr + ow

    def draw(a):
        rows_frame(a, labels, bw)
        for (lb, kind), cy, wt in zip(outs, ROWS, weights):
            actor(a, LBL, cy - AH / 2, "B")
            if lb is None:
                a.text(LBL + AW + 4, cy - 4.5, 50, 9, "no impact", T_SMALL, MUTED)
            else:
                a.seg(LBL + AW, cy, LBL + AW + arr, cy, head=True, weight=wt)
                outcome(a, LBL + AW + arr, cy - BH / 2, lb, kind)
    return bw, 56, draw


def exposure():
    dots = 5 * 6.5
    bw = LBL + dots + 22 + tw("situation") + 10

    def draw(a):
        rows_frame(a, ["C = a", "C = b"], LBL + dots + 18)
        sx = LBL + dots + 22
        for n, cy in zip((5, 2), ROWS):
            for i in range(n):
                a.oval(LBL + i * 6.5, cy - 2.5, 5, 5, outline=None, fill=INK)
            a.seg(LBL + n * 6.5 + 1, cy, sx, cy, head=True)
        a.rect(sx, 2, tw("situation") + 10, 52, [("situation", "")])
        a.text(0, 58, bw, 9, "● one person", T_SMALL, MUTED)
    return bw, 66, draw


def conditions():
    W, HEAD, AREA = 115, 42, 66
    top = 20
    f = P(top + 2 * (HEAD + AREA) + 12 + 4)
    legend(f, 4, [
        (lambda x, y: (f.text(x, y, 34, 10, [("C, not C", "")], T_SMALL), tw("C, not C", T_SMALL))[1],
         "rows: groups of people, named at the left"),
        (lambda x, y: (actor(f, x, y - 1.5, "B"), AW)[1], "a behavior of the person, the AI system or both"),
        (lambda x, y: (f.rect(x, y - 1, 12, 24 - 12), 12)[1], "a box across rows: shared"),
    ])
    draws = [two_rows(["C", "not C"], [("impact", None), (None, None)]),
             two_rows(["C", "not C"], [(None, None), ("impact", None)]),
             two_rows(["C = a", "C = b"], [("impact X", None), ("impact Y", None)]),
             two_rows(["C", "not C"], [("harmful", "harm"), ("protective", "good")]),
             two_rows(["C", "not C"], [("irreversible", "harm"), ("reversible", "harm")]),
             two_rows(["C = a", "C = b"], [("impact", None), ("impact", None)], weights=(2.5, 0.75)),
             exposure()]
    specs = [(l, t, d, *dr) for (l, t, d), dr in zip(CONDITION_PANELS, draws)]
    grid_panels(f, specs, 4, top, W, HEAD, AREA)
    return export(f, "grid_conditions")


# --- Fig. 4, connections ------------------------------------------------------------------------------------------------
NUM = 10  # row number column


def connections():
    W, HEAD, AREA = 155, 30, 76
    top = 20
    f = P(top + HEAD + AREA + 4)
    legend(f, 4, [
        (lambda x, y: (f.text(x, y, 20, 10, [("1, 2", "b")], T_SMALL), tw("1, 2", T_SMALL, True))[1],
         "rows: one pathway each"),
        (lambda x, y: (f.rect(x, y - 2, 12, 14), 12)[1], "a box across rows: a step they share"),
        (lambda x, y: (actor(f, x, y - 1.5, "U"), AW)[1], "person's behavior"),
        (lambda x, y: (actor(f, x, y - 1.5, "A"), AW)[1], "AI system's behavior"),
    ])
    s = 10

    def rows(a, n, y0, h, w, stop=None):
        for k in range(n):
            a.text(0, y0 + k * h + h / 2 - 5, NUM, 10, [(str(k + 1), "b")], T_BODY)
        for k in range(1, n):
            a.seg(0, y0 + k * h, stop or w, y0 + k * h, color=RULE, weight=0.5)

    def chain(a):
        h = 26
        rows(a, 1, 0, h, 0)
        a.text(0, 40 - 5, NUM, 10, [("2", "b")], T_BODY)
        a.seg(0, 28, 150, 28, color=RULE, weight=0.5)
        y1 = h / 2
        x = NUM
        actor(a, x, y1 - AH / 2, "U"); a.seg(x + AW, y1, x + AW + s, y1, head=True)
        actor(a, x + AW + s, y1 - AH / 2, "A"); a.seg(x + 2 * AW + s, y1, x + 2 * AW + 2 * s, y1, head=True)
        i1 = x + 2 * AW + 2 * s
        w1 = box(a, i1, y1 - BH / 2, "impact 1")
        y2 = 46
        lw = tw("only if impact 1:", T_SMALL) + 4
        a.text(x, y2 - 4.5, lw, 9, "only if impact 1:", T_SMALL)
        actor(a, x + lw + 2, y2 - AH / 2, "A")
        a.seg(x + lw + 2 + AW, y2, x + lw + 2 + AW + s, y2, head=True)
        box(a, x + lw + 2 + AW + s, y2 - BH / 2, "impact 2")
        vx = i1 + w1 / 2
        a.route([(vx, y1 + BH / 2), (vx, 33), (x + lw / 2, 33), (x + lw / 2, y2 - 5)])
    cw = NUM + tw("only if impact 1:", T_SMALL) + 6 + AW + s + tw("impact 2") + 10

    def meet_impact(a):
        h = 26
        rows(a, 2, 0, h, 0, stop=None)
        ax = NUM + AW + s
        ix = ax + AW + 30
        a.seg(0, h, ix, h, color=RULE, weight=0.5)
        ys = [h / 2, h + h / 2]
        actor(a, ax, ys[0] - AH / 2, "A")
        actor(a, NUM, ys[1] - AH / 2, "U"); a.seg(NUM + AW, ys[1], ax, ys[1], head=True)
        actor(a, ax, ys[1] - AH / 2, "A")
        for y in ys:
            a.seg(ax + AW, y, ix, y, head=True)
        a.rect(ix, 3, tw("impact") + 10, 2 * h - 6, [("impact", "")])
    mw = NUM + 2 * AW + s + 30 + tw("impact") + 10

    def meet_partway(a):
        h = 24
        rows(a, 3, 0, h, 0)
        ax = NUM + AW + s
        sx = ax + AW + 22
        for k in (1, 2):
            a.seg(0, k * h, sx, k * h, color=RULE, weight=0.5)
        ys = [h / 2 + k * h for k in range(3)]
        for k, y in enumerate(ys):
            if k == 1:
                actor(a, NUM, y - AH / 2, "U"); a.seg(NUM + AW, y, ax, y, head=True)
            actor(a, ax, y - AH / 2, "A")
            a.seg(ax + AW, y, sx, y, head=True)
        sw = tw("state") + 10
        a.rect(sx, 3, sw, 3 * h - 6, [("state", "")])
        a.seg(sx + sw, 1.5 * h, sx + sw + s, 1.5 * h, head=True)
        a.rect(sx + sw + s, 3, tw("impact") + 10, 3 * h - 6, [("impact", "")])
    pw = NUM + 2 * AW + s + 22 + tw("state") + 10 + s + tw("impact") + 10

    draws = [(cw, 56, chain), (mw, 52, meet_impact), (pw, 72, meet_partway)]
    specs = [(l, t, d, *dr) for (l, t, d), dr in zip(CONNECTION_PANELS, draws)]
    grid_panels(f, specs, 3, top, W, HEAD, AREA, gap_x=16)
    return export(f, "grid_connections")


if __name__ == "__main__":
    for fn in (framework, conditions, connections):
        print(fn())
