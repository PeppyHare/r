"""Lecture 30: eigenvalue interlacing (Fig. 30.1), the divide-and-conquer
splitting (30.10), and the secular function (Fig. 30.2)."""
import numpy as np
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2
from matplotlib.patches import Rectangle

# ---------------------------------------------------------------- Figure 30.1
# Eigenvalues of the leading principal submatrices of the 4x4 tridiagonal
# example used in the text for Sturm sequences.
A = np.array([[1.0, 1, 0, 0], [1, 0, 1, 0], [0, 1, 2, 1], [0, 0, 1, -1]])
fig, ax = plt.subplots(figsize=(5.4, 2.3))
xl = (-2.4, 3.4)
for k in range(1, 5):
    y = -k
    ev = np.linalg.eigvalsh(A[:k, :k])
    ax.plot(xl, [y, y], color=BLACK, lw=0.8)
    for e in ev:
        ax.plot([e, e], [y, y - 1.25], color=GREY, lw=0.8, ls=(0, (4, 3)))
    ax.plot(ev, np.full(k, y), "o", color=BLACK, ms=4.5, zorder=3)
    ax.text(xl[0] - 0.15, y, r"$A^{(%d)}$" % k, ha="right", va="center", fontsize=11)
ax.set_xlim(xl[0] - 0.6, xl[1])
ax.set_ylim(-5.45, -0.6)
ax.set_yticks([])
ax.set_xticks([-2, -1, 0, 1, 2, 3])
for s in ("left", "right", "top"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_bounds(*xl)
save(fig, "fig30-1-interlacing")

# ------------------------------------------------- splitting (30.10), unnumbered
fig, ax = plt.subplots(figsize=(6.4, 1.9))
S = 2.0           # side of each matrix
h = S / 2         # split position (n = m/2 in the sketch)
e = 0.22          # offset of the beta entries from the split lines


def frame(x0, shade):
    if shade:
        ax.add_patch(Rectangle((x0, 0), h, h, fc=LIGHT, ec="none"))
        ax.add_patch(Rectangle((x0 + h, h), h, h, fc=LIGHT, ec="none"))
    ax.add_patch(Rectangle((x0, 0), S, S, fill=False, ec=BLACK, lw=1.0))
    ax.plot([x0, x0 + S], [h, h], color=BLACK, lw=0.8)
    ax.plot([x0 + h, x0 + h], [0, S], color=BLACK, lw=0.8)


def t(x, y, s, fs=11):
    ax.text(x, y, s, ha="center", va="center", fontsize=fs)


x1, x2, x3 = 0.0, 2.75, 5.5
frame(x1, True)
t(x1 + h / 2, h / 2, r"$T_1$", 13)
t(x1 + 1.5 * h, 1.5 * h, r"$T_2$", 13)
t(x1 + h + e, h - e, r"$\beta$")
t(x1 + h - e, h + e, r"$\beta$")
frame(x2, True)
t(x2 + h / 2, h / 2, r"$\hat{T}_1$", 13)
t(x2 + 1.5 * h, 1.5 * h, r"$\hat{T}_2$", 13)
frame(x3, False)
for sx in (-e, e):
    for sy in (-e, e):
        t(x3 + h + sx, h + sy, r"$\beta$")
t(x1 - 0.42, h, r"$T\ =$", 13)
t((x1 + S + x2) / 2, h, r"$=$", 13)
t((x2 + S + x3) / 2, h, r"$+$", 13)
ax.set_aspect("equal")
ax.set_xlim(-0.85, x3 + S + 0.05)
ax.set_ylim(S + 0.05, -0.05)   # row index increases downwards
ax.axis("off")
save(fig, "lec30-dc-splitting")

# ---------------------------------------------------------------- Figure 30.2
# Secular function f(lambda) = 1 + sum_j w_j^2 / (d_j - lambda), dimension 4.
d = np.array([1.0, 2.0, 2.8, 4.2])
w = np.array([0.55, 0.65, 0.6, 0.8])
roots = np.linalg.eigvalsh(np.diag(d) + np.outer(w, w))


def f(x):
    return 1 + np.sum(w**2 / (d - x[:, None]), axis=1)


assert np.all(np.abs(f(roots)) < 1e-9)
assert np.all(roots[:-1] < d[1:]) and np.all(roots > d)

xl, yl = (-0.6, 7.0), (-5.0, 5.0)
fig, ax = plt.subplots(figsize=(5.4, 2.9))
ax.axhline(0, color=BLACK, lw=0.8)
ax.axhline(1, color=LIGHT, lw=0.8, ls=(0, (4, 3)))
edges = np.concatenate([[xl[0]], d, [xl[1]]])
for a, b in zip(edges[:-1], edges[1:]):
    # cluster points near the poles so each branch is smooth with few points
    s = 0.5 * (1 - np.cos(np.linspace(0, np.pi, 90)))
    x = a + (b - a) * s[1:-1]
    y = f(x)
    keep = (y > yl[0] - 3) & (y < yl[1] + 3)
    ax.plot(x[keep], y[keep], color=BLACK, lw=1.2)
for j, dj in enumerate(d):
    ax.axvline(dj, color=GREY, lw=0.8, ls=":")
    ax.text(dj - 0.08, -0.75, r"$d_%d$" % (j + 1), ha="right", va="center", fontsize=11)
ax.plot(roots, np.zeros(4), "o", color=BLACK, ms=4.5, zorder=4)
ax.text(xl[1] + 0.1, 0, r"$\lambda$", ha="left", va="center", fontsize=12)
ax.text(xl[1] - 0.05, 1.2, r"$f = 1$", ha="right", va="bottom", fontsize=9, color=GREY)
ax.text(xl[0] + 0.05, 4.2, r"$f(\lambda)$", ha="left", va="center", fontsize=11)
ax.set_xlim(*xl)
ax.set_ylim(*yl)
ax.axis("off")
save(fig, "fig30-2-secular-function")
