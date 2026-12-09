"""Lecture 6: Figures 6.1 / 6.2 (oblique and orthogonal projection) and the Q Q^* schematics."""
import numpy as np
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2

FILL = "#e4e4e4"
s1 = np.array([3.0, -1.0])               # range(P) is the line spanned by s1
v = np.array([2.0, 1.0])


def projector(s2):
    """The projector onto span(s1) along span(s2)."""
    Smat = np.column_stack([s1, s2])
    P = Smat @ np.diag([1.0, 0.0]) @ np.linalg.inv(Smat)
    assert np.allclose(P @ P, P)
    return P


def picture(P, orthogonal):
    Pv = P @ v
    assert np.allclose(P @ (Pv - v), 0)  # Pv - v lies in null(P)
    fig, ax = plt.subplots(figsize=(4.6, 2.9))
    ax.plot([-3.2, 3.2], [0, 0], color=BLACK, lw=0.7)
    ax.plot([0, 0], [-2.0, 2.0], color=BLACK, lw=0.7)
    ax.plot([-s1[0], s1[0]], [-s1[1], s1[1]], color=BLACK, lw=1.0, ls="--")
    ax.plot([v[0], Pv[0]], [v[1], Pv[1]], color=ACCENT, lw=1.2)
    ax.plot([v[0], Pv[0]], [v[1], Pv[1]], "o", color=BLACK, ms=4)
    ax.text(v[0], v[1] + 0.12, r"$v$", ha="center", va="bottom", fontsize=11)
    mid = (v + Pv) / 2
    if orthogonal:
        assert np.allclose(P, P.T)
        u = s1 / np.linalg.norm(s1)
        n = (v - Pv) / np.linalg.norm(v - Pv)
        d = 0.2
        q = np.array([Pv + d * u, Pv + d * u + d * n, Pv + d * n])
        ax.plot(q[:, 0], q[:, 1], color=BLACK, lw=0.8)
        ax.text(Pv[0] - 0.1, Pv[1] - 0.15, r"$Pv$", ha="center", va="top", fontsize=11)
        ax.text(mid[0] - 0.15, mid[1], r"$Pv-v$", ha="right", va="center", fontsize=11)
        ax.text(-1.6, 0.72, r"$\mathrm{range}(P)$", ha="center", va="bottom", fontsize=11)
    else:
        ax.text(Pv[0], Pv[1] + 0.12, r"$Pv$", ha="center", va="bottom", fontsize=11)
        ax.text(mid[0] + 0.65, mid[1] - 0.1, r"$Pv-v$", ha="center", va="top", fontsize=11)
        ax.text(1.4, -0.72, r"$\mathrm{range}(P)$", ha="center", va="top", fontsize=11)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig


P_oblique = projector(np.array([3.5, 0.5]))
P_orth = np.outer(s1, s1) / (s1 @ s1)
assert np.allclose(P_orth, projector(np.array([1.0, 3.0])))
assert np.linalg.norm(P_oblique, 2) > 1 and np.isclose(np.linalg.norm(P_orth, 2), 1)
save(picture(P_oblique, False), "fig06-1-oblique-projection")
save(picture(P_orth, True), "fig06-2-orthogonal-projection")


# --- y = Q^ Q^* v and v = Q Q* v as block shapes ---------------------------------------------
M, N, W, GAP = 3.0, 2.0, 0.45, 0.5


def block(ax, x, y, rows, cols, label):
    ax.add_patch(plt.Rectangle((x, y - rows), cols, rows, fc=FILL, ec=BLACK, lw=1.0))
    ax.text(x + cols / 2, y - M - 0.3, label, ha="center", va="top", fontsize=11)
    return x + cols


def product(ax, x, y, lhs, shapes):
    x = block(ax, x, y, M, W, lhs)
    ax.text(x + 0.65, y - M / 2, r"$=$", ha="center", va="center", fontsize=12)
    x += 1.3 - GAP
    for rows, cols, label in shapes:
        x = block(ax, x + GAP, y, rows, cols, label)
    return x


fig, ax = plt.subplots(figsize=(6.6, 1.9))
x = product(ax, 0, 0, r"$y$", [(M, N, r"$\hat{Q}$"), (N, M, r"$\hat{Q}^{\ast}$"), (M, W, r"$v$")])
x = product(ax, x + 2.2, 0, r"$v$", [(M, M, r"$Q$"), (M, M, r"$Q^{\ast}$"), (M, W, r"$v$")])
ax.set_xlim(-0.1, x + 0.1)
ax.set_ylim(-M - 1.0, 0.2)
ax.set_aspect("equal")
ax.axis("off")
save(fig, "lec06-projector-blocks")
