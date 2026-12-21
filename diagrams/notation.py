"""The paper's figure notation: one form for each unit, the same in every figure. TOKENS.md records the decisions.

  person's behavior     orange box, U          AI system's behavior   blue box, A
  state of the person   pale orange ellipse    impact on the person   double outline; red tint and ✗ for harm,
                                                                      teal tint and ✓ for benefit, white if unstated
  in the transcript     gray band              time                   columns "During the conversation" and "Later"
  condition             [if C] written on the link it governs, and a line for the people the claim says nothing about
  evidence              supported: solid ink link; candidate: dashed gray link; contested: dotted gray link. The word
                        sits on every link that is not supported. Figures that rate no evidence draw plain links and
                        key them as "leads to (evidence not rated)".
  missing behavior      a white box named "no A"
  pathways              one row each, numbered at the first step; a step they share spans their rows
  people                dots: filled with C, hollow without

Built on acm.py, which sets the page width (506 pt), the fonts and the text sizes.
"""
from lxml import etree
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR
from pptx.oxml.ns import qn
from pptx.util import Pt

from acm import (AH, AW, BAND, GLYPH_FONT, INK, MUTED, PAGE_W, T_BODY, T_SMALL, T_TITLE, WHITE, Fig,  # noqa: F401
                 _lines, export, tw)

PERSON, AI, STATE = "f8cda3", "a7bcd3", "fef1e5"  # the orange sits 8 L* below the band, so U shows in gray
HARM, GOOD = "f8d5d6", "d6e9e8"
HARM_MARK, GOOD_MARK = "b8322f", "2f7f79"  # 3:1 or more on their tints and on white
RULE = "d6d6d6"
LINK = 1.0  # weight of every link
BH = 16     # a box with words
IH = 17     # an impact with one line of words
EVIDENCE = {"supported": (None, INK), "candidate": ("lgDash", MUTED), "contested": ("dot", MUTED)}
FILL = {"U": PERSON, "A": AI}
MISSING_W = 24  # the box for a behavior that did not occur, "no A"


def contrast(fg, bg="ffffff"):
    """WCAG 2 contrast ratio between two hex colors."""
    def lum(h):
        c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        c = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    a, b = sorted((lum(fg), lum(bg)), reverse=True)
    return (a + 0.05) / (b + 0.05)


def mw(s, size=T_BODY):
    """Width of a string in the mono face (Inconsolata is 0.5 em a character; runs are set 0.5 pt smaller)."""
    return len(s) * 0.5 * (size - 0.5)


