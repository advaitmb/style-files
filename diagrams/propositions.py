"""Fig. 2 (fig:propositions): the framework's six propositions, in the paper's notation (notation.py, TOKENS.md).
Saves propositions.pptx, .pdf and .svg."""
from notation import AH, AW, IH, MUTED, PAGE_W, RULE, T_SMALL, N, export, key, panels, tw

W, HEAD, AREA = 155, 40, 78
ROW = 22  # height of one pathway's row


def agreement(a):
    lx, bw_ = 60, 90
    for k, (q, share) in enumerate([("Did it occur?", 0.84), ("Was it harmful?", 0.45)]):
        y = k * 18
        a.text(0, y - 1, lx, 10, q, 7.5, valign="m")
        a.rect(lx, y, bw_, 8, outline=MUTED, weight=0.5)
        a.rect(lx, y, bw_ * share, 8, outline=MUTED, weight=0.5, fill=MUTED)
    a.text(lx, 30, bw_, 9, "low", T_SMALL, MUTED)
    a.text(lx, 30, bw_, 9, "high", T_SMALL, MUTED, align="r")
    a.text(lx - 25, 41, bw_ + 50, 9, "Agreement between raters (illustrative)", T_SMALL, MUTED, align="c")


MR_A = 10 + AW + 10          # where each pathway's A sits
MR_I = MR_A + AW + 30        # the impact they share
MR_W = MR_I + tw("one impact") + 12


def many_routes(a):
    """One row per pathway, numbered at its first step; the impact they share spans the rows."""
    for k in range(3):
        cy = k * ROW + ROW / 2
        if k == 1:
            a.number(10, cy, 2)
            a.actor(10, cy - AH / 2, "U")
            a.link([(10 + AW, cy), (MR_A, cy)])
        else:
            a.number(MR_A, cy, k + 1)
        a.actor(MR_A, cy - AH / 2, "A")
        a.link([(MR_A + AW, cy), (MR_I, cy)])
    for k in (1, 2):
        a.seg(0, k * ROW, MR_I - 4, k * ROW, color=RULE, weight=0.5)
    a.impact(MR_I, 3, "one impact", w=MR_W - MR_I, h=3 * ROW - 6)


DL_T = max(AW + 10 + tw("benefit") + 22 + 8, tw("During the conversation", T_SMALL) + 4)
DL_W = DL_T + 10 + tw("harm") + 22


def delayed(a):
    """An immediate benefit, during the conversation, is part of how a later harm comes about."""
    a.heading(0, 0, DL_T, "During the conversation")
    a.heading(DL_T, 0, DL_W - DL_T, "Later")
    a.seg(DL_T, 0, DL_T, 40, color="b5b5b5", weight=0.5)
    y = 17
    cy = y + IH / 2
    a.actor(0, cy - AH / 2, "A")
    a.link([(AW, cy), (AW + 10, cy)])
    bw = a.impact(AW + 10, y, "benefit", "good")
    a.link([(AW + 10 + bw, cy), (DL_T + 10, cy)])
    a.impact(DL_T + 10, y, "harm", "harm")


def conjunction(a):
    x0 = 20
    a.actor(x0, 0, "U")
    a.actor(x0, 28, "A")
    j, top, bot = x0 + 40, AH / 2, 28 + AH / 2
    a.link([(x0 + AW, top), (j, top)], head=False)
    a.link([(x0 + AW, bot), (j, bot)], head=False)
    a.link([(j, top), (j, bot)], head=False)
    mid = (top + bot) / 2
    a.text(j + 3, mid - 10, 8, 9, [("+", "b")], 8)
    a.link([(j, mid), (j + 24, mid)])
    a.impact(j + 24, mid - IH / 2, "impact")
    a.text(0, 50, 150, 9, "Neither behavior alone is expected to produce it.", T_SMALL, MUTED, align="c")


AC_W = 88


def accumulation(a):
    """Turns in the transcript, none harmful alone; the pattern across them is."""
    a.band(0, 0, AC_W, 46)
    a.text(5, 3, AC_W - 10, 9, [("In the transcript", "b")], T_SMALL)
    for k in range(3):
        cx = 17 + k * 27
        a.actor(cx - AW / 2, 15, "A")
        a.text(cx - 14, 31, 28, 9, f"turn {k + 1}" + (" …" if k == 2 else ""), T_SMALL, MUTED, align="c")
    a.link([(AC_W, 21.5), (AC_W + 12, 21.5)])
    a.impact(AC_W + 12, 21.5 - IH / 2, "harmful", "harm")


CD_J = AW + 8
CD_G = tw("[if not C]", T_SMALL) + 10
CD_O = tw("protective") + 22


def conditionality(a):
    top, bot = 12, 50
    mid = (top + bot) / 2
    a.actor(0, mid - AH / 2, "A")
    a.link([(AW, mid), (CD_J, mid)], head=False)
    a.link([(CD_J, top), (CD_J, bot)], head=False)
    for y, g, lb, kind in ((top, "if C", "harmful", "harm"), (bot, "if not C", "protective", "good")):
        a.link([(CD_J, y), (CD_J + CD_G, y)])
        a.guard(CD_J + CD_G / 2, y - 11.5, g)
        a.impact(CD_J + CD_G, y - IH / 2, lb, kind, w=CD_O)


SPECS = [
    ("a", "Agreement", "Raters agree more on whether a behavior occurred than on whether it was harmful.",
     150, 50, agreement),
    ("b", "Many Routes", "Several distinct pathways lead to the same impact.", MR_W, 3 * ROW, many_routes),
    ("c", "Delayed Impact", "An immediate change in the person can be part of how a later impact comes about.",
     DL_W, 17 + IH, delayed),
    ("d", "Conjunction", "Some impacts arise only when a particular behavior of the person meets a particular "
     "behavior of the AI system.", 150, 59, conjunction),
    ("e", "Accumulation", "Harm can arise from a pattern across turns in which no single response would be judged "
     "harmful.", AC_W + 12 + tw("harmful") + 22, 46, accumulation),
    ("f", "Conditionality", "The same behavior of the AI system can lead to different impacts depending on facts "
     "about the person.", CD_J + CD_G + CD_O, 50 + IH / 2, conditionality),
]

if __name__ == "__main__":
    top = 48
    f = N(top + 2 * (HEAD + AREA) + 12 + 4)
    rows_ = [[("U", "person's behavior"), ("A", "AI system's behavior"),
              ("impact", "impact, harm or benefit not stated"), ("harm", "harmful"),
              ("good", "beneficial or protective")],
             [("link", "leads to (evidence not rated)"), ("guard", "the link holds only if C is true"),
              ("band", "in the transcript")],
             [("rows", "one row per pathway; a step drawn across rows is one they share")]]
    for k, items in enumerate(rows_):
        assert key(f, 3 + 14 * k, items) <= PAGE_W, k
    for s in SPECS:
        assert s[3] <= W, (s[0], s[3])
    panels(f, SPECS, 3, top, W, HEAD, AREA)
    export(f.save("propositions"))
