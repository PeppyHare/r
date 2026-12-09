"""Lecture 4: Figure 4.1 (SVD of a 2 x 2 matrix) and the reduced / full SVD schematics."""
import numpy as np
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2

FILL = "#e4e4e4"


def unit(deg):
    a = np.deg2rad(deg)
    return np.array([np.cos(a), np.sin(a)])


# --- Figure 4.1 --------------------------------------------------------------------------
# A real 2 x 2 matrix built from a chosen SVD, so the singular vectors are known exactly.
sig = np.array([2.0, 0.8])
U = np.column_stack([unit(222), unit(132)])   # left singular vectors u1, u2
V = np.column_stack([unit(140), unit(50)])    # right singular vectors v1, v2
assert np.allclose(U.T @ U, np.eye(2)) and np.allclose(V.T @ V, np.eye(2))
A = U @ np.diag(sig) @ V.T
assert np.allclose(np.linalg.svd(A, compute_uv=False), sig)

t = np.linspace(0, 2 * np.pi, 201)
S = np.vstack([np.cos(t), np.sin(t)])
AS = A @ S
RX = 5.6

fig, ax = plt.subplots(figsize=(5.8, 2.9))
for cx, h in ((0, 1.7), (RX, 2.1)):
    ax.plot([cx - h, cx + h], [0, 0], color=BLACK, lw=0.7)
    ax.plot([cx, cx], [-h, h], color=BLACK, lw=0.7)
ax.plot(S[0], S[1], color=BLACK, lw=1.1)
ax.plot(RX + AS[0], AS[1], color=BLACK, lw=1.1)
arrow = dict(arrowstyle="-|>", lw=1.2, shrinkA=0, shrinkB=0, mutation_scale=9)
for j, col in enumerate((ACCENT, ACCENT2)):
    v = V[:, j]
    Av = A @ v
    ax.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(color=col, **arrow))
    ax.annotate("", xy=(RX + Av[0], Av[1]), xytext=(RX, 0), arrowprops=dict(color=col, **arrow))
ax.text(-0.3, 0.62, r"$v_1$", ha="center", va="center", fontsize=11)
ax.text(0.62, 0.42, r"$v_2$", ha="center", va="center", fontsize=11)
ax.text(RX - 0.22, -1.1, r"$\sigma_1 u_1$", ha="right", va="center", fontsize=11)
ax.text(RX + 0.1, 0.62, r"$\sigma_2 u_2$", ha="left", va="center", fontsize=11)
ax.text(-1.15, -1.05, r"$S$", ha="center", va="center", fontsize=11)
ax.text(RX + 1.15, -0.75, r"$AS$", ha="center", va="center", fontsize=11)
ax.annotate("", xy=(3.2, 0), xytext=(2.3, 0), arrowprops=dict(arrowstyle="->", color=BLACK, lw=0.9))
ax.text(2.75, 0.2, r"$A$", ha="center", va="bottom", fontsize=11)
ax.set_aspect("equal")
ax.axis("off")
save(fig, "fig04-1-svd-2x2")


# --- block schematics --------------------------------------------------------------------
M, N, GAP = 3.0, 2.0, 0.5                # block heights/widths for an m x n matrix, m >= n


def block(ax, x, rows, cols, label, kind="full"):
    """Draw a rows x cols block with its top edge at y = 0; return the x of its right edge."""
    fc = FILL if kind == "full" else "white"
    if kind == "diag":                   # grey band along the diagonal of the top square
        w = 0.22 * cols
        ax.fill([x, x + w, x + cols, x + cols, x + cols - w, x],
                [0, 0, -cols + w, -cols, -cols, -w], fc=FILL, ec="none")
    ax.add_patch(plt.Rectangle((x, -rows), cols, rows, fc=fc if kind != "diag" else "none",
                               ec=BLACK, lw=1.0))
    ax.text(x + cols / 2, -M - 0.3, label, ha="center", va="top", fontsize=11)
    return x + cols


def dashed(ax, x0, y0, w, h):
    ax.add_patch(plt.Rectangle((x0, y0), w, h, fill=False, ec=BLACK, lw=1.0, ls=(0, (4, 3))))


def svd_schematic(full):
    fig, ax = plt.subplots(figsize=(4.6 if full else 4.2, 1.9))
    x = block(ax, 0, M, N, r"$A$")
    ax.text(x + 0.6, -M / 2, r"$=$", ha="center", va="center", fontsize=12)
    x += 1.2
    if full:
        x0 = x
        x = block(ax, x, M, M, r"$U$")
        dashed(ax, x0 + N, -M - 0.12, M - N + 0.12, M + 0.24)
        x0 = x + GAP
        x = block(ax, x0, M, N, r"$\Sigma$", "diag")
        ax.plot([x0, x], [-N, -N], color=BLACK, lw=0.6)
        dashed(ax, x0 - 0.12, -M - 0.12, N + 0.24, M - N + 0.12)
    else:
        x = block(ax, x, M, N, r"$\hat{U}$")
        x = block(ax, x + GAP, N, N, r"$\hat{\Sigma}$", "diag")
    block(ax, x + GAP, N, N, r"$V^{\ast}$")
    ax.set_ylim(-M - 1.0, 0.3)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig


save(svd_schematic(False), "lec04-reduced-svd")
save(svd_schematic(True), "lec04-full-svd")
