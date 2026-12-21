"""Fig. 5 (fig:conditions): seven ways a condition can act on a pathway, in the paper's notation (notation.py,
TOKENS.md). A condition is written on the link it governs. Saves conditions.pptx, .pdf and .svg."""
from notation import AH, AW, IH, LINK, MUTED, PAGE_W, T_SMALL, N, export, key, panels, tw

W, HEAD, AREA = 115, 42, 66


def gw(words):
    return tw("[" + words + "]", T_SMALL)


def single(words):
    """(a), (b): one link that holds only under the condition."""
    gl = gw(words) + 8
    bw = AW + gl + tw("impact") + 12

    def draw(a):
        cy = 14
        a.actor(0, cy - AH / 2, "A")
        a.link([(AW, cy), (AW + gl, cy)])
        a.guard(AW + gl / 2, cy - 12, words)
        a.impact(AW + gl, cy - IH / 2, "impact")
    return bw, 14 + IH / 2, draw


def branch(rows, weights=(LINK, LINK), notes=None):
    """rows: [(condition, impact label, kind)] for the upper and lower link."""
    j = AW + 4
    gl = max(gw(g) for g, _, _ in rows) + 6
    ow = max(tw(lb) + (22 if k else 12) for _, lb, k in rows)
    bw = j + gl + ow
    top, bot = 12, 46

    def draw(a):
        mid = (top + bot) / 2
        a.actor(0, mid - AH / 2, "A")
        a.link([(AW, mid), (j, mid)], head=False)
        a.link([(j, top), (j, bot)], head=False)
        for k, ((g, lb, kind), y, wt) in enumerate(zip(rows, (top, bot), weights)):
            a.link([(j, y), (j + gl, y)], weight=wt)
            a.guard(j + gl / 2, y - 11.5 - (wt - LINK) / 2, g)
            if notes:
                a.text(j, y + 2 + wt / 2, gl, 9, notes[k], T_SMALL, MUTED, align="c")
            a.impact(j + gl, y - IH / 2, lb, kind, w=ow)
    return bw, bot + IH / 2 + (11 if notes else 0), draw


def exposure():
    """(g): people (filled with C, hollow without) come to the conversation more often if C."""
    people = [True, False, True, False, True, False]
    gl = gw("more often if C")
    dots_w = len(people) * 7 - 2
    bw = max(AW + 16 + tw("impact") + 12, dots_w, 8 + gl + 4)

    def draw(a):
        for i, filled in enumerate(people):
            a.dot(i * 7, 0, filled)
        x = AW / 2
        a.link([(x, 8), (x, 30)])
        a.guard(x + 4, 14, "more often if C", align="l")
        a.actor(0, 30, "A")
        a.link([(AW, 30 + AH / 2), (AW + 16, 30 + AH / 2)])
        a.impact(AW + 16, 30 + AH / 2 - IH / 2, "impact")
        a.text(0, 50, bw, 9, "each dot is one person", T_SMALL, MUTED)
    return bw, 59, draw


SPECS = [
    ("a", "Switches it on", "The pathway applies only when C holds. If C is unknown, so is the pathway.",
     *single("only if C")),
    ("b", "Switches it off", "The pathway holds for everyone except people for whom C is true.", *single("unless C")),
    ("c", "Selects the pathway", "One behavior, several pathways. The value of C picks which one holds.",
     *branch([("if C = a", "impact X", None), ("if C = b", "impact Y", None)])),
    ("d", "Reverses the direction", "The same behavior protects one person and harms another.",
     *branch([("if C", "harmful", "harm"), ("if not C", "protective", "good")])),
    ("e", "Makes harm last", "Under C, the harm a behavior can lead to cannot be undone.",
     *branch([("if C", "lasting harm", "harm"), ("if not C", "passing harm", "harm")])),
    ("f", "Changes the strength", "The same pathway is stronger for one group than for another.",
     *branch([("if C = a", "impact", None), ("if C = b", "impact", None)], weights=(2.5, 0.75),
             notes=("stronger", "weaker"))),
    ("g", "Changes exposure", "A claim about who comes to be in the situation, not about what the pathway does.",
     *exposure()),
]

if __name__ == "__main__":
    top = 34
    f = N(top + 2 * (HEAD + AREA) + 12 + 4)
    key(f, 3, [("A", "AI system's behavior"), ("impact", "impact, harm or benefit not stated"), ("harm", "harmful"),
               ("good", "protective")])
    assert key(f, 17, [("link", "leads to (evidence not rated)"), ("guard", "the link holds only if C is true"),
                       ("dots", "one person: with C, without C")]) <= PAGE_W
    for s in SPECS:
        assert s[3] <= W, (s[0], s[3])
    panels(f, SPECS, 4, top, W, HEAD, AREA)
    export(f.save("conditions"))
