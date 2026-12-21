"""Shared helpers for the paper's figures: the design language (skills/design-language) at ACM print size.

Each figure is drawn at its printed size. The slide is 506 pt wide, the text width of the acmart template, so a figure
placed with width=\\linewidth prints at 1:1 and the 7 pt minimum for figure text holds on paper. Text is set in the
template's fonts, Linux Libertine O and Inconsolata, in place of the design language's Source Serif 4 and IBM Plex Mono.

Contrast (WCAG): text is ink #1a1a1a (17.4:1) or secondary gray #5c5c5c (6.7:1, 5.7:1 on the time band). Tableau
colors appear only on outlines and marks, which need 3:1: purple 3.4:1, brown 4.1:1, red 3.7:1, green 3.2:1.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "skills", "design-language", "diagrams"))
import px  # noqa: E402
from pptx import Presentation  # noqa: E402
from pptx.dml.color import RGBColor  # noqa: E402
from pptx.enum.dml import MSO_LINE  # noqa: E402
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE  # noqa: E402
from pptx.oxml.ns import qn  # noqa: E402
from pptx.util import Pt  # noqa: E402
from lxml import etree  # noqa: E402

px.SERIF, px.MONO = "Linux Libertine O", "Inconsolata"
GLYPH_FONT = "DejaVu Sans"  # Libertine has no ✓ or ✗

INK, MUTED, WHITE = px.INK, px.MUTED, px.WHITE
BAND = "ececea"
# Fixed colors (COLORS.md): harm, benefit, condition, evidence.
RED, GREEN, PURPLE, BROWN = "e15759", "59a14f", "b07aa1", "9c755f"

PAGE_W = 506
T_TITLE, T_BODY, T_SMALL = 8.5, 7.5, 7      # pt at print size
AW, AH = 15, 13                             # actor box (U, A, B)
OH = 15                                     # outcome box height

_FONT_FILES = {False: "LinLibertine_R.otf", True: "LinLibertine_RB.otf"}
_fonts = {}


def tw(s, size=T_BODY, bold=False):
    """Width of a string in points, measured with the installed Libertine."""
    from PIL import ImageFont
    key = (bold,)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(os.path.expanduser("~/.local/share/fonts/" + _FONT_FILES[bold]), 100)
    return _fonts[key].getlength(s) * size / 100


class Fig:
    def __init__(self, height):
        self.p = Presentation()
        self.p.slide_width, self.p.slide_height = Pt(PAGE_W), Pt(height)
        self.s = self.p.slides.add_slide(self.p.slide_layouts[6])

    # --- primitives -----------------------------------------------------------------------------------------------
    def shape(self, kind, x, y, w, h, parts=(), size=T_BODY, outline=INK, weight=0.75, fill=WHITE, align="c",
              valign="m", color=INK, inset=(3, 1), dash=False):
        sh = self.s.shapes.add_shape(kind, Pt(x), Pt(y), Pt(w), Pt(h))
        if fill:
            sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(fill)
        else:
            sh.fill.background()
        if outline:
            sh.line.color.rgb = RGBColor.from_string(outline); sh.line.width = Pt(weight)
            if dash:
                sh.line.dash_style = MSO_LINE.DASH
        else:
            sh.line.fill.background()
        tf = sh.text_frame
        px._frame(tf, valign, inset)
        if parts:
            px._runs(tf, parts, size, color, align)
        return sh

    def rect(self, x, y, w, h, parts=(), **k):
        return self.shape(MSO_SHAPE.RECTANGLE, x, y, w, h, parts, **k)

    def oval(self, x, y, w, h, parts=(), **k):
        return self.shape(MSO_SHAPE.OVAL, x, y, w, h, parts, **k)

    def text(self, x, y, w, h, parts, size=T_BODY, color=INK, align="l", valign="t"):
        if isinstance(parts, str):
            parts = [(parts, "")]
        return px.text(self.s, x, y, w, h, parts, size, color, align, valign)

    def line(self, x1, y1, x2, y2, color=INK, weight=0.75, arrow=False, dash=False):
        c = self.s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Pt(x1), Pt(y1), Pt(x2), Pt(y2))
        c.line.color.rgb = RGBColor.from_string(color); c.line.width = Pt(weight)
        if dash:
            c.line.dash_style = MSO_LINE.DASH
        if arrow:
            ln = c.line._get_or_add_ln()
            t = etree.SubElement(ln, qn("a:tailEnd")); t.set("type", "triangle"); t.set("w", "sm"); t.set("len", "sm")
        return c

    def path(self, pts, arrow=True, **k):
        """Straight segments with right-angle bends; the arrowhead goes on the last segment."""
        for i in range(len(pts) - 1):
            self.line(*pts[i], *pts[i + 1], arrow=arrow and i == len(pts) - 2, **k)

    # --- parts of the framework -------------------------------------------------------------------------------------
    def actor(self, x, y, name="A", dash=False, w=AW):
        """A behavior: U (the person), A (the AI system) or B (either). Names are in the mono face."""
        return self.rect(x, y, w, AH, [(name, "m")], size=8, dash=dash, inset=(1, 0))

    def box(self, x, y, label, w=None, h=OH, weight=0.75, size=T_BODY):
        w = w or tw(label, size) + 10
        return self.rect(x, y, w, h, [(label, "")], size=size, weight=weight)

    def marked(self, x, y, label, mark, w=None, h=OH, weight=1):
        """An impact with a direction: ✗ harmful in red, ✓ beneficial or protective in green. The words stay ink."""
        glyph, color = {"harm": ("✗", RED), "good": ("✓", GREEN)}[mark]
        w = w or tw(label) + 18
        sh = self.rect(x, y, w, h, [(glyph, ""), (" " + label, "")], outline=color, weight=weight)
        r = sh.text_frame.paragraphs[0].runs[0]
        r.font.name = GLYPH_FONT; r.font.color.rgb = RGBColor.from_string(color)
        return sh

    def cond(self, x, y, label="C", w=None, h=AH):
        """A condition: a fact about the person or situation, outlined in purple."""
        w = w or max(AW, tw(label) + 8)
        return self.rect(x, y, w, h, [(label, "")], outline=PURPLE, weight=1, inset=(1, 0))

    def state(self, x, y, label="state", w=None, h=OH):
        """A state of the person, drawn as an ellipse."""
        w = w or tw(label) + 16
        return self.oval(x, y, w, h, [(label, "")], outline=MUTED, inset=(0, 0))

    def tag(self, x, y, label, w=None, h=11):
        """Evidence for a part of a claim, outlined in brown."""
        w = w or tw(label, T_SMALL) + 8
        return self.rect(x, y, w, h, [(label, "")], size=T_SMALL, outline=BROWN, weight=0.75, inset=(1, 0))

    def frame(self, x, y, w, h, label=None, dash=False, outline=MUTED, weight=0.5, size=T_SMALL):
        self.rect(x, y, w, h, outline=outline, weight=weight, fill=None, dash=dash)
        if label:
            self.text(x + 4, y + 2, w - 8, 9, label, size, MUTED)

    def header(self, x, y, w, letter, title, desc=None):
        self.text(x, y, w, 11, [(letter + ".  ", "b"), (title, "b")], T_TITLE)
        if desc:
            self.text(x, y + 12, w, 30, desc, T_BODY, MUTED)

    # --- output --------------------------------------------------------------------------------------------------
    def save(self, name):
        for sh in self.s.shapes:  # the theme style draws a drop shadow in some renderers; the rules allow none
            st = sh._element.find(qn("p:style"))
            if st is not None:
                sh._element.remove(st)
        out = os.path.join(HERE, name + ".pptx")
        self.p.save(out)
        return out


def export(pptx_path):
    """PDF for the paper and SVG for a page, both from the one slide; a PNG preview goes to $PREVIEW_DIR if set."""
    d = os.path.dirname(pptx_path)
    for fmt in ("pdf", "svg"):
        subprocess.run(["soffice", "--headless", "--convert-to", fmt, "--outdir", d, pptx_path],
                       check=True, capture_output=True)
    prev = os.environ.get("PREVIEW_DIR")
    if prev:
        base = os.path.splitext(os.path.basename(pptx_path))[0]
        subprocess.run(["pdftoppm", "-png", "-r", "300", "-singlefile", pptx_path[:-5] + ".pdf",
                        os.path.join(prev, base)], check=True, capture_output=True)


class At:
    """The same drawing calls in local coordinates, offset by (ox, oy)."""

    def __init__(self, fig, ox, oy):
        self.f, self.ox, self.oy = fig, ox, oy

    def __getattr__(self, name):
        fn = getattr(self.f, name)
        if name == "line":
            return lambda x1, y1, x2, y2, **k: fn(x1 + self.ox, y1 + self.oy, x2 + self.ox, y2 + self.oy, **k)
        if name == "path":
            return lambda pts, **k: fn([(a + self.ox, b + self.oy) for a, b in pts], **k)
        return lambda x, y, *a, **k: fn(x + self.ox, y + self.oy, *a, **k)


def panels(fig, specs, cols, top, w, head, area, gap_x=16, gap_y=14, left=None, center_last_row=True):
    """Lay out panels on a grid. specs: [(letter, title, desc, bw, bh, draw)], where draw(at) draws in a bw x bh box
    that is centered, both ways, in the area under the header. Returns the bottom edge."""
    n = len(specs)
    rows = (n + cols - 1) // cols
    left = (PAGE_W - cols * w - (cols - 1) * gap_x) / 2 if left is None else left
    for i, (letter, title, desc, bw, bh, draw) in enumerate(specs):
        r, c = divmod(i, cols)
        in_row = min(cols, n - r * cols)
        x0 = left + ((cols - in_row) * (w + gap_x) / 2 if center_last_row else 0)
        x = x0 + c * (w + gap_x)
        y = top + r * (head + area + gap_y)
        fig.header(x, y, w, letter, title, desc)
        draw(At(fig, x + (w - bw) / 2, y + head + (area - bh) / 2))
    return top + rows * (head + area) + (rows - 1) * gap_y


def card(f, x, y, w, h, label=None, body=None, note=None, outline=INK, weight=0.75, mark=None, pad=5):
    """A box that says what it holds: a small gray label, the body in ink, and an optional gray note.
    mark adds ✗ (harm) or ✓ (good) before the label, in the impact's color."""
    f.rect(x, y, w, h, outline=outline, weight=weight)
    cy = y + pad - 1
    if label:
        if mark:
            glyph, color = {"harm": ("✗", RED), "good": ("✓", GREEN)}[mark]
            tb = f.text(x + pad, cy, w - 2 * pad, 9, [(glyph, ""), (" " + label, "")], T_SMALL, MUTED)
            r = tb.text_frame.paragraphs[0].runs[0]
            r.font.name = GLYPH_FONT; r.font.color.rgb = RGBColor.from_string(color)
        else:
            f.text(x + pad, cy, w - 2 * pad, 9, label, T_SMALL, MUTED)
        cy += 9.5
    if body:
        lines = _lines(body, w - 2 * pad - 2)
        f.text(x + pad, cy, w - 2 * pad, 9.2 * lines, body, T_BODY)
        cy += 9.2 * lines + 1
    if note:
        f.text(x + pad, cy, w - 2 * pad, 8.6 * _lines(note, w - 2 * pad - 2, T_SMALL), note, T_SMALL, MUTED)


