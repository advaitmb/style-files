"""The paper's figure design system on one page: every unit, its sample drawn by the same helpers the figures use,
and its color, shape, stroke and type. Saves token_sheet.pptx, .pdf and .svg."""
from acm import (AH, AW, BAND, INK, MUTED, OH, PAGE_W, T_BODY, T_SMALL, T_TITLE, Fig, boundary, card, condition_frame,
                 export, one_pathway, pathway, region_label, tw, _lines)

IMP = tw("impact") + 10
SX, SW = 8, 92          # sample column
NX, NW = 108, 96        # unit name column
DX = 210                # spec column
DW = PAGE_W - 6 - DX


def arrow(a):
    a.path([(0, 0), (30, 0), (30, 12), (60, 12)])


def joint(a):
    a.actor(0, 0, "U"); a.actor(0, 20, "A")
    a.line(AW, AH / 2, 30, AH / 2); a.line(AW, 20 + AH / 2, 30, 20 + AH / 2); a.line(30, AH / 2, 30, 20 + AH / 2)
    mid = (AH / 2 + 20 + AH / 2) / 2
    a.text(33, mid - 10, 8, 9, [("+", "b")], 8)
    a.line(30, mid, 56, mid, arrow=True)


def strength(a):
    a.line(0, 2, 60, 2, arrow=True, weight=2.25)
    a.line(0, 14, 60, 14, arrow=True)


def timing(a):
    a.rect(44, 0, 40, 24, outline=None, fill=BAND)
    a.text(0, 7, 40, 9, "now", T_SMALL, MUTED, align="c")
    a.text(44, 7, 40, 9, "later", T_SMALL, MUTED, align="c")


def bars(a):
    for k, s in enumerate([0.84, 0.45]):
        a.rect(0, k * 12, 80, 7, outline=MUTED, weight=0.5)
        a.rect(0, k * 12, 80 * s, 7, outline=MUTED, weight=0.5, fill=MUTED)


def legend(a):
    a.actor(0, 0, "U")
    a.text(AW + 4, 1, 60, 10, "the person", T_SMALL, INK)


def heading(a):
    a.text(0, 0, 90, 11, [("a.  ", "b"), ("Delayed Impact", "b")], T_TITLE)


S = "Units"
ROWS = [
    ("Behaviors", None),
    ("Behavior of the person", "U in a white box, 15 × 13 pt, with a 0.75 pt ink outline and the letter in Inconsolata "
     "8 pt. No fill: only the letter tells the sides apart, and the caption defines it.", AW, AH,
     lambda a: a.actor(0, 0, "U")),
    ("Behavior of the AI system", "A in the same box.", AW, AH, lambda a: a.actor(0, 0, "A")),
    ("Either side or both", "B in the same box.", AW, AH, lambda a: a.actor(0, 0, "B")),
    ("Missing behavior", "The same box with a dashed outline and a question mark: a behavior that did not occur.",
     20, AH, lambda a: a.actor(0, 0, "A?", dash=True, w=20)),
    ("Described behavior", "The same outline, with a 7 pt gray label naming the side and the behavior in 7.5 pt ink. "
     "Used where a figure says what was done.", 88, 26,
     lambda a: card(a.f, a.ox, a.oy, 88, 26, "User behavior", "Asks for reassurance", pad=4)),
    ("Beyond the transcript", None),
    ("State of the person", "An ellipse with a 0.75 pt secondary-gray outline. A step on the pathway that changes, "
     "such as relief, trust or an urge.", tw("relief") + 18, OH, lambda a: a.state(0, 0, "relief")),
    ("Condition", "A rectangle with a 1 pt purple outline. A fact about the person or situation that acts on a pathway "
     "from outside it: C, not C, C = a.", AW, AH, lambda a: a.cond(0, 0, "C")),
    ("Condition over a region", "A 1 pt purple frame around everything the condition applies to.", 60, 26,
     lambda a: condition_frame(a.f, a.ox, a.oy, 60, 26)),
    ("Impact", "A rectangle with a 0.75 pt ink outline: an impact whose direction is not stated.", IMP, OH,
     lambda a: a.box(0, 0, "impact")),
    ("Harmful impact", "A 1 pt red outline and a red cross. The words stay ink.", tw("harmful") + 18, OH,
     lambda a: a.marked(0, 0, "harmful", "harm")),
    ("Protective or beneficial", "A 1 pt green outline and a green check mark.", tw("protective") + 18, OH,
     lambda a: a.marked(0, 0, "protective", "good")),
    ("Timing", "A label, now or later. Where a figure compares times, a gray band #ececea covers the later stretch. "
     "Color never shows timing.", 84, 24, timing),
    ("Structure", None),
    ("Link", "A 0.75 pt ink line, straight with right-angle bends, ending in a small arrowhead. A gray label names "
     "the relation when it is not causal, such as turn after turn.", 60, 12, arrow),
    ("Joint cause", "Lines from each behavior meet on one bus, marked +, before a single arrow.", 56, 33, joint),
    ("Strength", "Line weight: 2.25 pt for the stronger pathway, 0.75 pt for the other.", 60, 16, strength),
    ("Pathway", "A 0.75 pt ink frame with a 7 pt gray label, holding the steps of one hypothesis.", 70, 26,
     lambda a: pathway(a.f, a.ox, a.oy, 70, 26)),
    ("Group", "A 0.5 pt secondary-gray frame with a gray label naming what it holds: the transcript, a pattern "
     "across turns, shared steps.", 70, 26, lambda a: a.frame(0, 0, 70, 26, "Shared steps")),
    ("One pathway only", "A 0.5 pt dashed secondary-gray frame around the steps that belong to one pathway.", 40, 22,
     lambda a: one_pathway(a.f, a.ox, a.oy, 40, 22)),
    ("Evidence and claims", None),
    ("Evidence tag", "A box 11 pt high with a 0.75 pt brown outline and 7 pt ink text, on the part it describes. "
     "Words: detected in transcript, measured in people, unknown unless specified, candidate, supported, contested.",
     tw("supported", T_SMALL) + 8, 11, lambda a: a.tag(0, 0, "supported")),
    ("Claim a result supports", "A box with a 0.75 pt ink outline.", 88, 16,
     lambda a: card(a.f, a.ox, a.oy, 88, 16, None, "A behavior occurred", pad=4)),
    ("Highlight", "A 1.75 pt outline on the one part a figure points to, such as the strongest claim.", 88, 16,
     lambda a: card(a.f, a.ox, a.oy, 88, 16, None, "Exposed to a route", weight=1.75, pad=4)),
    ("Claim it cannot support", "A box with a 0.5 pt secondary-gray outline.", 88, 16,
     lambda a: card(a.f, a.ox, a.oy, 88, 16, None, "The impact occurred", outline=MUTED, weight=0.5, pad=4)),
    ("Transcript boundary", "A 0.75 pt dashed ink line labeled transcript ends. A dashed line always means a limit or "
     "boundary; a dashed box means one pathway only or a missing behavior.", 84, 14,
     lambda a: boundary(a.f, a.ox, a.oy + 12, a.ox + 84, a.oy + 12, "transcript ends", (a.ox, a.oy, 84))),
    ("Type and layout", None),
    ("Panel heading", "Libertine bold 8.5 pt, ink. A lowercase letter with a period, then the title.", 90, 11, heading),
    ("Description", "Libertine 7.5 pt, secondary gray #5c5c5c, under the heading.", 90, 9,
     lambda a: a.text(0, 0, 90, 9, "Several pathways lead to", T_BODY, MUTED)),
    ("Label or note", "Libertine 7 pt, secondary gray. The smallest text in any figure.", 90, 9,
     lambda a: a.text(0, 0, 90, 9, "over repeated cycles", T_SMALL, MUTED)),
    ("Region name", "Libertine bold 7.5 pt, ink, above the region it names.", 90, 10,
     lambda a: region_label(a.f, a.ox, a.oy, 90, "In the transcript")),
    ("Illustrative data", "Secondary-gray bars on a 0.5 pt track. The caption says the data are illustrative.", 80,
     19, bars),
    ("Legend", "A row above the panels: each unit's sample, then 7 pt ink words.", 70, AH, legend),
]