class N(Fig):
    # --- lines -------------------------------------------------------------------------------------------------------
    def seg(self, x1, y1, x2, y2, color=INK, weight=LINK, dash=None, head=False):
        c = self.s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Pt(x1), Pt(y1), Pt(x2), Pt(y2))
        c.line.color.rgb = RGBColor.from_string(color)
        c.line.width = Pt(weight)
        ln = c.line._get_or_add_ln()
        if dash:
            ln.get_or_add_prstDash().set("val", dash)
            if dash == "dot":
                ln.set("cap", "rnd")  # round dots, well apart from the dashes of a candidate link
        if head:
            t = etree.SubElement(ln, qn("a:tailEnd"))
            t.set("type", "triangle"); t.set("w", "sm"); t.set("len", "sm")
        return c

    def link(self, pts, ev=None, weight=LINK, head=True):
        """A link through pts, arrowhead on the last segment. ev: None (plain), supported, candidate or contested."""
        dash, color = EVIDENCE[ev] if ev else (None, INK)
        for i in range(len(pts) - 1):
            self.seg(*pts[i], *pts[i + 1], color=color, weight=weight, dash=dash, head=head and i == len(pts) - 2)

    def on_link(self, cx, cy, word, bg=WHITE):
        """The evidence word, set on the link itself so it cannot be read as belonging to another."""
        w = tw(word, T_SMALL) + 4
        tb = self.text(cx - w / 2, cy - 4.6, w, 9.2, word, T_SMALL, MUTED, align="c", valign="m")
        tb.fill.solid(); tb.fill.fore_color.rgb = RGBColor.from_string(bg)
        for r in tb.text_frame.paragraphs[0].runs:
            r.font.italic = True
        return w

    # --- text --------------------------------------------------------------------------------------------------------
    def words(self, x, y, w, parts, size=T_SMALL, color=INK, align="l", italic=False):
        if isinstance(parts, str):
            parts = [(parts, "")]
        n = max(_lines("".join(p for p, _ in parts), w - 1, size), 1)
        tb = self.text(x, y, w, size * 1.25 * n + 1, parts, size, color, align)
        if italic:
            for para in tb.text_frame.paragraphs:
                for r in para.runs:
                    r.font.italic = True
        return tb

    def glyph(self, cx, cy, ch, color=INK, size=8):
        w, h = size * 1.15, size * 1.3
        tb = self.text(cx - w / 2, cy - h / 2, w, h, [(ch, "")], size, color, align="c", valign="m")
        tb.text_frame.paragraphs[0].runs[0].font.name = GLYPH_FONT
        return tb

    def mark_text(self, x, y, w, kind, words, size=T_SMALL, color=INK, align="l", h=10):
        """✗ (harm) or ✓ (benefit) in its color, then words."""
        g, gc = {"harm": ("✗", HARM_MARK), "good": ("✓", GOOD_MARK)}[kind]
        tb = self.text(x, y, w, h, [(g, ""), (" " + words, "")], size, color, align)
        r = tb.text_frame.paragraphs[0].runs[0]
        r.font.name = GLYPH_FONT; r.font.color.rgb = RGBColor.from_string(gc)
        return tb

    def guard(self, x, y, words, align="c", w=None):
        """A condition on the link it governs: [words]. x is the center (align c) or the left edge (align l)."""
        s = "[" + words + "]"
        tw_ = tw(s, T_SMALL) + 4
        w = w or tw_
        self.text(x - w / 2 if align == "c" else x, y, w, 9, s, T_SMALL, align=align)
        return tw_

    # --- the units ---------------------------------------------------------------------------------------------------
    def actor(self, x, y, name="A", missing=False, w=AW):
        """U (the person) or A (the AI system). missing: a behavior that did not occur, a white box named "no A"."""
        fill = WHITE if missing else FILL[name[0]]
        return self.rect(x, y, w, AH, [(name, "m")], size=8, fill=fill, inset=(1, 0))

    def behavior(self, x, y, who, label, h=BH):
        """A described behavior: the U or A, then the words, on the side's fill. Returns the width."""
        w = mw(who) + tw("  " + label) + 10
        self.rect(x, y, w, h, [(who, "m"), ("  " + label, "")], fill=FILL[who], inset=(2, 0))
        return w

    def state(self, x, y, label, w=None, h=BH):
        w = w or tw(label) + 26
        self.oval(x, y, w, h, [(label, "")], fill=STATE, inset=(0, 0))
        return w

    def impact(self, x, y, label="impact", kind=None, w=None, h=IH):
        """Double outline. kind: harm (red tint, ✗), good (teal tint, ✓) or None (direction not stated: white)."""
        fill = {"harm": HARM, "good": GOOD, None: WHITE}[kind]
        w = w or tw(label) + (22 if kind else 12)
        self.rect(x, y, w, h, fill=fill)
        self.rect(x + 2, y + 2, w - 4, h - 4, weight=0.5, fill=None)
        if kind and label:
            self.mark_text(x + 2, y + h / 2 - 5, w - 4, kind, label, size=T_BODY, align="c")
        elif kind:
            self.glyph(x + w / 2, y + h / 2, {"harm": "✗", "good": "✓"}[kind],
                       {"harm": HARM_MARK, "good": GOOD_MARK}[kind], 6.5)
        elif label:
            self.text(x + 2, y + h / 2 - 5, w - 4, 10, label, T_BODY, align="c")
        return w

    def impact_card(self, x, y, w, h, label, body, kind=None, note=None):
        """An impact with a small label ("harmful, later") and a description."""
        fill = {"harm": HARM, "good": GOOD, None: WHITE}[kind]
        self.rect(x, y, w, h, fill=fill)
        self.rect(x + 2, y + 2, w - 4, h - 4, weight=0.5, fill=None)
        if kind:
            self.mark_text(x + 6, y + 5, w - 12, kind, label, color=INK)
        else:
            self.text(x + 6, y + 5, w - 12, 9, label, T_SMALL)
        n = body.count("\n") + 1 if "\n" in body else _lines(body, w - 14)
        self.text(x + 6, y + 14.5, w - 12, 9.2 * n, body, T_BODY)
        if note:
            self.text(x + 6, y + 15 + 9.2 * n, w - 12, 8.6 * _lines(note, w - 14, T_SMALL), note, T_SMALL, MUTED)

    def band(self, x, y, w, h, label=None):
        """In the transcript: a gray band, named at its top left."""
        self.rect(x, y, w, h, fill=BAND, outline=None)
        if label:
            self.text(x + 5, y + 3, w - 10, 10, [(label, "b")], T_BODY)

    def dot(self, x, y, filled=True, d=5):
        """One person: filled if C holds for them, hollow if not."""
        if filled:
            self.oval(x, y, d, d, outline=None, fill=INK)
        else:
            self.oval(x + 0.4, y + 0.4, d - 0.8, d - 0.8, outline=INK, weight=0.75, fill=WHITE)

    def number(self, x, cy, n):
        """A pathway's number, just left of its first step."""
        self.text(x - 9, cy - 5, 8, 10, [(str(n), "b")], T_BODY, align="r")

    def heading(self, x, y, w, words, align="c"):
        """A column heading: when things happen."""
        self.text(x, y, w, 9, words, T_SMALL, MUTED, align=align)


