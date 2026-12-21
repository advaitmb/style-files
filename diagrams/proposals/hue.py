"""Proposal 2, Color roles. Each kind of thing has a hue, used as a fill, and every figure carries its key.
Fills differ in lightness as well as hue, so they stay apart in grayscale, and every colored thing also has a word
or a mark.

  person's behavior  orange      AI system's behavior  blue      either side  half orange, half blue
  state of the person  pale orange ellipse (it belongs to the person)
  impact  harmful red with ✗, beneficial or protective teal with ✓, direction not stated white
  condition  purple box with a purple arrow onto what it acts on (a bar end: it blocks); purple wash over a span
  evidence  ● supported   ◐ candidate   ○ contested, in brown, next to the link
  in the transcript  a gray frame        steps of one pathway only  a gray wash
"""
from pptx.dml.color import RGBColor
from base import (AH, AW, BH, CONDITION_PANELS, CONNECTION_PANELS, GLYPH_FONT, INK, MUTED, PAGE_W, T_BODY, T_SMALL, P,
                  export, framework_layout,
                  grid_panels, legend, tw)

PERSON, AI, STATE = "fce3ca", "a7bcd3", "fef1e5"
HARM, GOOD = "f8d5d6", "d6e9e8"
HARM_MARK, GOOD_MARK = "b8322f", "2f7f79"  # 3:1 or more on their own fills and on white
COND, COND_FILL, COND_WASH = "b07aa1", "ebdee8", "f7f0f5"
EVID = "9c755f"
WASH = "ededeb"
BALL = {"supported": "●", "candidate": "◐", "contested": "○"}
IH = 17


def person(f, x, y, label, h=BH):
    w = tw(label) + 10
    f.rect(x, y, w, h, [(label, "")], fill=PERSON, inset=(2, 0))
    return w


def ai(f, x, y, label, h=BH):
    w = tw(label) + 10
    f.rect(x, y, w, h, [(label, "")], fill=AI, inset=(2, 0))
    return w


def actor(f, x, y, name):
    if name == "B":
        f.rect(x, y, AW / 2, AH, fill=PERSON, outline=None)
        f.rect(x + AW / 2, y, AW / 2, AH, fill=AI, outline=None)
        f.rect(x, y, AW, AH, [(name, "m")], fill=None, inset=(1, 0))
    else:
        f.rect(x, y, AW, AH, [(name, "m")], fill=PERSON if name == "U" else AI, inset=(1, 0))


def state(f, x, y, label, w=None, h=BH):
    w = w or tw(label) + 26
    f.oval(x, y, w, h, [(label, "")], fill=STATE, inset=(0, 0))
    return w


def impact(f, x, y, label, w=None, h=IH, kind=None):
    """kind: 'harm', 'good' or None (direction not stated)."""
    fill, mark, mc = {"harm": (HARM, "✗", HARM_MARK), "good": (GOOD, "✓", GOOD_MARK), None: ("ffffff", None, None)}[kind]
    w = w or tw(label) + (20 if mark else 10)
    f.rect(x, y, w, h, fill=fill)
    if mark:
        f.mark_text(x, y + h / 2 - 5, w, mark, mc, label, size=T_BODY, align="c", h=10)
    else:
        f.text(x, y + h / 2 - 5, w, 10, label, T_BODY, align="c")
    return w


def cond(f, x, y, label="C"):
    w = max(AW, tw(label) + 8)
    f.rect(x, y, w, AH, [(label, "")], fill=COND_FILL, outline=COND, weight=1, inset=(1, 0))
    return w


def acts(f, x1, y1, x2, y2, blocks=False):
    """A condition acting on a link or a thing: a purple arrow, or a purple bar end if it blocks."""
    if blocks:
        f.bar_end(x1, y1, x2, y2, color=COND, weight=1)
    else:
        f.seg(x1, y1, x2, y2, color=COND, weight=1, head=True)