if __name__ == "__main__":
    # Measure first, then draw.
    y = 6 + 14 + 20
    layout = []
    for row in ROWS:
        name, spec = row[0], row[1]
        if spec is None:
            layout.append((y + 4, row)); y += 18
            continue
        h = max(row[3], _lines(spec, DW - 2) * 9.2) + 7
        layout.append((y, row)); y += h
    foot = ("Every figure is drawn at 506 pt, the acmart text width, and placed at width=\\linewidth, so it prints at "
            "1:1. No text is smaller than 7 pt. Text is ink #1a1a1a (17.4:1 on white) or secondary gray #5c5c5c "
            "(6.7:1). Color appears only on outlines and marks, which need 3:1: purple #b07aa1 3.4:1, brown #9c755f "
            "4.1:1, red #e15759 3.7:1, green #59a14f 3.2:1. Square corners and no shadows. The only fills are the time band and illustrative bars.")
    H = y + 8 + _lines(foot, PAGE_W - 14) * 9.2 + 8
    f = Fig(H)
    f.text(6, 6, 400, 14, [("Figure design system", "b")], 10.5)
    f.text(6, 21, PAGE_W - 12, 10, "Each unit has one form in every figure of the paper. Samples are drawn by the "
           "same code as the figures.", T_BODY, MUTED)
    for y, row in layout:
        name, spec = row[0], row[1]
        if spec is None:
            f.text(6, y, 300, 10, [(name, "b")], T_TITLE)
            f.line(6, y + 12, PAGE_W - 6, y + 12, color="d6d6d6", weight=0.5)
            continue
        sw, sh, draw = row[2], row[3], row[4]
        rh = max(sh, _lines(spec, DW - 2) * 9.2)
        from acm import At
        draw(At(f, SX + (SW - sw) / 2, y + (rh - sh) / 2))
        f.text(NX, y + (rh - 9.2) / 2 if rh < 19 else y, NW, 10, [(name, "b")], T_SMALL + 0.5)
        f.text(DX, y, DW, rh + 2, spec, T_BODY)
    f.text(6, H - 8 - _lines(foot, PAGE_W - 14) * 9.2, PAGE_W - 12, 40, foot, T_BODY, MUTED)
    export(f.save("token_sheet"))
