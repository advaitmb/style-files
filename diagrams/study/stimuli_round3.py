"""Study images for round 3, from the six final figures' PDFs in diagrams/: full size (300 dpi), a glance version at
50 dpi (shapes, fills and lines can be seen, 7 pt words mostly cannot), and each in grayscale and in a deuteranopia
simulation (stimuli.py has the matrix).

  python3 stimuli_round3.py OUTDIR
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image

from stimuli import DEUTAN, lin, srgb

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..")
FIGS = ["framework", "propositions", "pathway_shapes", "pathway_connections", "conditions", "worked_example"]


def variants(png):
    im = Image.open(png).convert("RGB")
    stem = png[:-4]
    im.convert("L").save(stem + "_gray.png")
    a = lin(np.asarray(im, dtype=np.float64) / 255)
    Image.fromarray((srgb(a @ DEUTAN.T) * 255).round().astype(np.uint8)).save(stem + "_deutan.png")


def main(out):
    os.makedirs(out, exist_ok=True)
    for fig in FIGS:
        pdf = os.path.join(SRC, f"{fig}.pdf")
        full = os.path.join(out, fig)
        subprocess.run(["pdftoppm", "-png", "-r", "300", "-singlefile", pdf, full], check=True)
        subprocess.run(["pdftoppm", "-png", "-r", "50", "-singlefile", pdf, full + "_glance"], check=True)
        variants(full + ".png")
        variants(full + "_glance.png")


if __name__ == "__main__":
    main(sys.argv[1])
