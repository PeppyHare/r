"""Lecture 31: LHC and three-step bidiagonalization schematics, and the
operation counts of the three bidiagonalization methods (Fig. 31.1)."""
import numpy as np
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2
from matplotlib.patches import Polygon, Rectangle

M, N = 3.0, 2.0     # schematic matrix is m x n with m/n = 3/2
BW = 0.24           # drawn width of the bidiagonal band
FILL = LIGHT


def outline(ax, x0):
    ax.add_patch(Rectangle((x0, 0), N, M, fill=False, ec=BLACK, lw=1.0, zorder=3))


def band(ax, x0, a, b):
    """Bidiagonal band covering rows/columns a..b (matrix coordinates)."""
    pts = [(a, a), (min(a + BW, N), a), (b, max(b - BW, a)), (b, b)]
    ax.add_patch(Polygon([(x0 + x, y) for x, y in pts], fc=FILL, ec="none"))


def dashed(ax, x0, c0, r0, w, h):
    p = 0.09
    ax.add_patch(Rectangle((x0 + c0 - p, r0 - p), w + 2 * p, h + 2 * p, fill=False,
                           ec=BLACK, lw=0.8, ls=(0, (4, 3)), zorder=4))


def arrow(ax, xa, xb):
    ax.annotate("", xy=(xb, M / 2), xytext=(xa, M / 2),
                arrowprops=dict(arrowstyle="->", color=BLACK, lw=0.9))


def finish(ax, xs, labels):
    for x0, lab in zip(xs, labels):
        outline(ax, x0)
        ax.text(x0 + N / 2, M + 0.2, lab, ha="center", va="top", fontsize=11)
    for xa, xb in zip(xs[:-1], xs[1:]):
        arrow(ax, xa + N + 0.35, xb - 0.35)
    ax.set_aspect("equal")
    ax.set_xlim(xs[0] - 0.2, xs[-1] + N + 0.2)
    ax.set_ylim(M + 0.75, -0.2)     # row index increases downwards
    ax.axis("off")


# ------------------------------------------------------- LHC bidiagonalization
gap = 3.6
xs = [0, gap, 2 * gap]
fig, ax = plt.subplots(figsize=(4.4, 2.0))
ax.add_patch(Rectangle((xs[0], 0), N, M, fc=FILL, ec="none"))
ax.add_patch(Polygon([(xs[1], 0), (xs[1] + N, 0), (xs[1] + N, N)], fc=FILL, ec="none"))
dashed(ax, xs[1], 0, 0, N, N)
band(ax, xs[2], 0, N)
finish(ax, xs, [r"$A$", r"$Q^{\!*}\!A$", r"$U^{\!*}Q^{\!*}\!AV$"])
save(fig, "lec31-lhc-bidiagonalization")

# ------------------------------------------------- three-step bidiagonalization
# QR is applied when the remaining block has aspect ratio (m-k)/(n-k) = 2.
k = 2 * N - M       # = 1 here
xs = [0, gap, 2 * gap, 3 * gap]
fig, ax = plt.subplots(figsize=(5.9, 2.0))
ax.add_patch(Rectangle((xs[0], 0), N, M, fc=FILL, ec="none"))
band(ax, xs[1], 0, k)
ax.add_patch(Rectangle((xs[1] + k, k), N - k, M - k, fc=FILL, ec="none"))
dashed(ax, xs[1], k, k, N - k, M - k)
band(ax, xs[2], 0, k)
ax.add_patch(Polygon([(xs[2] + k, k), (xs[2] + N, k), (xs[2] + N, N)], fc=FILL, ec="none"))
dashed(ax, xs[2], k, k, N - k, N - k)
band(ax, xs[3], 0, N)
finish(ax, xs, [r"$A$", r"$U_1^T\!AV_1$", r"$Q^TU_1^T\!AV_1$", r"$U_2^TQ^TU_1^T\!AV_1V_2$"])
save(fig, "lec31-three-step-bidiagonalization")

# ---------------------------------------------------------------- Figure 31.1
# flops / n^3 as a function of x = m/n, from (31.4), (31.5), (31.6).
x = np.linspace(1, 2.4, 141)
gk = 4 * x - 4 / 3
lhc = 2 * x + 2
x3 = np.linspace(1, 2, 60)
three = 4 * x3 - 4 / 3 - (2 / 3) * (x3 - 1) ** 3
assert abs(three[-1] - 6) < 1e-12 and np.all(three <= np.minimum(4 * x3 - 4 / 3, 2 * x3 + 2) + 1e-12)

fig, ax = plt.subplots(figsize=(5.4, 3.5))
ax.plot(x, gk, color=BLACK, lw=1.0, ls=(0, (5, 3)), label="one-step (Golub–Kahan)")
ax.plot(x, lhc, color=BLACK, lw=1.0, ls=(0, (1.5, 2)), label="two-step (LHC)")
# beyond m/n = 2 the three-step method coincides with LHC
ax.plot(np.r_[x3, 2.4], np.r_[three, 2 * 2.4 + 2], color=ACCENT, lw=1.6,
        label="three-step")
ax.plot([1, 2], [8 / 3, 6], "o", color=ACCENT, ms=4.5, zorder=4, clip_on=False)
ax.set_xlim(1, 2.4)
ax.set_ylim(2, 8.5)
ax.set_xticks([1, 5 / 3, 2])
ax.set_xticklabels(["1", "5/3", "2"])
ax.set_yticks(range(2, 9))
ax.set_xlabel(r"$m/n$")
ax.set_ylabel(r"flops$\,/\,n^3$")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.legend(loc="upper left", fontsize=9, handlelength=2.6)
save(fig, "fig31-1-bidiagonalization-flops")
