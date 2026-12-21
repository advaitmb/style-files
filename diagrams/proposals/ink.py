"""Proposal 1, Ink. The kind of a thing is told by its shape and fill, and evidence by the line that draws a link.
No color: the figures print the same in black and white.

  person's behavior  white box          AI system's behavior  black box       either side  gray box
  state of the person  ellipse          impact on the person  double box
  in the transcript  gray band          a condition  [if C] written on the link it governs, or a bracket under a span
  supported  solid line    candidate  dashed line    contested  dotted line    the conversation goes on  gray arrow
  pathways  numbered 1, 2, 3
"""
from base import (AH, AW, BAND, BH, CONDITION_PANELS, CONNECTION_PANELS, INK, MUTED, PAGE_W, T_BODY, T_SMALL, WHITE,
                  framework_layout,
                  P, export, grid_panels, legend, tw)

GRAY = "aaaaaa"  # either side: between the person's white and the AI system's black
STYLE = {"supported": "solid", "candidate": "dash", "contested": "dot"}
IH = 17  # height of an impact box with one line


def person(f, x, y, label, h=BH):
    w = tw(label) + 10
    f.rect(x, y, w, h, [(label, "")], inset=(2, 0))
    return w


def ai(f, x, y, label, h=BH):
    w = tw(label) + 10
    f.rect(x, y, w, h, [(label, "")], fill=INK, color=WHITE, inset=(2, 0))
    return w


def actor(f, x, y, name):
    fill, color = {"U": (WHITE, INK), "A": (INK, WHITE), "B": (GRAY, INK)}[name]
    f.rect(x, y, AW, AH, [(name, "m")], fill=fill, color=color, inset=(1, 0))


def state(f, x, y, label, w=None, h=BH):
    w = w or tw(label) + 26
    f.oval(x, y, w, h, [(label, "")], inset=(0, 0))
    return w


def impact(f, x, y, label, w=None, h=IH, mark=None):
    """Double outline. mark: '✗' or '✓' before the label, in ink."""
    w = w or tw(label) + (22 if mark else 12)
    f.rect(x, y, w, h)
    f.rect(x + 2, y + 2, w - 4, h - 4, weight=0.5, fill=None)
    if mark:
        f.mark_text(x + 2, y + h / 2 - 5, w - 4, mark, INK, label, size=T_BODY, align="c", h=10)
    else:
        f.text(x + 2, y + h / 2 - 5, w - 4, 10, label, T_BODY, align="c")
    return w


def link(f, pts, ev="supported", weight=1):
    f.route(pts, style=STYLE[ev], weight=weight)


def goes_on(f, pts):
    f.route(pts, color=MUTED)


def guard(f, cx, y, words):
    s = "[" + words + "]"
    w = tw(s, T_SMALL) + 4
    f.text(cx - w / 2, y, w, 9, s, T_SMALL, align="c")


def gw(words):
    return tw("[" + words + "]", T_SMALL)