def _lines(s, width, size=T_BODY):
    n, cur = 1, ""
    for word in s.split():
        t = (cur + " " + word).strip()
        if tw(t, size) > width and cur:
            n += 1; cur = word
        else:
            cur = t
    return n


# --- Tokens named in diagrams/TOKENS.md that the drawing calls above don't already cover --------------------------
def region_label(f, x, y, w, label, align="l"):
    """The name of a region of a figure, such as "In the transcript": bold 7.5 pt ink."""
    f.text(x, y, w, 10, [(label, "b")], T_BODY, INK, align=align)


def boundary(f, x1, y1, x2, y2, label=None, label_at=None, align="r"):
    """The transcript boundary: a dashed ink line, labeled in 7 pt ink."""
    f.line(x1, y1, x2, y2, dash=True)
    if label:
        lx, ly, lw = label_at
        f.text(lx, ly, lw, 9, label, T_SMALL, INK, align=align)


def one_pathway(f, x, y, w, h):
    """Steps that belong to one pathway only: a dashed secondary-gray frame."""
    f.frame(x, y, w, h, dash=True)


def pathway(f, x, y, w, h, label="Pathway", weight=0.75):
    """A pathway, a hypothesis: an ink frame labeled with its name."""
    f.frame(x, y, w, h, label, outline=INK, weight=weight)


def condition_frame(f, x, y, w, h):
    """A condition that applies to everything inside it: a purple frame."""
    f.rect(x, y, w, h, outline=PURPLE, weight=1, fill=None)
