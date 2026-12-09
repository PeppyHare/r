"""Lecture 10: Householder reflections (Figures 10.1 and 10.2)."""
import numpy as np
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2

x = np.array([0.75, 1.0])
nx = np.linalg.norm(x)
e1 = np.array([1.0, 0.0])


def base(ax):
    ax.set_aspect("equal")
    ax.axis("off")
    ax.plot([-1.6, 1.6], [0, 0], color=BLACK, lw=0.8)
    ax.plot([0, 0], [-1.05, 1.15], color=BLACK, lw=0.8)


def right_angle(ax, p, u, w, s=0.08):
    """Right-angle mark at p between unit directions u and w."""
    q = np.array([p + s * u, p + s * u + s * w, p + s * w])
    ax.plot(q[:, 0], q[:, 1], color=BLACK, lw=0.7)


def hyperplane(ax, target, label, label_t, off, color):
    """Dashed line through 0 orthogonal to v = target - x; arrow from x to target."""
    v = target - x
    d = np.array([-v[1], v[0]]) / np.linalg.norm(v)      # direction of H
    if d[0] < 0:
        d = -d
    t = np.array([-1.0, 1.0])[:, None] * (1.5 / max(abs(d[0]) / 1.6, abs(d[1]) / 1.1) / 1.5)
    seg = t * d
    ax.plot(seg[:, 0], seg[:, 1], color=color, ls="--", lw=1.0)
    ax.annotate("", xy=target, xytext=x,
                arrowprops=dict(arrowstyle="-|>", color=BLACK, lw=1.0, shrinkA=0, shrinkB=0))
    mid = (x + target) / 2
    right_angle(ax, mid, -v / np.linalg.norm(v), np.sign(mid @ d) * -d)
    ax.text(*(label_t * d + off), label, color=color, ha="center", va="center")
    ax.plot(*target, "o", color=BLACK, ms=3.5)


# Figure 10.1
fig, ax = plt.subplots(figsize=(4.6, 3.2))
base(ax)
hyperplane(ax, nx * e1, r"$H$", -1.0, np.array([0.06, -0.14]), ACCENT)
ax.plot(*x, "o", color=BLACK, ms=3.5)
ax.text(x[0], x[1] + 0.07, r"$x$", ha="center", va="bottom")
ax.text(nx, -0.08, r"$Fx=\|x\|e_1$", ha="center", va="top")
ax.text(1.09, 0.42, r"$v$", ha="left", va="center")
save(fig, "fig10-1-householder-reflection")

# Figure 10.2
fig, ax = plt.subplots(figsize=(4.9, 3.4))
base(ax)
hyperplane(ax, nx * e1, r"$H^+$", -1.0, np.array([0.06, -0.15]), ACCENT)
hyperplane(ax, -nx * e1, r"$H^-$", 0.85, np.array([0.17, 0.02]), ACCENT2)
ax.plot(*x, "o", color=BLACK, ms=3.5)
ax.text(x[0], x[1] + 0.07, r"$x$", ha="center", va="bottom")
ax.text(nx, -0.08, r"$+\|x\|e_1$", ha="center", va="top")
ax.text(-nx, -0.08, r"$-\|x\|e_1$", ha="center", va="top")
ax.text(1.17, 0.34, r"$+\|x\|e_1-x$", ha="left", va="center")
ax.text(-0.50, 0.58, r"$-\|x\|e_1-x$", ha="right", va="center")
save(fig, "fig10-2-two-reflections")