# --- Fig. 1, the framework ----------------------------------------------------------------------------------------------
def framework():
    f = P(156)
    L, R = 6, PAGE_W - 6
    legend(f, 3, [
        (lambda x, y: (f.rect(x, y, 16, 10), 16)[1], "person's behavior"),
        (lambda x, y: (f.rect(x, y, 16, 10, fill=INK), 16)[1], "AI system's behavior"),
        (lambda x, y: (f.oval(x, y, 18, 10), 18)[1], "state of the person"),
        (lambda x, y: (f.rect(x, y, 16, 10), f.rect(x + 1.5, y + 1.5, 13, 7, weight=0.5, fill=None), 16)[2],
         "impact on the person"),
        (lambda x, y: (f.rect(x, y, 16, 10, fill=BAND, outline=None), 16)[1], "in the transcript"),
    ])
    legend(f, 16, [
        (lambda x, y: (f.seg(x, y + 5, x + 18, y + 5, weight=1), 18)[1], "supported"),
        (lambda x, y: (f.seg(x, y + 5, x + 18, y + 5, weight=1, style="dash"), 18)[1], "candidate"),
        (lambda x, y: (f.seg(x, y + 5, x + 18, y + 5, weight=1, style="dot"), 18)[1], "contested"),
        (lambda x, y: (f.seg(x, y + 5, x + 18, y + 5, color=MUTED, head=True), 18)[1], "the conversation goes on"),
        (lambda x, y: (f.text(x, y, 24, 10, "[ … ]", T_SMALL), tw("[ … ]", T_SMALL))[1],
         "holds only for the people named"),
    ])
    G = framework_layout()
    top = 34
    f.rect(L, top, R - L, 36, fill=BAND, outline=None)
    f.text(L + 5, top + 3, 100, 10, [("Transcript", "b")], T_BODY)
    by = top + 14
    ux, ax = G["ux"], G["ax"]
    uw = person(f, ux, by, "Asks for reassurance")
    goes_on(f, [(ux + uw, by + BH / 2), (ax, by + BH / 2)])
    aw = ai(f, ax, by, "Reassures the person")
    f.text(L + 5, top + 41, 120, 10, [("Not in the transcript", "b")], T_BODY)

    sy = top + 58
    cy = sy + BH / 2
    rx, rw, gx, gw_, ix, iw = G["rx"], G["rw"], G["gx"], G["gw"], G["ix"], G["iw"]
    state(f, rx, sy, "relief", w=rw)
    link(f, [(ax + aw / 2, by + BH), (ax + aw / 2, sy)], "supported")
    state(f, gx, sy, "urge to ask again", w=gw_)
    link(f, [(rx + rw, cy), (gx, cy)], "supported")
    f.text(rx + rw, cy - 10.5, gx - rx - rw, 9, "relief fades", T_SMALL, MUTED, align="c")

    ih = 40
    iy = cy - ih / 2
    f.rect(ix, iy, iw, ih)
    f.rect(ix + 2, iy + 2, iw - 4, ih - 4, weight=0.5, fill=None)
    f.mark_text(ix + 6, iy + 5, iw - 10, "✗", INK, "harmful, later", color=MUTED)
    f.words(ix + 6, iy + 15, iw - 12, "Symptoms persist or worsen", T_BODY)
    f.text(ix, iy + ih + 2, iw, 9, "measured in people", T_SMALL, MUTED, align="c")
    link(f, [(gx + gw_, cy), (ix, cy)], "contested")
    f.text(gx + gw_, cy - 10.5, ix - gx - gw_, 9, "over repeated cycles", T_SMALL, MUTED, align="c")
    f.text(ix - 168, top + 41, 160, 10, [("Whole claim: ", ""), ("candidate", "b")], T_SMALL, align="r")

    # The urge leads back to another request: the exchange repeats.
    ly = sy + BH + 13
    ucx = ux + uw / 2
    goes_on(f, [(gx + gw_ / 2, sy + BH), (gx + gw_ / 2, ly), (ucx, ly), (ucx, by + BH)])
    f.text(ucx, ly + 1, gx + gw_ / 2 - ucx, 9, "asks again: the exchange repeats", T_SMALL, MUTED, align="c")

    # The condition covers the pathway and its impact.
    bx0, bx1, byb = ux - 10, R, ly + 20
    f.seg(bx0, byb, bx1, byb); f.seg(bx0, byb, bx0, byb - 4); f.seg(bx1, byb, bx1, byb - 4)
    f.text(bx0, byb + 2, bx1 - bx0, 10,
           [("[only for people with obsessive-compulsive disorder]", ""), ("   unknown unless the data say so", "g")],
           T_SMALL, align="c")
    return export(f, "ink_framework")


