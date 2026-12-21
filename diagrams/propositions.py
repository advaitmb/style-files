"""Fig. 2 (fig:propositions): the framework's six propositions. Saves propositions.pptx, .pdf and .svg."""
from acm import AH, AW, MUTED, OH, T_SMALL, BAND, Fig, export, panels, tw

W, HEAD, AREA = 155, 40, 78


def agreement(a):
    lx, bw_ = 60, 90
    for k, (q, share) in enumerate([("Did it occur?", 0.84), ("Was it harmful?", 0.45)]):
        y = k * 18
        a.text(0, y - 1, lx, 10, q, 7.5, valign="m")
        a.rect(lx, y, bw_, 8, outline=MUTED, weight=0.5)
        a.rect(lx, y, bw_ * share, 8, outline=MUTED, weight=0.5, fill=MUTED)
    a.text(lx, 30, bw_, 9, "low", T_SMALL, MUTED)
    a.text(lx, 30, bw_, 9, "high", T_SMALL, MUTED, align="r")
    a.text(lx, 41, bw_, 9, "Agreement between raters", T_SMALL, MUTED, align="c")


def many_routes(a):
    rows, bus = [10, 36, 62], 84
    for k, y in enumerate(rows):
        cy = y + AH / 2
        if k == 1:
            a.actor(0, y, "U"); a.line(AW, cy, 22, cy)
        a.actor(22, y, "A")
        a.line(22 + AW, cy, bus, cy)
        a.text(44, y - 9, 40, 8, f"pathway {k + 1}", T_SMALL, MUTED)
    a.line(bus, rows[0] + AH / 2, bus, rows[2] + AH / 2)
    a.line(bus, rows[1] + AH / 2, 94, rows[1] + AH / 2, arrow=True)
    a.box(94, rows[1] + AH / 2 - OH / 2, "one impact")


def delayed(a):
    pad, y = 6, 6
    hw = tw("later harm") + 18
    hx = 82
    a.rect(hx - pad, 0, hw + 2 * pad, pad + OH + 3 + 9 + pad, outline=None, fill=BAND)
    cy = y + OH / 2
    a.actor(0, cy - AH / 2, "A")
    a.line(AW, cy, 24, cy, arrow=True)
    a.marked(24, y, "benefit", "good", w=44)
    a.line(68, cy, hx, cy, arrow=True)
    a.marked(hx, y, "later harm", "harm", w=hw)
    a.text(0, y + OH + 3, 68, 9, "now", T_SMALL, MUTED, align="c")
    a.text(hx, y + OH + 3, hw, 9, "later", T_SMALL, MUTED, align="c")


def conjunction(a):
    x0 = 20
    a.actor(x0, 0, "U")
    a.actor(x0, 28, "A")
    j, top, bot = x0 + 40, AH / 2, 28 + AH / 2
    a.line(x0 + AW, top, j, top); a.line(x0 + AW, bot, j, bot); a.line(j, top, j, bot)
    mid = (top + bot) / 2
    a.text(j + 3, mid - 10, 8, 9, [("+", "b")], 8)
    a.line(j, mid, j + 24, mid, arrow=True)
    a.box(j + 24, mid - OH / 2, "impact")
    a.text(0, 50, 150, 9, "Neither behavior alone is expected to produce it.", T_SMALL, MUTED, align="c")


def accumulation(a):
    fw, fh = 86, 46
    a.frame(0, 0, fw, fh, "Pattern across turns")
    for k in range(3):
        cx = 17 + k * 26
        a.actor(cx - AW / 2, 14, "A")
        a.text(cx - 14, 30, 28, 9, f"turn {k + 1}" + (" …" if k == 2 else ""), T_SMALL, MUTED, align="c")
    a.line(fw, 20.5, fw + 12, 20.5, arrow=True)
    a.marked(fw + 12, 20.5 - OH / 2, "harmful", "harm")


def conditionality(a):
    top, bot = OH / 2, 46 + OH / 2
    mid = (top + bot) / 2
    a.actor(0, mid - AH / 2, "A")
    j, ox = 26, 84
    a.line(AW, mid, j, mid); a.line(j, top, j, bot)
    a.line(j, top, ox, top, arrow=True); a.line(j, bot, ox, bot, arrow=True)
    a.text(j + 4, top - 9, 50, 8, "if C", T_SMALL, MUTED)
    a.text(j + 4, bot - 9, 50, 8, "if not C", T_SMALL, MUTED)
    a.marked(ox, 0, "harmful", "harm", w=58)
    a.marked(ox, 46, "protective", "good", w=58)


SPECS = [
    ("a", "Agreement", "Raters agree more on whether a behavior occurred than on whether it was harmful.",
     150, 50, agreement),
    ("b", "Many Routes", "Several distinct pathways lead to the same impact.", 94 + tw("one impact") + 10, 75, many_routes),
    ("c", "Delayed Impact", "An immediate change in the person can be part of how a later impact comes about.",
     82 + tw("later harm") + 24, 39, delayed),
    ("d", "Conjunction", "Some impacts arise only when a particular behavior of the person meets a particular "
     "behavior of the AI system.", 150, 59, conjunction),
    ("e", "Accumulation", "Harm can arise from a pattern across turns in which no single response would be judged "
     "harmful.", 98 + tw("harmful") + 18, 46, accumulation),
    ("f", "Conditionality", "The same behavior of the AI system can lead to different impacts depending on facts "
     "about the person.", 142, 61, conditionality),
]

if __name__ == "__main__":
    top = 4
    h = top + 2 * (HEAD + AREA) + 14 + 4
    f = Fig(h)
    panels(f, SPECS, 3, top, W, HEAD, AREA)
    export(f.save("propositions"))
