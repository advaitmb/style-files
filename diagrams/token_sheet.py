"""The paper's figure notation on one page: every unit, its sample drawn by the same helpers the figures use
(notation.py), and its form. TOKENS.md records why each form was chosen. Saves token_sheet.pptx, .pdf and .svg."""
from notation import (AH, AI, AW, BAND, GOOD, GOOD_MARK, HARM, HARM_MARK, INK, MISSING_W, MUTED, PAGE_W, PERSON, RULE,
                      T_BODY, T_SMALL, T_TITLE, At, N, _lines, contrast, export, mw, tw)

SX, SW = 6, 104        # sample column
NX, NW = 116, 92       # unit name column
DX = 214               # form column
DW = PAGE_W - 6 - DX


def columns(a):
    w = tw("During the conversation", T_SMALL) + 4
    a.heading(0, 0, w, "During the conversation")
    a.seg(w + 3, -2, w + 3, 12, color="b5b5b5", weight=0.5)
    a.heading(w + 6, 0, 26, "Later")


def guarded(a):
    a.link([(0, 12), (64, 12)])
    a.guard(32, 0.5, "if C")


def evidence(ev, word=None):
    def draw(a):
        a.link([(0, 5), (90, 5)], ev)
        if word:
            a.on_link(45, 5, word)
    return draw


def joint(a):
    a.actor(0, 0, "U"); a.actor(0, 20, "A")
    mid = (AH / 2 + 20 + AH / 2) / 2
    a.link([(AW, AH / 2), (30, AH / 2), (30, 20 + AH / 2), (AW, 20 + AH / 2)], head=False)
    a.text(32, mid - 10, 8, 9, [("+", "b")], 8)
    a.link([(30, mid), (56, mid)])


def strength(a):
    a.link([(0, 2), (60, 2)], weight=2.5)
    a.words(64, -3, 36, "stronger", color=MUTED)
    a.link([(0, 15), (60, 15)], weight=0.75)
    a.words(64, 10, 36, "weaker", color=MUTED)


def dots(a):
    for i, filled in enumerate([True, False, True, False, True, False]):
        a.dot(i * 7, 0, filled)


def rows(a):
    a.number(10, 6, 1); a.actor(10, -1.5, "A")
    a.seg(0, 15, 50, 15, color=RULE, weight=0.5)
    a.number(10, 23, 2); a.actor(10, 16.5, "A")
    a.link([(10 + AW, 6), (52, 6)]); a.link([(10 + AW, 23), (52, 23)])
    a.impact(52, -2, "", w=22, h=33)


def pathway(a):
    a.rect(0, 0, 100, 24)
    a.text(5, 3, 90, 9, "Pathway, a hypothesis", T_SMALL, MUTED)
    a.text(5, 12, 90, 9, "Each answer brings relief…", T_BODY)


def claim(weight, words, outline=INK):
    def draw(a):
        a.rect(0, 0, 100, 16, weight=weight, outline=outline)
        a.text(5, 3, 90, 9, words, T_BODY)
    return draw


def bars(a):
    for k, s in enumerate([0.84, 0.45]):
        a.rect(0, k * 12, 80, 7, outline=MUTED, weight=0.5)
        a.rect(0, k * 12, 80 * s, 7, outline=MUTED, weight=0.5, fill=MUTED)


