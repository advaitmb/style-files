"""A chart in this style: many runs in light gray, the few that cross a limit in black, the limit as a dashed line,
and one value labeled on its mark. Saves example.pdf (paper) and example.svg (page) next to this file.

    python charts/example.py
"""
import os
import random

import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
plt.style.use(os.path.join(HERE, "..", "style", "design.mplstyle"))

FAINT, INK = "#cfcfcf", "#1a1a1a"
rng = random.Random(1)
runs = [(rng.uniform(0.5, 30), rng.lognormvariate(0, 0.6)) for _ in range(120)]
limit = 3.0

fig, ax = plt.subplots()
for faded in (True, False):
    pts = [(t, m) for t, m in runs if (m <= limit) == faded]
    ax.scatter([t for t, _ in pts], [m for _, m in pts], s=6, color=FAINT if faded else INK, linewidths=0, zorder=2 if faded else 3)
ax.axhline(limit, color=INK, linewidth=0.5, linestyle=(0, (4, 3)), zorder=1)
ax.text(30, limit, "Memory Limit", ha="right", va="bottom", fontsize=7)
t, m = max(runs, key=lambda r: r[1])
ax.annotate(f"{m:.3g} GiB", (t, m), xytext=(4, 0), textcoords="offset points", va="center", fontsize=7)
ax.set_xlabel("Run Time (min)")
ax.set_ylabel("Peak Memory Use (GiB)")
ax.set_title("a")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(HERE, f"example.{ext}"))
print("saved", os.path.join(HERE, "example.pdf"), os.path.join(HERE, "example.svg"))
