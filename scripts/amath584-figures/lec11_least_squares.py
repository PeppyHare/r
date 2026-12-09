"""Lecture 11: polynomial interpolation vs least squares fit (11.1, 11.2); projection (11.3)."""
import numpy as np
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2

# Eleven equispaced points, discrete square wave (three central-left points at height 1).
m = 11
xd = np.linspace(-1, 1, m)
yd = np.zeros(m)
yd[3:6] = 1.0
xx = np.linspace(-1.08, 1.08, 240)


def fit(n):
    """Least squares polynomial of degree n-1 via QR on the Vandermonde matrix."""
    A = np.vander(xd, n, increasing=True)
    Q, R = np.linalg.qr(A)
    c = np.linalg.solve(R, Q.T @ yd)
    return np.vander(xx, n, increasing=True) @ c, np.linalg.norm(A @ c - yd)


def panel(n, name, ylim, figsize):
    p, res = fit(n)
    fig, ax = plt.subplots(figsize=figsize)
    ax.axhline(0, color=BLACK, lw=0.8)
    ax.axvline(0, color=BLACK, lw=0.8)
    ax.plot(xx, p, color=ACCENT, lw=1.3)
    ax.plot(xd, yd, "x", color=BLACK, ms=6, mew=1.2)
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(*ylim)
    ax.axis("off")
    save(fig, name)
    print("  degree %d: residual norm %.3g, max |p| on [-1,1] = %.2f"
          % (n - 1, res, np.abs(p[(xx >= -1) & (xx <= 1)]).max()))


panel(11, "fig11-1-interpolant", (-2.2, 5.3), (5.0, 3.2))
# Same units per inch as Figure 11.1, so the two pictures can be compared directly.
panel(8, "fig11-2-least-squares-fit", (-1.3, 2.2), (5.0, 3.2 * 3.5 / 7.5))

# Figure 11.3: orthogonal projection of b onto range(A)
d = np.array([np.cos(np.radians(21.5)), np.sin(np.radians(21.5))])
nrm = np.array([-d[1], d[0]])
b = np.array([1.05, 1.0])
y = (b @ d) * d
fig, ax = plt.subplots(figsize=(4.6, 3.2))
ax.set_aspect("equal")
ax.axis("off")
ax.plot([-1.5, 1.6], [0, 0], color=BLACK, lw=0.8)
ax.plot([0, 0], [-1.0, 1.15], color=BLACK, lw=0.8)
ax.plot([-1.6 * d[0], 1.75 * d[0]], [-1.6 * d[1], 1.75 * d[1]], color=ACCENT, ls="--", lw=1.0)
ax.plot([y[0], b[0]], [y[1], b[1]], color=BLACK, lw=1.1)
s = 0.08
q = np.array([y - s * d, y - s * d + s * nrm, y + s * nrm])
ax.plot(q[:, 0], q[:, 1], color=BLACK, lw=0.7)
ax.plot([b[0], y[0]], [b[1], y[1]], "o", color=BLACK, ms=3.5)
ax.text(b[0], b[1] + 0.07, r"$b$", ha="center", va="bottom")
ax.text((b[0] + y[0]) / 2 + 0.08, (b[1] + y[1]) / 2 + 0.03, r"$r=b-Ax$", ha="left", va="center")
ax.text(y[0] + 0.06, y[1] - 0.09, r"$y=Ax=Pb$", ha="left", va="top")
ax.text(-1.0 * d[0] + 0.1, -1.0 * d[1] - 0.16, r"$\mathrm{range}(A)$", color=ACCENT, ha="left", va="center")
save(fig, "fig11-3-orthogonal-projection")