# --- Fig. 5, conditions -------------------------------------------------------------------------------------------------
def single(words):
    w = gw(words) + 10
    bw = AW + w + tw("impact") + 12

    def draw(a):
        cy = 14
        actor(a, 0, cy - AH / 2, "B")
        a.seg(AW, cy, AW + w, cy, head=True, weight=1)
        guard(a, AW + w / 2, cy - 12, words)
        impact(a, AW + w, cy - IH / 2, "impact")
    return bw, 14 + IH / 2, draw


def branch(rows, weights=(1, 1)):
    """rows: [(guard words, label, mark)] for the upper and lower branch."""
    j = AW + 6
    w = max(gw(g) for g, _, _ in rows) + 10
    outs = [tw(lb) + (22 if mk else 12) for _, lb, mk in rows]
    bw = j + w + max(outs)
    top, bot = 12, 46

    def draw(a):
        mid = (top + bot) / 2
        actor(a, 0, mid - AH / 2, "B")
        a.seg(AW, mid, j, mid, weight=1); a.seg(j, top, j, bot, weight=1)
        for (g, lb, mk), y, wt in zip(rows, (top, bot), weights):
            a.seg(j, y, j + w, y, head=True, weight=wt)
            guard(a, j + w / 2, y - 11.5, g)
            impact(a, j + w, y - IH / 2, lb, mark=mk)
    return bw, bot + IH / 2, draw


def exposure():
    gl = max(gw("C = a"), gw("C = b")) + 4
    tx = gl + 5 * 6.5 + 20
    bw = tx + tw("situation", bold=True) + 2
    rows = [("C = a", 5, 6), ("C = b", 2, 40)]

    def draw(a):
        mid = 23
        for words, n, y in rows:
            guard(a, gl / 2 - 1, y - 4.5, words)
            for i in range(n):
                a.oval(gl + i * 6.5, y - 2.5, 5, 5, outline=None, fill=INK)
            a.seg(gl + n * 6.5 + 1, y, tx - 3, mid + (y - mid) * 0.25, head=True)
        a.text(tx, mid - 5, 60, 10, [("situation", "b")], T_BODY)
        a.text(0, 50, bw, 9, "● one person", T_SMALL, MUTED)
    return bw, 58, draw


def conditions():
    W, HEAD, AREA = 115, 42, 62
    top = 20
    f = P(top + 2 * (HEAD + AREA) + 12 + 4)
    legend(f, 4, [
        (lambda x, y: (actor(f, x, y - 1.5, "B"), AW)[1], "a behavior of the person, the AI system or both"),
        (lambda x, y: (impact(f, x, y - 2.5, "", w=18, h=14), 18)[1], "an impact"),
        (lambda x, y: (f.text(x, y, 30, 10, "[if C]", T_SMALL), tw("[if C]", T_SMALL))[1],
         "the arrow holds only when C is true"),
    ])
    draws = [single("only if C"), single("unless C"),
             branch([("if C = a", "impact X", None), ("if C = b", "impact Y", None)]),
             branch([("if C", "harmful", "✗"), ("if not C", "protective", "✓")]),
             branch([("if C", "irreversible", "✗"), ("if not C", "reversible", "✗")]),
             branch([("if C = a", "impact", None), ("if C = b", "impact", None)], weights=(2.5, 0.75)),
             exposure()]
    specs = [(l, t, d, *dr) for (l, t, d), dr in zip(CONDITION_PANELS, draws)]
    grid_panels(f, specs, 4, top, W, HEAD, AREA)
    return export(f, "ink_conditions")


# --- Fig. 4, connections ------------------------------------------------------------------------------------------------
def number(a, y, n):
    a.text(0, y - 5, 8, 10, [(str(n), "b")], T_BODY)


