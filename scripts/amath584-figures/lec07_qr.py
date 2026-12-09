"""Lecture 7: full / reduced QR schematics and Figure 7.1 (Legendre polynomials)."""
import numpy as np
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2

FILL = "#e4e4e4"
M, N, GAP = 3.0, 2.0, 0.5                # block heights/widths for an m x n matrix, m >= n


def block(ax, x, rows, cols, label, triangular=False):
    """Draw a rows x cols block with its top edge at y = 0; return the x of its right edge."""
    if triangular:                       # grey upper triangle of the top square
        ax.fill([x, x + cols, x + cols], [0, 0, -cols], fc=FILL, ec="none")
    ax.add_patch(plt.Rectangle((x, -rows), cols, rows, fc="none" if triangular else FILL,
                               ec=BLACK, lw=1.0))
    ax.text(x + cols / 2, -M - 0.3, label, ha="center", va="top", fontsize=11)
    return x + cols


def dashed(ax, x0, y0, w, h):
    ax.add_patch(plt.Rectangle((x0, y0), w, h, fill=False, ec=BLACK, lw=1.0, ls=(0, (4, 3))))


def schematic(ax, x, full):
    x0 = x
    x = block(ax, x, M, N, r"$A$")
    ax.text(x + 0.6, -M / 2, r"$=$", ha="center", va="center", fontsize=12)
    x += 1.2
    if full:
        xq = x
        x = block(ax, x, M, M, r"$Q$")
        dashed(ax, xq + N, -M - 0.12, M - N + 0.12, M + 0.24)
        xr = x + GAP
        x = block(ax, xr, M, N, r"$R$", triangular=True)
        ax.plot([xr, x], [-N, -N], color=BLACK, lw=0.6)
        dashed(ax, xr - 0.12, -M - 0.12, N + 0.24, M - N + 0.12)
        title = r"Full QR factorization ($m \geq n$)"
    else:
        x = block(ax, x, M, N, r"$\hat{Q}$")
        x = block(ax, x + GAP, N, N, r"$\hat{R}$", triangular=True)
        title = r"Reduced QR factorization ($m \geq n$)"
    ax.text((x0 + x) / 2, 0.45, title, ha="center", va="bottom", fontsize=9.5)
    return x


fig, ax = plt.subplots(figsize=(6.8, 2.1))
x = schematic(ax, 0, True)
schematic(ax, x + 2.4, False)
ax.set_ylim(-M - 1.0, 1.0)
ax.set_aspect("equal")
ax.axis("off")
save(fig, "lec07-full-reduced-qr")

# --- Figure 7.1: Legendre polynomials via Gram-Schmidt on 1, x, x^2, x^3 ----------------
# Orthogonalize the monomials in the L^2[-1,1] inner product (exact polynomial arithmetic),
# then rescale so that P_j(1) = 1.
Poly = np.polynomial.Polynomial


def inner(f, g):
    F = (f * g).integ()
    return F(1.0) - F(-1.0)


q = []
for j in range(4):
    vj = Poly.basis(j)
    for qi in q:
        vj = vj - inner(qi, vj) * qi
    q.append(vj / np.sqrt(inner(vj, vj)))
P = [qj / qj(1.0) for qj in q]
assert np.allclose(P[2].coef, [-0.5, 0, 1.5]) and np.allclose(P[3].coef, [0, -1.5, 0, 2.5])

xs = np.linspace(-1, 1, 161)
fig, ax = plt.subplots(figsize=(4.6, 3.3))
styles = [(BLACK, "-"), (BLACK, "--"), (ACCENT, "-"), (ACCENT2, "-.")]
for j, (col, ls) in enumerate(styles):
    ax.plot(xs, P[j](xs), color=col, ls=ls, lw=1.3, label=r"$P_%d$" % j)
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
ax.spines["bottom"].set_position("zero")
ax.spines["left"].set_position("zero")
ax.set_xticks([-1, -0.5, 0.5, 1], ["$-1$", "", "", "$1$"])
ax.set_yticks([-1, -0.5, 0.5, 1], ["$-1$", "", "", "$1$"])
ax.set_xlim(-1.08, 1.08)
ax.set_ylim(-1.08, 1.12)
ax.legend(loc="lower right", ncol=2, handlelength=2.4, columnspacing=1.2)
save(fig, "fig07-1-legendre")