BW_U = mw("U") + tw("  Asks again") + 10
ROWS = [
    ("Behaviors", None),
    ("Behavior of the person", f"An orange box (#{PERSON}) with a 0.75 pt ink outline and U in Inconsolata 8 pt, "
     "deep enough to stand apart from the gray band in a gray printout. The hue is the cue to the side, and the "
     "letter repeats it. Words on it are ink.", AW, AH,
     lambda a: a.actor(0, 0, "U")),
    ("Behavior of the AI system", f"A blue box (#{AI}). Every word on blue is ink: secondary gray on blue fails "
     "4.5:1.", AW, AH, lambda a: a.actor(0, 0, "A")),
    ("Described behavior", "The letter, then the words, on the side's color. Behaviors are described without a "
     "verdict.", BW_U, 16, lambda a: a.behavior(0, 0, "U", "Asks again")),
    ("Behavior that did not occur", "A white box named no A. It has no dash, because a dash means a candidate link.",
     MISSING_W, AH, lambda a: a.actor(0, 0, "no A", missing=True, w=MISSING_W)),
    ("The person, beyond the transcript", None),
    ("State of the person", "A pale orange ellipse (#fef1e5) with an ink outline: a step on the pathway that "
     "changes, such as relief, trust or an urge.", tw("relief") + 26, 16, lambda a: a.state(0, 0, "relief")),
    ("Impact on the person", "A double outline (0.75 pt, then 0.5 pt inset 2 pt). White when the figure does not "
     "say whether it harms or helps, and every key names it so: impact, harm or benefit not stated.",
     tw("impact") + 12, 17, lambda a: a.impact(0, 0, "impact")),
    ("Harmful impact", "A red tint (#f8d5d6) and a red cross (#b8322f). The words stay ink.", tw("harmful") + 22,
     17, lambda a: a.impact(0, 0, "harmful", "harm")),
    ("Protective or beneficial", "A teal tint (#d6e9e8) and a teal check mark (#2f7f79). Red and teal, not red and "
     "green, so that readers with red-green color blindness can tell them apart; the mark and the word carry the "
     "difference in gray.", tw("protective") + 22, 17, lambda a: a.impact(0, 0, "protective", "good")),
    ("Where and when", None),
    ("In the transcript", "A gray band (#ececea) behind what the transcript records, named in bold at its top left. "
     "What is outside the band is not in the transcript, and the figure says so in words.", 100, 22,
     lambda a: a.band(0, 0, 100, 22, "In the transcript")),
    ("When the impact happens", "Columns headed During the conversation and Later, divided by a 0.5 pt rule. A "
     "figure with no timeline puts the word in the impact's label: protective, now; harmful, later.",
     tw("During the conversation", T_SMALL) + 36, 10, columns),
    ("Conditions and people", None),
    ("Condition", "[if C] in 7 pt ink, on the link it governs: above a horizontal link, beside a vertical one. The "
     "same brackets say only if C, unless C, if C = a, if not C, more often if C.", 64, 14, guarded),
    ("Whom the claim is about", "A line under the figure defines C, says whether it is known, and names the people "
     "the claim says nothing about: People without C: the claim says nothing about them.", 100, 18,
     lambda a: a.words(0, 0, 100, [("People without C: ", "b"), ("the claim says nothing about them.", "")])),
    ("People", "Dots 5 pt across, one per person: filled with C, hollow without.", 40, 5, dots),
    ("Links and evidence", None),
    ("Link", "A 1 pt line with right-angle bends and a small arrowhead: leads to. Where a figure rates no evidence, "
     "every link is drawn this way and the key says leads to (evidence not rated).", 90, 10, evidence(None)),
    ("Supported", "A solid ink link.", 90, 10, evidence("supported")),
    ("Candidate", "A gray (#5c5c5c) link in long dashes, with the word candidate set on it in italic.", 90, 10,
     evidence("candidate", "candidate")),
    ("Contested", "A gray link in round dots, three times as far apart as they are wide, with the word contested set "
     "on it. Pattern, color and word say the same thing, so the rating survives a gray printout.", 90, 10,
     evidence("contested", "contested")),
    ("Joint cause", "Lines from each behavior meet on one bus, marked +, before a single arrow.", 56, 33, joint),
    ("Strength", "Line weight, 2.5 pt against 0.75 pt, with the words stronger and weaker.", 100, 22, strength),
    ("Pathways", None),
    ("One row per pathway", "Each pathway on its own row, numbered in bold at its first step, with a 0.5 pt rule "
     "between rows. A step drawn across rows is one they share.", 74, 31, rows),
    ("Pathway as a hypothesis", "A 0.75 pt ink frame with a 7 pt gray label, holding a pathway stated in words.",
     100, 24, pathway),
    ("Claims a result can support", None),
    ("Claim a result supports", "A box with a 0.75 pt ink outline.", 100, 16,
     claim(0.75, "1. A behavior occurred")),
    ("The strongest such claim", "A 1.75 pt outline: the one part a figure points to.", 100, 16,
     claim(1.75, "4. Exposed to a route")),
    ("Claim it cannot support", "A box with a 0.5 pt secondary-gray outline.", 100, 16,
     claim(0.5, "5. The impact occurred", MUTED)),
    ("Type and layout", None),
    ("Panel heading", "Libertine bold 8.5 pt, ink: a lowercase letter with a period, then the title.", 100, 11,
     lambda a: a.text(0, 0, 100, 11, [("c.  ", "b"), ("Delayed Impact", "b")], T_TITLE)),
    ("Description", "Libertine 7.5 pt, secondary gray #5c5c5c, under the heading.", 100, 9,
     lambda a: a.text(0, 0, 100, 9, "Several pathways lead to", T_BODY, MUTED)),
    ("Label or note", "Libertine 7 pt, secondary gray. The smallest text in any figure.", 100, 9,
     lambda a: a.text(0, 0, 100, 9, "over repeated cycles", T_SMALL, MUTED)),
    ("Illustrative data", "Secondary-gray bars on a 0.5 pt track. The caption says the data are illustrative.", 80,
     19, bars),
    ("Key", "One to three rows above the panels: each unit's sample, then 7 pt ink words. A figure keys only the "
     "units it uses.", 60, AH, lambda a: (a.actor(0, 0, "U"), a.text(AW + 4, 1, 60, 10, "person's behavior",
                                                                       T_SMALL))),
]