def connections():
    W, HEAD, AREA = 155, 30, 70
    top = 20
    f = P(top + HEAD + AREA + 4)
    legend(f, 4, [
        (lambda x, y: (actor(f, x, y - 1.5, "U"), AW)[1], "person's behavior"),
        (lambda x, y: (actor(f, x, y - 1.5, "A"), AW)[1], "AI system's behavior"),
        (lambda x, y: (state(f, x, y - 1.5, "", w=20, h=13), 20)[1], "state of the person"),
        (lambda x, y: (impact(f, x, y - 2.5, "", w=18, h=14), 18)[1], "impact"),
        (lambda x, y: (f.text(x, y, 20, 10, [("1 2", "b")], T_BODY), tw("1 2", bold=True))[1], "one pathway each"),
    ])
    s = 10  # gap for an arrow between two boxes
    x0 = 10  # first box, after the pathway's number

    def chain(a):
        y1, y2 = 8, 56
        number(a, y1, 1)
        actor(a, x0, y1 - AH / 2, "U"); a.seg(x0 + AW, y1, x0 + AW + s, y1, head=True)
        actor(a, x0 + AW + s, y1 - AH / 2, "A"); a.seg(x0 + 2 * AW + s, y1, x0 + 2 * AW + 2 * s, y1, head=True)
        i1 = x0 + 2 * AW + 2 * s
        w1 = impact(a, i1, y1 - IH / 2, "impact 1")
        number(a, y2, 2)
        actor(a, x0, y2 - AH / 2, "A")
        w = gw("only if impact 1") + 8
        a.seg(x0 + AW, y2, x0 + AW + w, y2, head=True)
        guard(a, x0 + AW + w / 2, y2 - 11.5, "only if impact 1")
        impact(a, x0 + AW + w, y2 - IH / 2, "impact 2")
        vx = i1 + 12
        a.seg(vx, y1 + IH / 2, vx, y2 - 12, head=True)
        a.text(vx + 4, (y1 + y2) / 2 - 6, 70, 9, "becomes the condition", T_SMALL, MUTED)
    cw = 10 + AW + gw("only if impact 1") + 8 + tw("impact 2") + 12

    def meet_impact(a):
        y1, y2 = 8, 44
        mid = (y1 + y2) / 2
        number(a, y1, 1); number(a, y2, 2)
        ax = x0 + AW + s
        actor(a, ax, y1 - AH / 2, "A")
        actor(a, x0, y2 - AH / 2, "U"); a.seg(x0 + AW, y2, ax, y2, head=True); actor(a, ax, y2 - AH / 2, "A")
        ix = ax + AW + 34
        a.seg(ax + AW, y1, ix, mid - 3, head=True)
        a.seg(ax + AW, y2, ix, mid + 3, head=True)
        impact(a, ix, mid - IH / 2, "impact")
    mw = x0 + 2 * AW + s + 34 + tw("impact") + 12

    def meet_partway(a):
        ys = [6, 30, 54]
        mid = ys[1]
        ax = x0 + AW + s
        for k, y in enumerate(ys):
            number(a, y, k + 1)
            if k == 1:
                actor(a, x0, y - AH / 2, "U"); a.seg(x0 + AW, y, ax, y, head=True)
            actor(a, ax, y - AH / 2, "A")
        sx = ax + AW + 30
        sw = state(a, sx, mid - BH / 2, "state")
        for y in ys:
            a.seg(ax + AW, y, sx + (1.5 if y != mid else 0), mid + (y - mid) * 0.22, head=True)
        a.seg(sx + sw, mid, sx + sw + s, mid, head=True)
        impact(a, sx + sw + s, mid - IH / 2, "impact")
    pw = x0 + 2 * AW + s + 30 + tw("state") + 26 + s + tw("impact") + 12

    draws = [(cw, 56 + IH / 2, chain), (mw, 44 + IH / 2, meet_impact), (pw, 54 + AH / 2 + 2, meet_partway)]
    specs = [(l, t, d, *dr) for (l, t, d), dr in zip(CONNECTION_PANELS, draws)]
    grid_panels(f, specs, 3, top, W, HEAD, AREA, gap_x=16)
    return export(f, "ink_connections")


if __name__ == "__main__":
    for fn in (framework, conditions, connections):
        print(fn())
