"""Study images for round 2, from the proposals' PDFs: full size (300 dpi), grayscale, and a glance version at 50 dpi
where the 7 pt text cannot be read but shapes, fills and lines can. Also a deuteranopia simulation for checking.

  python3 stimuli.py OUTDIR
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "proposals", "out")
SYSTEMS = {"ink": "X", "color": "Y", "grid": "Z"}  # neutral names for the readers
FIGS = ["framework", "conditions", "connections"]
# Machado, Oliveira and Fernandes (2009), deuteranopia at severity 1, applied to linear RGB.
DEUTAN = np.array([[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]])


def lin(c):
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def srgb(c):
    c = np.clip(c, 0, 1)
    return np.where(c <= 0.0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - 0.055)


def main(out):
    for sysname, letter in SYSTEMS.items():
        d = os.path.join(out, letter)
        os.makedirs(d, exist_ok=True)
        for fig in FIGS:
            pdf = os.path.join(SRC, f"{sysname}_{fig}.pdf")
            full = os.path.join(d, fig)
            subprocess.run(["pdftoppm", "-png", "-r", "300", "-singlefile", pdf, full], check=True)
            subprocess.run(["pdftoppm", "-png", "-r", "50", "-singlefile", pdf, full + "_glance"], check=True)
            im = Image.open(full + ".png").convert("RGB")
            im.convert("L").save(full + "_gray.png")
            a = lin(np.asarray(im, dtype=np.float64) / 255)
            Image.fromarray((srgb(a @ DEUTAN.T) * 255).round().astype(np.uint8)).save(full + "_deutan.png")


if __name__ == "__main__":
    main(sys.argv[1])