def ball(f, x, y, ev, words=None, color=INK):
    """The evidence mark, then optional words, starting at (x, y)."""
    f.glyph(x + 3.5, y + 4.5, BALL[ev], color=EVID, size=7.5)
    if words:
        f.text(x + 9, y, tw(words, T_SMALL) + 4, 9, words, T_SMALL, color)


def goes_on(f, pts):
    f.route(pts, color=MUTED)


# --- Fig. 1, the framework ----------------------------------------------------------------------------------------------
def framework():
    H = 170
    f = P(H)
    L, R = 6, PAGE_W - 6
    legend(f, 3, [
        (lambda x, y: (f.rect(x, y, 16, 10, fill=PERSON), 16)[1], "person's behavior"),
        (lambda x, y: (f.rect(x, y, 16, 10, fill=AI), 16)[1], "AI system's behavior"),
        (lambda x, y: (f.oval(x, y, 18, 10, fill=STATE), 18)[1], "state of the person"),
        (lambda x, y: (f.rect(x, y, 16, 10, fill=HARM), f.glyph(x + 8, y + 5, "✗", HARM_MARK, 7), 16)[2],
         "harmful impact"),
        (lambda x, y: (f.rect(x, y, 16, 10, fill=GOOD), f.glyph(x + 8, y + 5, "✓", GOOD_MARK, 7), 16)[2],
         "beneficial impact"),
    ])
    legend(f, 16, [
        (lambda x, y: (f.rect(x, y, 16, 10, fill=COND_WASH, outline=COND), 16)[1], "a condition over everything in it"),
        (lambda x, y: (f.glyph(x + 4, y + 5, "●", EVID, 7.5), 8)[1], "supported"),
        (lambda x, y: (f.glyph(x + 4, y + 5, "◐", EVID, 7.5), 8)[1], "candidate"),
        (lambda x, y: (f.glyph(x + 4, y + 5, "○", EVID, 7.5), 8)[1], "contested"),
        (lambda x, y: (f.seg(x, y + 5, x + 18, y + 5, color=MUTED, head=True), 18)[1], "the conversation goes on"),
    ])
    G = framework_layout()
    top = 34
    f.rect(L, top, R - L, 36, fill=None, outline=MUTED, weight=0.5)
    f.text(L + 5, top + 3, 100, 10, [("Transcript", "b")], T_BODY)
    by = top + 14
    ux, ax = G["ux"], G["ax"]
    uw = person(f, ux, by, "Asks for reassurance")
    goes_on(f, [(ux + uw, by + BH / 2), (ax, by + BH / 2)])
    aw = ai(f, ax, by, "Reassures the person")

    # The condition: a purple wash over the pathway and its impact, outside the transcript.
    ry0 = top + 42
    rx0 = ux - 14
    f.rect(rx0, ry0, R - rx0, H - 4 - ry0, fill=COND_WASH, outline=COND, weight=0.75)
    f.text(L + 5, top + 41, 60, 20, [("Not in the\ntranscript", "b")], T_BODY)

    sy = ry0 + 20
    cy = sy + BH / 2
    rx, rw, gx, gw_, ix, iw = G["rx"], G["rw"], G["gx"], G["gw"], G["ix"], G["iw"]
    iw -= 6
    state(f, rx, sy, "relief", w=rw)
    f.seg(ax + aw / 2, by + BH, ax + aw / 2, sy, head=True)
    ball(f, ax + aw / 2 + 3, (by + BH + sy) / 2 - 4.5, "supported")
    state(f, gx, sy, "urge to ask again", w=gw_)
    f.seg(rx + rw, cy, gx, cy, head=True)
    ball(f, rx + rw + 2, cy - 11, "supported", "relief fades", MUTED)

    ih = 40
    iy = cy - ih / 2
    f.rect(ix, iy, iw, ih, fill=HARM)
    f.mark_text(ix + 5, iy + 4, iw - 8, "✗", HARM_MARK, "harmful, later", color=INK)
    f.words(ix + 5, iy + 14, iw - 10, "Symptoms persist or worsen", T_BODY)
    f.text(ix, iy + ih + 2, iw, 9, "measured in people", T_SMALL, MUTED, align="c")
    f.seg(gx + gw_, cy, ix, cy, head=True)
    ball(f, gx + gw_ + 2, cy - 11, "contested", "over repeated cycles", MUTED)

    ly = sy + BH + 13
    ucx = ux + uw / 2
    goes_on(f, [(gx + gw_ / 2, sy + BH), (gx + gw_ / 2, ly), (ucx, ly), (ucx, by + BH)])
    f.text(ucx, ly + 1, gx + gw_ / 2 - ucx, 9, "asks again: the exchange repeats", T_SMALL, MUTED, align="c")

    f.text(rx0 + 5, H - 16, 330, 10, [("Only for people with obsessive-compulsive disorder", "b"),
                                       ("   unknown unless the data say so", "g")], T_SMALL)
    tb = f.text(R - 170, H - 16, 165, 10, [("Whole claim: ", ""), ("◐", ""), (" candidate", "")], T_SMALL, align="r")
    r = tb.text_frame.paragraphs[0].runs[1].font
    r.name = GLYPH_FONT; r.color.rgb = RGBColor.from_string(EVID)
    return export(f, "color_framework")


