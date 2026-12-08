"""A diagram in this style: a gray frame around a group, boxes that say what they hold and who writes them, lines with
right-angle bends, an arrowhead only where direction matters, and one highlighted box. Saves example.pptx next to
this file; upload it to Google Drive as a presentation to edit it in Google Slides.

    python diagrams/example.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from px import DIM, MUTED, caption, deck, line, rect, slide, text  # noqa: E402

p = deck()
s = slide(p)
# A group of boxes in a thin gray frame, labeled with what the group is.
rect(s, 40, 40, 220, 150, outline=DIM, weight=0.5, fill=None)
text(s, 46, 43, 120, 11, [("Worker machine", "")], 7.5, MUTED, valign="t")
rect(s, 60, 70, 180, 40, [("Job runner\n", ""), ("runner.py", "mg")], 8)
rect(s, 60, 130, 180, 40, [("Sampler\n", ""), ("sampler.py", "mg")], 8)
# Lines are straight with right-angle bends, joined on a shared bus; arrowheads show which way data flows.
line(s, 240, 90, 300, 90)
line(s, 240, 150, 300, 150)
line(s, 300, 90, 300, 150)
line(s, 300, 120, 360, 120, arrow=True)
# The highlighted part gets a heavier outline (1.75 pt). Its name is mono, its description serif.
rect(s, 360, 100, 120, 40, [("results.sqlite", "m")], 8, weight=1.75)
text(s, 490, 100, 200, 40, [("One row per job and one per sample, written while the job runs", "")], 7.5)
caption(s, [("Figure 1. ", "b"), ("Both programs on a worker machine write into one results file while a job runs.", "")], 230)
out = os.path.join(HERE, "example.pptx")
p.save(out)
print("saved", out)
