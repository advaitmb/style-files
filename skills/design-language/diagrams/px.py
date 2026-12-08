"""Diagram helpers on python-pptx (rules: SKILL.md, Diagrams). Units are points; the page is 720 x 405 (16:9)."""
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

INK, MUTED, DIM, FAINT, WHITE = '1a1a1a', '5c5c5c', '9b9b9b', 'cfcfcf', 'ffffff'
SERIF, MONO = "Source Serif 4", "IBM Plex Mono"
ALIGN = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}
VALIGN = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}

def deck():
    p = Presentation()
    p.slide_width, p.slide_height = Pt(720), Pt(405)
    return p

def slide(p):
    return p.slides.add_slide(p.slide_layouts[6])

def _runs(tf, parts, size, color, align, mono_delta=0.5):
    """parts: [(text, kind)]; kind letters: m mono, b bold, u underline, g muted gray. '\n' starts a paragraph."""
    tf.word_wrap = True
    first = True
    para = tf.paragraphs[0]
    para.alignment = ALIGN[align]
    for text, kind in parts:
        chunks = text.split("\n")
        for i, chunk in enumerate(chunks):
            if i > 0:
                para = tf.add_paragraph(); para.alignment = ALIGN[align]
            if not chunk:
                continue
            r = para.add_run(); r.text = chunk
            f = r.font
            mono = "m" in kind
            f.name = MONO if mono else SERIF
            f.size = Pt(size - mono_delta if mono else size)
            f.bold = "b" in kind
            f.underline = "u" in kind
            f.color.rgb = RGBColor.from_string(MUTED if "g" in kind else color)

def _frame(tf, valign, inset):
    tf.vertical_anchor = VALIGN[valign]
    tf.margin_left = tf.margin_right = Pt(inset[0]); tf.margin_top = tf.margin_bottom = Pt(inset[1])

def rect(s, x, y, w, h, parts=(), size=7.5, outline=INK, weight=0.75, fill=WHITE, align="c", valign="m", color=INK, inset=(4, 1), dash=False):
    sh = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Pt(x), Pt(y), Pt(w), Pt(h))
    sh.shadow.inherit = False
    if fill: sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(fill)
    else: sh.fill.background()
    sh.line.color.rgb = RGBColor.from_string(outline); sh.line.width = Pt(weight)
    if dash:
        from pptx.enum.dml import MSO_LINE
        sh.line.dash_style = MSO_LINE.DASH
    tf = sh.text_frame; _frame(tf, valign, inset)
    if parts: _runs(tf, parts, size, color, align)
    return sh

def text(s, x, y, w, h, parts, size=7.5, color=INK, align="l", valign="m", inset=(0, 0)):
    tb = s.shapes.add_textbox(Pt(x), Pt(y), Pt(w), Pt(h))
    tf = tb.text_frame; _frame(tf, valign, inset)
    _runs(tf, parts, size, color, align)
    return tb

def line(s, x1, y1, x2, y2, color=INK, weight=0.75, arrow=False):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Pt(x1), Pt(y1), Pt(x2), Pt(y2))
    c.line.color.rgb = RGBColor.from_string(color); c.line.width = Pt(weight)
    if arrow:
        ln = c.line._get_or_add_ln()
        tail = etree.SubElement(ln, qn("a:tailEnd")); tail.set("type", "triangle"); tail.set("w", "sm"); tail.set("len", "sm")
    return c

def caption(s, parts, y, h=40):
    return text(s, 24, y, 672, h, parts, size=12, valign="t")