def ratio(fg, bg="ffffff"):
    return f"{contrast(fg, bg):.1f}:1"


if __name__ == "__main__":
    y = 6 + 14 + 20
    layout = []
    for row in ROWS:
        if row[1] is None:
            layout.append((y + 4, row)); y += 18
            continue
        h = max(row[3], _lines(row[1], DW - 2) * 9.2) + 7
        layout.append((y, row)); y += h
    foot = (f"Every figure is drawn at 506 pt, the acmart text width, and placed at width=\\linewidth, so it prints at "
            f"1:1. No text is smaller than 7 pt. Contrast, computed by notation.contrast: ink #1a1a1a on white "
            f"{ratio(INK)}, on orange {ratio(INK, PERSON)}, on blue {ratio(INK, AI)}, on the band {ratio(INK, BAND)}; "
            f"secondary gray #5c5c5c on white {ratio(MUTED)}, on orange {ratio(MUTED, PERSON)}, on the band "
            f"{ratio(MUTED, BAND)}, on the red tint {ratio(MUTED, HARM)}, on the teal tint {ratio(MUTED, GOOD)}, "
            f"and on blue only {ratio(MUTED, AI)}, which is why nothing on blue is gray. Marks need 3:1: the red "
            f"cross {ratio(HARM_MARK, HARM)} and the teal check {ratio(GOOD_MARK, GOOD)} on their tints. Square "
            f"corners and no shadows.")
    H = y + 8 + _lines(foot, PAGE_W - 14) * 9.2 + 8
    f = N(H)
    f.text(6, 6, 400, 14, [("Figure notation", "b")], 10.5)
    f.text(6, 21, PAGE_W - 12, 10, "Each unit has one form in every figure of the paper. Samples are drawn by the "
           "same code as the figures.", T_BODY, MUTED)
    for y, row in layout:
        name, spec = row[0], row[1]
        if spec is None:
            f.text(6, y, 300, 10, [(name, "b")], T_TITLE)
            f.seg(6, y + 12, PAGE_W - 6, y + 12, color=RULE, weight=0.5)
            continue
        sw, sh, draw = row[2], row[3], row[4]
        rh = max(sh, _lines(spec, DW - 2) * 9.2)
        draw(At(f, SX + (SW - sw) / 2, y + (rh - sh) / 2))
        f.text(NX, y + (rh - 9.2) / 2 if rh < 19 else y, NW, 10 * _lines(name, NW - 2, T_SMALL + 0.5),
               [(name, "b")], T_SMALL + 0.5)
        f.text(DX, y, DW, rh + 2, spec, T_BODY)
    f.text(6, H - 8 - _lines(foot, PAGE_W - 14) * 9.2, PAGE_W - 12, 60, foot, T_BODY, MUTED)
    export(f.save("token_sheet"))
