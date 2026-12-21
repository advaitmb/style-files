"""Drawing helpers shared by the three proposed notations (README.md in this folder describes them).

Each proposal draws the same three test figures (the framework, the conditions figure and the connections figure) at
the paper's print size, 506 pt wide, with the template's fonts and a 7 pt minimum. Only the notation changes.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from acm import (AH, AW, BAND, GLYPH_FONT, INK, MUTED, PAGE_W, T_BODY, T_SMALL, T_TITLE, WHITE, Fig,  # noqa: E402,F401
                 _lines, panels, tw)
from lxml import etree  # noqa: E402
from pptx.dml.color import RGBColor  # noqa: E402
from pptx.enum.shapes import MSO_CONNECTOR  # noqa: E402
from pptx.oxml.ns import qn  # noqa: E402
from pptx.util import Pt  # noqa: E402

OUT = os.path.join(HERE, "out")
RULE = "d6d6d6"
BH = 16  # height of a box with a label

# Line patterns, by DrawingML preset name.
PATTERN = {"solid": None, "dash": "dash", "dot": "sysDot"}


class P(Fig):
    """Fig plus the few primitives the proposals need that acm.Fig lacks."""

    def seg(self, x1, y1, x2, y2, color=INK, weight=0.75, style="solid", head=False):
        c = self.s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Pt(x1), Pt(y1), Pt(x2), Pt(y2))
        c.line.color.rgb = RGBColor.from_string(color)
        c.line.width = Pt(weight)
        ln = c.line._get_or_add_ln()
        if PATTERN[style]:
            ln.get_or_add_prstDash().set("val", PATTERN[style])
        if head:
            t = etree.SubElement(ln, qn("a:tailEnd"))
            t.set("type", "triangle"); t.set("w", "sm"); t.set("len", "sm")
        return c

    def route(self, pts, head=True, **k):
        """Straight segments through pts; the arrowhead, if any, goes on the last one."""
        for i in range(len(pts) - 1):
            self.seg(*pts[i], *pts[i + 1], head=head and i == len(pts) - 2, **k)

    def bar_end(self, x1, y1, x2, y2, color=INK, weight=0.75, half=4):
        """A line that ends in a short bar across it: blocks."""
        self.seg(x1, y1, x2, y2, color=color, weight=weight)
        if x1 == x2:
            self.seg(x2 - half, y2, x2 + half, y2, color=color, weight=weight * 1.6)
        else:
            self.seg(x2, y2 - half, x2, y2 + half, color=color, weight=weight * 1.6)

    def words(self, x, y, w, parts, size=T_SMALL, color=INK, align="l", italic=False, h=None, fill=None):
        """A text box sized to its lines."""
        if isinstance(parts, str):
            parts = [(parts, "")]
        n = max(_lines("".join(p for p, _ in parts), w - 1, size), 1)
        tb = self.text(x, y, w, h or (size * 1.25 * n + 1), parts, size, color, align)
        if italic:
            for para in tb.text_frame.paragraphs:
                for r in para.runs:
                    r.font.italic = True
        if fill:
            tb.fill.solid(); tb.fill.fore_color.rgb = RGBColor.from_string(fill)
        return tb

    def glyph(self, cx, cy, ch, color=INK, size=8, bg=None):
        """One character from the glyph font (✓ ✗ ● ◐ ○), centered on (cx, cy)."""
        w, h = size * 1.15, size * 1.3
        tb = self.text(cx - w / 2, cy - h / 2, w, h, [(ch, "")], size, color, align="c", valign="m")
        tb.text_frame.paragraphs[0].runs[0].font.name = GLYPH_FONT
        if bg:
            tb.fill.solid(); tb.fill.fore_color.rgb = RGBColor.from_string(bg)
        return tb

    def mark_text(self, x, y, w, glyph, gcolor, words, size=T_SMALL, color=INK, align="l", h=10):
        """A ✓ or ✗ in its color, then words."""
        tb = self.text(x, y, w, h, [(glyph, ""), (" " + words, "")], size, color, align)
        r = tb.text_frame.paragraphs[0].runs[0]
        r.font.name = GLYPH_FONT; r.font.color.rgb = RGBColor.from_string(gcolor)
        return tb


def legend(f, y, items, x=6, gap=14):
    """One row: [(draw(x, y) -> width, label)]. Swatch first, then its label."""
    for draw, label in items:
        x += draw(x, y) + 4
        f.text(x, y, tw(label, T_SMALL) + 4, 10, label, T_SMALL)
        x += tw(label, T_SMALL) + gap
    return x


def export(f, name):
    """Save the slide and a 300 dpi PNG of it to proposals/out/."""
    os.makedirs(OUT, exist_ok=True)
    pptx = f.save(os.path.join("proposals", "out", name))
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", OUT, pptx], check=True,
                   capture_output=True)
    pdf = pptx[:-5] + ".pdf"
    subprocess.run(["pdftoppm", "-png", "-r", os.environ.get("DPI", "300"), "-singlefile", pdf,
                    os.path.join(OUT, name)], check=True, capture_output=True)
    return pdf


class At2:
    """Drawing calls in local coordinates, offset by (ox, oy), for P's primitives too."""

    def __init__(self, fig, ox, oy):
        self.f, self.ox, self.oy = fig, ox, oy

    def __getattr__(self, name):
        fn, ox, oy = getattr(self.f, name), self.ox, self.oy
        if name in ("seg", "bar_end", "line"):
            return lambda x1, y1, x2, y2, **k: fn(x1 + ox, y1 + oy, x2 + ox, y2 + oy, **k)
        if name in ("route", "path"):
            return lambda pts, **k: fn([(a + ox, b + oy) for a, b in pts], **k)
        return lambda x, y, *a, **k: fn(x + ox, y + oy, *a, **k)


