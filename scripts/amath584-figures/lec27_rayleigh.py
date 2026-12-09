"""Lecture 27: Rayleigh quotient on the unit sphere (Fig. 27.1) and the
Rayleigh quotient iteration loop diagram."""
import numpy as np
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2
from matplotlib.patches import Circle, FancyArrowPatch

# ---------------------------------------------------------------- Figure 27.1
# r(x) on the unit sphere in R^3 for the matrix of Example 27.1, drawn in
# orthographic projection.  Level curves of r are shown in grey; the three
# stationary points on the visible hemisphere are the normalized eigenvectors.
A = np.array([[2.0, 1, 1], [1, 3, 1], [1, 1, 4]])
lam, Q = np.linalg.eigh(A)          # ascending: min, saddle, max
lam, Q = lam[::-1], Q[:, ::-1]      # q_1 <-> largest eigenvalue

# View direction: a weighted combination of the eigenvectors so that all three
# lie on the front hemisphere, none too near the limb.
d = Q @ np.array([0.62, 0.55, 0.56])
d /= np.linalg.norm(d)
up = Q[:, 0] - (Q[:, 0] @ d) * d
up /= np.linalg.norm(up)
right = np.cross(up, d)
Rv = np.vstack([right, up, d])      # rows: screen x, screen y, towards viewer

n = 141
u = np.linspace(-1, 1, n)
U, V = np.meshgrid(u, u)
W2 = 1 - U**2 - V**2
W = np.sqrt(np.where(W2 >= 0, W2, np.nan))
X = np.einsum("ij,jkl->ikl", Rv.T, np.array([U, V, W]))
R = np.einsum("ikl,ij,jkl->kl", X, A, X)

fig, ax = plt.subplots(figsize=(3.6, 3.6))
levels = np.linspace(lam[-1], lam[0], 17)[1:-1]
ax.contour(U, V, R, levels=levels, colors=GREY, linewidths=0.6)
ax.add_patch(Circle((0, 0), 1, fill=False, ec=BLACK, lw=1.0))
labels = [r"$q_1$ (max)", r"$q_2$ (saddle)", r"$q_3$ (min)"]
offs = [(0.07, 0.07), (-0.62, 0.09), (0.07, -0.13)]
for j in range(3):
    q = Q[:, j] if Q[:, j] @ d > 0 else -Q[:, j]
    p = Rv @ q
    ax.plot(p[0], p[1], "o", color=BLACK, ms=5, zorder=5)
    ax.text(p[0] + offs[j][0], p[1] + offs[j][1], labels[j], fontsize=10, zorder=6,
            bbox=dict(fc="white", ec="none", pad=1.0))
ax.set_aspect("equal")
ax.set_xlim(-1.05, 1.05)
ax.set_ylim(-1.05, 1.05)
ax.axis("off")
save(fig, "fig27-1-rayleigh-sphere")

# ------------------------------------------------- RQI loop (unnumbered, p. 207)
fig, ax = plt.subplots(figsize=(5.2, 2.2))
r = 1.0
xc = 2.9
for x0, lab in ((-xc, "approximate\n" + r"$\lambda_J$"), (xc, "approximate\n" + r"$q_J$")):
    ax.add_patch(Circle((x0, 0), r, fill=False, ec=BLACK, lw=1.0))
    ax.text(x0, 0, lab, ha="center", va="center", fontsize=10, linespacing=1.4)
dx = np.sqrt(r**2 - 0.72**2)
kw = dict(arrowstyle="-|>", mutation_scale=11, color=BLACK, lw=1.0, shrinkA=0, shrinkB=0)
ax.add_patch(FancyArrowPatch((-xc + dx, 0.72), (xc - dx, 0.72), **kw))
ax.add_patch(FancyArrowPatch((xc - dx, -0.72), (-xc + dx, -0.72), **kw))
ax.text(0, 0.84, "one step of inverse iteration", ha="center", va="bottom", fontsize=10)
ax.text(0, -0.86, "Rayleigh quotient", ha="center", va="top", fontsize=10)
ax.set_aspect("equal")
ax.set_xlim(-xc - r - 0.05, xc + r + 0.05)
ax.set_ylim(-1.25, 1.25)
ax.axis("off")
save(fig, "lec27-rqi-loop")