# --- Fig. 5, conditions -------------------------------------------------------------------------------------------------
def single(blocks):
    span = 40
    bw = AW + span + tw("impact") + 10

    def draw(a):
        cy = 28
        actor(a, 0, cy - AH / 2, "B")
        a.seg(AW, cy, AW + span, cy, head=True)
        cx = AW + span / 2 - 2
        cond(a, cx - AW / 2, 0)
        acts(a, cx, AH, cx, cy - (3 if blocks else 0.5), blocks=blocks)
        impact(a, AW + span, cy - IH / 2, "impact")
    return bw, 28 + IH / 2, draw


def branch(outs, labels, weights=(0.75, 0.75)):
    """Two branches from B; one C between them acts on each, with the value written by its arrow."""
    j, span = AW + 6, 46
    bw = j + span + max(tw(lb) + (20 if k else 10) for lb, k in outs)
    top, bot = 9, 51

    def draw(a):
        mid = (top + bot) / 2
        actor(a, 0, mid - AH / 2, "B")
        a.seg(AW, mid, j, mid, weight=weights[0] if weights[0] == weights[1] else 0.75)
        a.seg(j, top, j, bot)
        cx = j + span / 2 - 2
        for (lb, kind), y, wt in zip(outs, (top, bot), weights):
            a.seg(j, y, j + span, y, head=True, weight=wt)
            impact(a, j + span, y - IH / 2, lb, kind=kind)
        cond(a, cx - AW / 2, mid - AH / 2)
        acts(a, cx, mid - AH / 2, cx, top + 1 + weights[0] / 2)
        acts(a, cx, mid + AH / 2, cx, bot - 1 - weights[1] / 2)
        a.text(cx + 3, (top + mid - AH / 2) / 2 - 4.5, 30, 9, labels[0], T_SMALL)
        a.text(cx + 3, (bot + mid + AH / 2) / 2 - 4.5, 30, 9, labels[1], T_SMALL)
    return bw, bot + IH / 2, draw


def reversibility():
    span = 30
    iw = tw("harm") + 20
    bw = AW + span + iw + 4

    def draw(a):
        cy = 36
        actor(a, 0, cy - AH / 2, "B")
        a.seg(AW, cy, AW + span, cy, head=True)
        impact(a, AW + span, cy - IH / 2, "harm", kind="harm")
        cx = AW + span + iw / 2
        cond(a, cx - AW / 2, 0)
        acts(a, cx, AH, cx, cy - IH / 2)
        a.text(cx - 74, AH + 1, 70, 9, "cannot be undone", T_SMALL, align="r")
    return bw, 36 + IH / 2, draw


