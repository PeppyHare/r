"""Lecture 3: unit balls of the p-norms, a weighted 2-norm, and Figure 3.1."""
import numpy as np
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2

FILL = "#e4e4e4"
t = np.linspace(0, 2 * np.pi, 201)


def p_ball(p):
    """Boundary of the unit ball of the p-norm in R^2, as a 2 x N array."""
    c, s = np.cos(t), np.sin(t)
    if np.isinf(p):
        r = 1 / np.maximum(abs(c), abs(s))
    else:
        r = (abs(c) ** p + abs(s) ** p) ** (-1 / p)
    return np.vstack([r * c, r * s])


def cross(ax, cx, cy, hx, hy, lw=0.7):
    ax.plot([cx - hx, cx + hx], [cy, cy], color=BLACK, lw=lw)
    ax.plot([cx, cx], [cy - hy, cy + hy], color=BLACK, lw=lw)


# --- unit balls of (3.2) ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(5.6, 1.7))
for k, (p, name) in enumerate([(1, r"$\|x\|_1$"), (2, r"$\|x\|_2$"), (np.inf, r"$\|x\|_\infty$"),
                               (4, r"$\|x\|_p\ \ (p=4)$")]):
    cx = 3.6 * k
    B = p_ball(p)
    ax.fill(cx + B[0], B[1], fc=FILL, ec=BLACK, lw=1.0)
    cross(ax, cx, 0, 1.5, 1.5)
    ax.text(cx, -1.75, name, ha="center", va="top")
ax.set_aspect("equal")
ax.axis("off")
save(fig, "lec03-unit-balls")

# --- unit ball of a weighted 2-norm (3.4), W = diag(w1, w2) ------------------------------
w = np.array([0.6, 1.5])
fig, ax = plt.subplots(figsize=(2.6, 1.3))
ax.fill(np.cos(t) / w[0], np.sin(t) / w[1], fc=FILL, ec=BLACK, lw=1.0)
cross(ax, 0, 0, 2.1, 1.0)
ax.text(1 / w[0] + 0.08, 0.1, r"$1/w_1$", ha="left", va="bottom", fontsize=9)
ax.text(0.1, 1 / w[1] + 0.05, r"$1/w_2$", ha="left", va="bottom", fontsize=9)
ax.set_aspect("equal")
ax.axis("off")
save(fig, "lec03-weighted-ball")

# --- Figure 3.1: unit balls and their images under A of (3.7) ----------------------------
A = np.array([[1.0, 2.0], [0.0, 2.0]])
U, S, Vt = np.linalg.svd(A)
v1 = Vt[0] * np.sign(Vt[0, 1])           # most amplified unit vector in the 2-norm
assert abs(S[0] - 2.9208) < 1e-4
assert np.abs(A).sum(axis=0).max() == 4 and np.abs(A).sum(axis=1).max() == 3

rows = [
    (1, "1-norm:", np.array([0.0, 1.0]), r"$\|A\|_1 = 4$"),
    (2, "2-norm:", v1, r"$\|A\|_2 \approx %.4f$" % S[0]),
    (np.inf, r"$\infty$-norm:", np.array([1.0, 1.0]), r"$\|A\|_\infty = 3$"),
]
RX, DY = 7.2, 5.1                         # x-offset of the image column, row spacing
e1, e2 = np.array([1.0, 0.0]), np.array([0.0, 1.0])

fig, ax = plt.subplots(figsize=(6.4, 5.0))
for k, (p, name, x, norm) in enumerate(rows):
    cy = -DY * k
    B = p_ball(p)
    AB = A @ B
    cross(ax, 0, cy, 1.6, 1.6)
    cross(ax, RX, cy, 3.4, 2.4)
    ax.plot(B[0], cy + B[1], color=BLACK, lw=1.1)
    ax.plot(RX + AB[0], cy + AB[1], color=BLACK, lw=1.1)
    # the most amplified vector and its image
    Ax = A @ x
    ax.plot([0, x[0]], [cy, cy + x[1]], color=ACCENT2, lw=1.1, ls="--")
    ax.plot([RX, RX + Ax[0]], [cy, cy + Ax[1]], color=ACCENT2, lw=1.1, ls="--")
    # e1 (open circle) and e2 (filled dot), and their images
    Ae1, Ae2 = A @ e1, A @ e2
    ax.plot([e2[0], RX + Ae2[0]], [cy + e2[1], cy + Ae2[1]], "o", color=BLACK, ms=4)
    ax.plot([e1[0], RX + Ae1[0]], [cy + e1[1], cy + Ae1[1]], "o", mfc="white", mec=BLACK, ms=4)
    ax.annotate("", xy=(3.5, cy), xytext=(2.3, cy),
                arrowprops=dict(arrowstyle="->", color=BLACK, lw=0.9))
    ax.text(2.9, cy + 0.2, r"$A$", ha="center", va="bottom")
    ax.text(-4.9, cy, name, ha="left", va="center")
    ax.text(RX + 4.0, cy, norm, ha="left", va="center")
    if k == 0:
        fs = 8.5
        ax.text(0.15, 1.1, r"$(0,1)^{\ast}$", ha="left", va="bottom", fontsize=fs)
        ax.text(1.1, -0.15, r"$(1,0)^{\ast}$", ha="left", va="top", fontsize=fs)
        ax.text(RX + 2.15, 2.05, r"$(2,2)^{\ast}$", ha="left", va="bottom", fontsize=fs)
        ax.text(RX + 1.1, -0.15, r"$(1,0)^{\ast}$", ha="left", va="top", fontsize=fs)
ax.set_xlim(-5.0, RX + 7.6)
ax.set_aspect("equal")
ax.axis("off")
save(fig, "fig03-1-induced-norms")
