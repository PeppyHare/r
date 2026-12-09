"""Lecture 12: Wilkinson's polynomial under random coefficient perturbations (Figure 12.1)."""
import numpy as np
from matplotlib.path import Path
from matplotlib.patches import PathPatch
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2

# Exact integer coefficients of p(x) = prod_{i=1}^{20} (x - i), highest degree first.
coef = [1]
for i in range(1, 21):
    coef = [a - i * b for a, b in zip(coef + [0], [0] + coef)]
a = np.array([float(c) for c in coef])

rng = np.random.default_rng(584)
roots = []
for trial in range(100):
    r = rng.standard_normal(21)
    r[0] = 0.0                       # the leading coefficient 1 is not perturbed
    roots.append(np.roots(a * (1 + 1e-10 * r)))
z = np.concatenate(roots)
# (Checked against 60-digit arithmetic: np.roots gets these perturbed roots right to ~1e-4,
# so the cloud is the effect of the 1e-10 perturbations, not of the root-finder.)
print("max |Im|: %.2f;  smallest root index with |Im| > 0.1: %.1f"
      % (np.abs(z.imag).max(), z.real[np.abs(z.imag) > 0.1].min()))

# One dot per distinct plotted position (the unmoved small roots collapse to a single dot),
# drawn as a single compound path of very short round-capped strokes to keep the SVG small.
pts = np.unique(np.round(np.column_stack([z.real, z.imag]) / 0.03).astype(int), axis=0) * 0.03
print("distinct dots:", len(pts))
h = 0.004
verts = np.empty((2 * len(pts), 2))
verts[0::2] = pts - [h, 0]
verts[1::2] = pts + [h, 0]
codes = np.tile([Path.MOVETO, Path.LINETO], len(pts))

fig, ax = plt.subplots(figsize=(6.0, 3.3))
ax.set_aspect("equal")
ax.axis("off")
ax.plot([-0.8, 24.5], [0, 0], color=BLACK, lw=0.7)
ax.plot([0, 0], [-6, 6], color=BLACK, lw=0.7)
ax.add_patch(PathPatch(Path(verts, codes), fill=False, edgecolor=ACCENT, lw=1.3, capstyle="round"))
ax.plot(np.arange(1, 21), np.zeros(20), "o", color=BLACK, ms=4)
for k in (1, 5, 10, 15, 20):
    ax.text(k, -0.55, str(k), ha="center", va="top", fontsize=8,
            bbox=dict(fc="white", ec="none", pad=0.6))
ax.set_xlim(-1, 25)
ax.set_ylim(-6.2, 6.2)
save(fig, "fig12-1-wilkinson")
