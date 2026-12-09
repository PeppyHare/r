"""Lecture 18: geometry of the least squares problem (Figures 18.1 and 18.2)."""
import numpy as np
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2


def fig_18_1():
    """b, its projection y onto range(A), the residual r and the angle theta."""
    phi = np.deg2rad(20)             # direction of range(A) in the page
    u = np.array([np.cos(phi), np.sin(phi)])
    n = np.array([-np.sin(phi), np.cos(phi)])
    y = 1.55 * u
    b = y + 0.62 * n

    fig, ax = plt.subplots(figsize=(4.6, 3.0))
    ax.set_aspect("equal")
    ax.axis("off")
    ax.plot([-1.7, 2.0], [0, 0], color=GREY, lw=0.8)
    ax.plot([0, 0], [-1.0, 1.35], color=GREY, lw=0.8)
    ax.plot(*np.c_[-1.8 * u, 2.05 * u], color=BLACK, ls="--", lw=1.0)
    ax.plot(*np.c_[[0, 0], b], color=BLACK)
    ax.plot(*np.c_[b, y], color=ACCENT)
    s = 0.09                          # right-angle mark at y
    ax.plot(*np.c_[y - s * u, y - s * u + s * n, y + s * n], color=BLACK, lw=0.7)
    ax.plot(*np.c_[b, y], ".", color=BLACK, ms=7)
    # angle arc
    tb = np.arctan2(b[1], b[0])
    t = np.linspace(phi, tb, 20)
    ax.plot(0.42 * np.cos(t), 0.42 * np.sin(t), color=BLACK, lw=0.7)
    tm = 0.5 * (phi + tb)
    ax.text(0.56 * np.cos(tm), 0.56 * np.sin(tm), r"$\theta$", ha="center", va="center")
    ax.text(b[0], b[1] + 0.07, r"$b$", ha="center", va="bottom")
    ax.text(y[0] + 0.08, y[1] - 0.05, r"$y = Ax = Pb$", ha="left", va="top")
    m = 0.5 * (b + y)
    ax.text(m[0] + 0.07, m[1] + 0.04, r"$r = b - Ax$", ha="left", va="center", color=ACCENT)
    p = -1.2 * u
    ax.text(p[0] + 0.1, p[1] - 0.1, r"$\mathrm{range}(A)$", ha="left", va="top")
    ax.set_xlim(-1.85, 2.9)
    ax.set_ylim(-1.0, 1.4)
    save(fig, "fig18-1-least-squares-geometry")


def fig_18_2():
    """Sphere of radius ||b||/2 about b/2 and the two circles along which y moves."""
    theta = np.deg2rad(36)
    c, s = np.cos(theta), np.sin(theta)
    # range(A) = span(e1, e2); y lies along e1; b is in the e1-e3 plane; ||b|| = 2.
    b = 2 * np.array([c, 0, s])
    y = np.array([2 * c, 0, 0])
    ctr = b / 2

    # orthographic projection
    az, el = np.deg2rad(-62), np.deg2rad(20)
    right = np.array([-np.sin(az), np.cos(az), 0])
    view = np.array([np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.sin(el)])
    up = np.cross(view, right)

    def P(pts):
        pts = np.atleast_2d(pts)
        return np.c_[pts @ right, pts @ up].T

    fig, ax = plt.subplots(figsize=(5.4, 3.7))
    ax.set_aspect("equal")
    ax.axis("off")
    t = np.linspace(0, 2 * np.pi, 121)

    # the plane range(A)
    x0, x1, w = -0.9, 2.75, 1.45
    quad = np.array([[x0, -w, 0], [x1, -w, 0], [x1, w, 0], [x0, w, 0], [x0, -w, 0]])
    ax.fill(*P(quad), facecolor="#f2f2f2", edgecolor=GREY, lw=0.8)
    # coordinate lines through the origin
    ax.plot(*P([[x0, 0, 0], [x1, 0, 0]]), color=GREY, lw=0.8)
    ax.plot(*P([[0, -w, 0], [0, w, 0]]), color=GREY, lw=0.8)
    ax.plot(*P([[0, 0, -0.9], [0, 0, 1.75]]), color=GREY, lw=0.8)
    # outline of the sphere (a circle under orthographic projection)
    pc = P(ctr)
    ax.plot(pc[0] + np.cos(t), pc[1] + np.sin(t), color=LIGHT, lw=0.8, ls=":")
    # large circle: in the plane 0-b-y, centre b/2, radius ||b||/2
    big = ctr + np.outer(np.cos(t), [1, 0, 0]) + np.outer(np.sin(t), [0, 0, 1])
    ax.plot(*P(big), color=BLACK, lw=1.3)
    # small circle: diameter from y to b, in the plane through y orthogonal to y
    mid = 0.5 * (b + y)
    small = mid + s * (np.outer(np.cos(t), [0, 1, 0]) + np.outer(np.sin(t), [0, 0, 1]))
    ax.plot(*P(small), color=ACCENT, lw=1.3)
    # radii and the segment b-y
    ax.plot(*P([[0, 0, 0], b]), color=BLACK, ls="--", lw=0.9)
    ax.plot(*P([ctr, y]), color=BLACK, ls="--", lw=0.9)
    ax.plot(*P([b, y]), color=ACCENT, ls="--", lw=0.9)
    ax.plot(*P([ctr, b, y, [0, 0, 0]]), ".", color=BLACK, ms=7)

    def label(pt, text, dx=0.0, dy=0.0, **kw):
        q = P(pt)
        ax.text(q[0, 0] + dx, q[1, 0] + dy, text, **kw)

    label(b, r"$b$", 0.05, 0.07, ha="left", va="bottom")
    label(y, r"$y$", 0.03, -0.08, ha="left", va="top")
    label(ctr, r"$b/2$", -0.04, 0.09, ha="right", va="bottom")
    label([0, 0, 0], r"$0$", -0.07, 0.03, ha="right", va="bottom")
    # angles: theta at the origin between y and b, 2 theta at b/2 between b and y
    a = np.linspace(0, theta, 12)
    arc = 0.5 * (np.outer(np.cos(a), [1, 0, 0]) + np.outer(np.sin(a), [0, 0, 1]))
    ax.plot(*P(arc), color=BLACK, lw=0.7)
    label(0.72 * np.array([np.cos(theta / 2), 0, np.sin(theta / 2)]), r"$\theta$",
          ha="center", va="center")
    a = np.linspace(theta, -theta, 16)
    arc = ctr + 0.2 * (np.outer(np.cos(a), [1, 0, 0]) + np.outer(np.sin(a), [0, 0, 1]))
    ax.plot(*P(arc), color=BLACK, lw=0.7)
    label(ctr + 0.46 * np.array([1, 0, 0]), r"$2\theta$", ha="center", va="center")
    label([x0, -w, 0], r"$\mathrm{range}(A)$", 0.12, 0.1, ha="left", va="bottom")
    save(fig, "fig18-2-sphere-of-projections")


if __name__ == "__main__":
    fig_18_1()
    fig_18_2()