# --- the key --------------------------------------------------------------------------------------------------------
def key(f, y, items, x=6, gap=14):
    """One row of the key: [(name, label)], each drawn the same way in every figure."""
    for name, label in items:
        x += SWATCH[name](f, x, y) + 4
        f.text(x, y, tw(label, T_SMALL) + 4, 10, label, T_SMALL)
        x += tw(label, T_SMALL) + gap
    return x


def _sw_line(ev):
    def draw(f, x, y):
        f.link([(x, y + 5), (x + 20, y + 5)], ev, head=False)
        return 20
    return draw


SWATCH = {
    "U": lambda f, x, y: (f.actor(x, y - 1.5, "U"), AW)[1],
    "A": lambda f, x, y: (f.actor(x, y - 1.5, "A"), AW)[1],
    "state": lambda f, x, y: (f.state(x, y - 1.5, "", w=20, h=13), 20)[1],
    "impact": lambda f, x, y: (f.impact(x, y - 2, "", w=18, h=14), 18)[1],
    "harm": lambda f, x, y: (f.impact(x, y - 2.5, "", "harm", w=22, h=15), 22)[1],
    "good": lambda f, x, y: (f.impact(x, y - 2.5, "", "good", w=22, h=15), 22)[1],
    "band": lambda f, x, y: (f.band(x, y - 1, 18, 12), 18)[1],
    "supported": _sw_line("supported"),
    "candidate": _sw_line("candidate"),
    "contested": _sw_line("contested"),
    "guard": lambda f, x, y: (f.text(x, y, 24, 10, "[if C]", T_SMALL), tw("[if C]", T_SMALL))[1],
    "dots": lambda f, x, y: (f.dot(x, y + 2.5), f.dot(x + 8, y + 2.5, False), 13)[2],
    "missing": lambda f, x, y: (f.actor(x, y - 1.5, "no A", missing=True, w=MISSING_W), MISSING_W)[1],
    "link": lambda f, x, y: (f.link([(x, y + 5), (x + 20, y + 5)]), 20)[1],
    "rows": lambda f, x, y: (f.text(x, y, 12, 10, [("1", "b")], T_SMALL), 6)[1],
}


# --- layout ---------------------------------------------------------------------------------------------------------
class At:
    """Drawing calls in local coordinates, offset by (ox, oy)."""

    def __init__(self, fig, ox, oy):
        self.f, self.ox, self.oy = fig, ox, oy

    def __getattr__(self, name):
        fn, ox, oy = getattr(self.f, name), self.ox, self.oy
        if name in ("seg", "line"):
            return lambda x1, y1, x2, y2, **k: fn(x1 + ox, y1 + oy, x2 + ox, y2 + oy, **k)
        if name in ("link", "path", "route"):
            return lambda pts, *a, **k: fn([(p + ox, q + oy) for p, q in pts], *a, **k)
        return lambda x, y, *a, **k: fn(x + ox, y + oy, *a, **k)


def panels(fig, specs, cols, top, w, head, area, gap_x=12, gap_y=12):
    """Panels on a grid, each drawing centered under its header. specs: [(letter, title, desc, bw, bh, draw)]."""
    n = len(specs)
    rows = (n + cols - 1) // cols
    left = (PAGE_W - cols * w - (cols - 1) * gap_x) / 2
    for i, (letter, title, desc, bw, bh, draw) in enumerate(specs):
        r, c = divmod(i, cols)
        in_row = min(cols, n - r * cols)
        x = left + (cols - in_row) * (w + gap_x) / 2 + c * (w + gap_x)
        y = top + r * (head + area + gap_y)
        fig.header(x, y, w, letter, title, desc)
        draw(At(fig, x + (w - bw) / 2, y + head + (area - bh) / 2))
    return top + rows * (head + area) + (rows - 1) * gap_y