def dot(a, x, y, fill):
    """One person: filled purple if C = a, hollow gray if C = b."""
    if fill:
        a.oval(x, y, 5, 5, outline=None, fill=fill)
    else:
        a.oval(x + 0.4, y + 0.4, 4.2, 4.2, outline=MUTED, weight=0.75, fill="ffffff")


def exposure():
    from base import BAND  # noqa: F401
    people = [COND] * 4 + [None] * 4  # C = a: filled purple; C = b: hollow gray
    inside = [COND] * 3 + [None]
    sx = 4 * 7 + 26
    bw = sx + 34 + 2

    def draw(a):
        for i, c in enumerate(people):
            dot(a, (i % 4) * 7, 10 + (i // 4) * 7, c)
        a.seg(4 * 7 + 2, 17.5, sx - 2, 17.5, head=True)
        a.rect(sx, 4, 34, 27, fill=None, outline=INK)
        a.text(sx, 5, 34, 9, "situation", T_SMALL, align="c")
        for i, c in enumerate(inside):
            dot(a, sx + 5 + i * 7, 18, c)
        dot(a, 0, 40.5, COND); a.text(7, 38, 30, 9, "C = a", T_SMALL)
        dot(a, 36, 40.5, None); a.text(43, 38, 30, 9, "C = b", T_SMALL)
        a.text(0, 48, bw + 10, 9, "each dot is one person", T_SMALL, MUTED)
    return bw, 57, draw


def conditions():
    W, HEAD, AREA = 115, 42, 64
    top = 20
    f = P(top + 2 * (HEAD + AREA) + 12 + 4)
    legend(f, 4, [
        (lambda x, y: (actor(f, x, y - 1.5, "B"), AW)[1], "a behavior of the person, the AI system or both"),
        (lambda x, y: (cond(f, x, y - 1.5, "C"), AW)[1], "a condition"),
        (lambda x, y: (f.seg(x, y + 5, x + 16, y + 5, color=COND, weight=1, head=True), 16)[1], "acts on"),
        (lambda x, y: (f.bar_end(x, y + 5, x + 16, y + 5, color=COND, weight=1), 16)[1], "blocks"),
        (lambda x, y: (impact(f, x, y - 2, "", w=16, h=13), 16)[1], "an impact"),
    ])
    draws = [single(False), single(True),
             branch([("impact X", None), ("impact Y", None)], ["= a", "= b"]),
             branch([("harmful", "harm"), ("protective", "good")], ["true", "false"]),
             reversibility(),
             branch([("impact", None), ("impact", None)], ["= a", "= b"], weights=(2.5, 0.75)),
             exposure()]
    specs = [(l, t, d, *dr) for (l, t, d), dr in zip(CONDITION_PANELS, draws)]
    grid_panels(f, specs, 4, top, W, HEAD, AREA)
    return export(f, "color_conditions")


# --- Fig. 4, connections ------------------------------------------------------------------------------------------------
def band(a, x, y, w, h):
    a.rect(x, y, w, h, fill=WASH, outline=None)


def connections():
    W, HEAD, AREA = 155, 30, 76
    top = 20
    f = P(top + HEAD + AREA + 4)
    legend(f, 4, [
        (lambda x, y: (actor(f, x, y - 1.5, "U"), AW)[1], "person's behavior"),
        (lambda x, y: (actor(f, x, y - 1.5, "A"), AW)[1], "AI system's behavior"),
        (lambda x, y: (state(f, x, y - 1.5, "", w=20, h=13), 20)[1], "state of the person"),
        (lambda x, y: (impact(f, x, y - 2, "", w=16, h=13), 16)[1], "impact"),
        (lambda x, y: (cond(f, x, y - 1.5, "C"), AW)[1], "condition"),
        (lambda x, y: (f.rect(x, y - 1, 18, 12, fill=WASH, outline=None), 18)[1], "steps of one pathway only"),
    ])
    s, p = 10, 4

    def chain(a):
        y1, y2 = 10, 62
        band(a, 0, y1 - 10, 2 * p + 2 * AW + 2 * s + tw("impact 1") + 10, 20)
        actor(a, p, y1 - AH / 2, "U"); a.seg(p + AW, y1, p + AW + s, y1, head=True)
        actor(a, p + AW + s, y1 - AH / 2, "A"); a.seg(p + 2 * AW + s, y1, p + 2 * AW + 2 * s, y1, head=True)
        i1 = p + 2 * AW + 2 * s
        w1 = impact(a, i1, y1 - IH / 2, "impact 1")
        span = 34
        band(a, 0, y2 - 30, 2 * p + AW + span + tw("impact 2") + 10, 40)
        actor(a, p, y2 - AH / 2, "A")
        a.seg(p + AW, y2, p + AW + span, y2, head=True)
        impact(a, p + AW + span, y2 - IH / 2, "impact 2")
        cx = p + AW + span / 2 - 2
        cond(a, cx - AW / 2, y2 - 26)
        acts(a, cx, y2 - 26 + AH, cx, y2 - 0.5)
        vx = i1 + w1 / 2
        a.route([(vx, y1 + IH / 2), (vx, y2 - 26 + AH / 2), (cx + AW / 2, y2 - 26 + AH / 2)], head=True)
        a.text(vx + 4, y1 + IH / 2 + 4, 60, 9, "becomes C", T_SMALL, MUTED)
    cw = 2 * p + 2 * AW + 2 * s + tw("impact 1") + 10 + 50

    def meet_impact(a):
        y1, y2 = 10, 50
        mid = (y1 + y2) / 2
        ax = p + AW + s
        band(a, ax - p, y1 - 10, AW + 2 * p, 20)
        band(a, 0, y2 - 10, 2 * p + 2 * AW + s, 20)
        actor(a, ax, y1 - AH / 2, "A")
        actor(a, p, y2 - AH / 2, "U"); a.seg(p + AW, y2, ax, y2, head=True); actor(a, ax, y2 - AH / 2, "A")
        ix = ax + AW + p + 34
        a.seg(ax + AW + p, y1, ix, mid - 3, head=True)
        a.seg(ax + AW + p, y2, ix, mid + 3, head=True)
        impact(a, ix, mid - IH / 2, "impact")
    mw = 2 * p + 2 * AW + s + 34 + tw("impact") + 10

    def meet_partway(a):
        ys = [10, 36, 62]
        mid = ys[1]
        ax = p + AW + s
        for k, y in enumerate(ys):
            if k == 1:
                band(a, 0, y - 10, 2 * p + 2 * AW + s, 20)
                actor(a, p, y - AH / 2, "U"); a.seg(p + AW, y, ax, y, head=True)
            else:
                band(a, ax - p, y - 10, AW + 2 * p, 20)
            actor(a, ax, y - AH / 2, "A")
        sx = ax + AW + p + 26
        for y in ys:
            a.seg(ax + AW + p, y, sx + (1.5 if y != mid else 0), mid + (y - mid) * 0.22, head=True)
        sw = state(a, sx, mid - BH / 2, "state")
        a.seg(sx + sw, mid, sx + sw + s, mid, head=True)
        impact(a, sx + sw + s, mid - IH / 2, "impact")
        a.text(sx - 2, mid - BH / 2 - 11, sw + s + tw("impact") + 14, 9, "shared steps", T_SMALL, MUTED, align="c")
    pw = 2 * p + 2 * AW + s + 26 + tw("state") + 26 + s + tw("impact") + 10

    draws = [(cw, 72, chain), (mw, 60, meet_impact), (pw, 72, meet_partway)]
    specs = [(l, t, d, *dr) for (l, t, d), dr in zip(CONNECTION_PANELS, draws)]
    grid_panels(f, specs, 3, top, W, HEAD, AREA, gap_x=16)
    return export(f, "color_connections")


if __name__ == "__main__":
    for fn in (framework, conditions, connections):
        print(fn())