def grid_panels(fig, specs, cols, top, w, head, area, gap_x=12, gap_y=12):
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
        draw(At2(fig, x + (w - bw) / 2, y + head + (area - bh) / 2))
    return top + rows * (head + area) + (rows - 1) * gap_y


# The panel text of the two abstract figures, the same in every proposal.
CONDITION_PANELS = [
    ("a", "Switches it on", "The pathway applies only when C holds. If C is unknown, so is the pathway."),
    ("b", "Switches it off", "The pathway holds for everyone except people for whom C is true."),
    ("c", "Selects the pathway", "One behavior, several pathways, each selected by a value of the same C."),
    ("d", "Reverses the direction", "The same behavior protects one person and harms another."),
    ("e", "Decides reversibility", "Under C, the harm a behavior can lead to cannot be undone."),
    ("f", "Changes the strength", "The same pathway is stronger for one group than for another."),
    ("g", "Changes exposure", "A claim about who comes to be in the situation, not about what the pathway does."),
]
CONNECTION_PANELS = [
    ("a", "Chain", "The impact of one pathway becomes a condition of the next."),
    ("b", "Meet at the impact", "Several pathways reach the same impact and share nothing before it."),
    ("c", "Meet partway", "Pathways join at a step and share the steps after it."),
]


def framework_layout(ellipse_pad=26, impact_w=76):
    """Where the framework's parts go, the same in every proposal that draws it as a loop. Computed from the right:
    the impact is at the right edge, relief sits under the AI's reply, and the person's request is left of that."""
    R = PAGE_W - 6
    L = {"R": R, "iw": impact_w, "ix": R - impact_w}
    L["uw"], L["aw"] = tw("Asks for reassurance") + 10, tw("Reassures the person") + 10
    L["rw"], L["gw"] = tw("relief") + ellipse_pad, tw("urge to ask again") + ellipse_pad
    L["gx"] = L["ix"] - 74 - L["gw"]
    L["rx"] = L["gx"] - 46 - L["rw"]
    L["ax"] = L["rx"] + L["rw"] / 2 - L["aw"] / 2
    L["ux"] = L["ax"] - 20 - L["uw"]
    return L
