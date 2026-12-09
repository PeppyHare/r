"""Lecture 34: Arnoldi least squares picture, eigenvalues with an outlier, Arnoldi
lemniscates, and convergence of the rightmost Ritz value."""
import numpy as np
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2


def projection_picture(point_label, resid_label, foot_label, space_label, space_xy):
    """A point, a subspace (dashed line through the origin), and the perpendicular residual."""
    fig, ax = plt.subplots(figsize=(4.6, 3.0))
    ax.axhline(0, color=GREY, lw=0.8)
    ax.axvline(0, color=GREY, lw=0.8)
    d = np.array([np.cos(np.radians(22)), np.sin(np.radians(22))])
    nrm = np.array([-d[1], d[0]])
    ax.plot(*np.outer([-2.7, 2.7], d).T, color=BLACK, ls="--")
    foot = 2.05 * d
    pt = foot + 0.85 * nrm
    ax.plot(*np.array([foot, pt]).T, color=ACCENT, lw=1.4)
    ax.plot(*pt, "o", color=BLACK, ms=4)
    ax.plot(*foot, "o", color=BLACK, ms=3)
    s = 0.13  # right-angle marker
    sq = np.array([foot - s * d, foot - s * d + s * nrm, foot + s * nrm])
    ax.plot(*sq.T, color=BLACK, lw=0.8)
    ax.text(pt[0] - 0.05, pt[1] + 0.1, point_label, ha="center", va="bottom")
    mid = (foot + pt) / 2
    ax.text(mid[0] + 0.12, mid[1] + 0.05, resid_label, ha="left", va="center", color=ACCENT)
    ax.text(foot[0] + 0.1, foot[1] - 0.1, foot_label, ha="left", va="top")
    ax.text(*space_xy, space_label, ha="center", va="top")
    ax.set_aspect("equal")
    ax.set_xlim(-2.7, 3.3)
    ax.set_ylim(-1.75, 2.0)
    ax.axis("off")
    return fig


fig = projection_picture(r"$A^n b$", r"$p^n(A)\,b$", r"$Q_n y$",
                         "Krylov subspace\n" + r"$\mathcal{K}_n$", (-1.05, -0.9))
save(fig, "fig34-1-arnoldi-least-squares")

# ---- The experiment: 100 x 100 random matrix with a_11 changed to 1.5 ---------------------
m, nmax = 100, 50
# The position of the outlier depends on the random draw (it came out as 1.4852 in the book).
# Seed 588 is the first seed from 584 on that puts it within 0.01 of 3/2, which is what the
# (2/3)^n rate estimate in the text assumes; seed 584 itself gives an outlier near 1.72.
rng = np.random.default_rng(588)
A = rng.standard_normal((m, m)) / np.sqrt(m)
A[0, 0] = 1.5
lam_all = np.linalg.eigvals(A)
lam = lam_all[np.argmax(lam_all.real)].real  # the outlier
print("outlier eigenvalue: %.4f" % lam)


def arnoldi(A, b, nmax):
    """Arnoldi iteration (modified Gram-Schmidt, with one reorthogonalization pass)."""
    Q = np.zeros((len(b), nmax + 1))
    H = np.zeros((nmax + 1, nmax))
    Q[:, 0] = b / np.linalg.norm(b)
    for n in range(nmax):
        v = A @ Q[:, n]
        for _ in range(2):
            for j in range(n + 1):
                h = Q[:, j] @ v
                H[j, n] += h
                v = v - h * Q[:, j]
        H[n + 1, n] = np.linalg.norm(v)
        Q[:, n + 1] = v / H[n + 1, n]
    return Q, H


b = rng.standard_normal(m)
Q, H = arnoldi(A, b, nmax)
ritz = [np.linalg.eigvals(H[:n, :n]) for n in range(1, nmax + 1)]
# ||p^n(A) b|| / ||b|| is the product of the subdiagonal entries h_21 ... h_{n+1,n}
C = np.cumprod([H[k + 1, k] for k in range(nmax)])

t = np.linspace(0, 2 * np.pi, 200)

# ---- Figure 34.2: eigenvalues --------------------------------------------------------------
fig, ax = plt.subplots(figsize=(4.2, 3.0))
ax.plot(np.cos(t), np.sin(t), color=GREY, lw=0.8)
ax.plot(lam_all.real, lam_all.imag, ".", color=BLACK, ms=3.5)
ax.annotate(r"$\lambda \approx %.4f$" % lam, (lam, 0), xytext=(lam, 0.45), ha="center",
            arrowprops=dict(arrowstyle="-", color=GREY, lw=0.6))
ax.set_aspect("equal")
ax.set_xlim(-1.3, 1.95)
ax.set_ylim(-1.2, 1.2)
ax.axis("off")
save(fig, "fig34-2-eigenvalues-outlier")

# ---- Figure 34.3: Arnoldi lemniscates at n = 5, 6, 7, 8 ------------------------------------
x = np.linspace(-1.6, 1.9, 281)
y = np.linspace(-1.5, 1.5, 241)
Z = x[None, :] + 1j * y[:, None]
fig, axes = plt.subplots(2, 2, figsize=(6.6, 5.4))
for ax, n in zip(axes.flat, (5, 6, 7, 8)):
    th = ritz[n - 1]
    logp = np.sum(np.log(np.abs(Z[:, :, None] - th[None, None, :])), axis=2)
    cs = ax.contour(x, y, logp, levels=[np.log(C[n - 1])])
    segs = cs.allsegs[0]
    cs.remove()
    for seg in segs:  # redraw each closed curve with fewer vertices to keep the SVG small
        k = max(1, len(seg) // 120)
        seg = np.vstack([seg[::k], seg[:1]])
        ax.plot(seg[:, 0], seg[:, 1], color=BLACK, lw=1.0, zorder=5)
    ax.plot(lam_all.real, lam_all.imag, ".", color=GREY, ms=2.5)
    ax.plot(th.real, th.imag, "o", color=ACCENT, ms=3.5)
    ax.text(1.15, -1.25, r"$n = %d$" % n, ha="left", va="center")
    ax.set_aspect("equal")
    ax.set_xlim(-1.6, 1.9)
    ax.set_ylim(-1.5, 1.5)
    ax.axis("off")
fig.subplots_adjust(wspace=0.02, hspace=0.02)
save(fig, "fig34-3-arnoldi-lemniscates")

# ---- Figure 34.4: convergence of the Ritz value nearest the outlier ------------------------
ns = np.arange(1, nmax + 1)
err = np.array([np.min(np.abs(th - lam)) for th in ritz])
for n in (1, 5, 6, 7, 8, 10, 20, 30, 40, 50):
    print("n = %2d   |lambda^(n) - lambda| = %.2e   C = %.2e" % (n, err[n - 1], C[n - 1]))
fig, ax = plt.subplots()
ax.semilogy(ns, err, color=BLACK, label=r"$|\lambda^{(n)} - \lambda|$")
nn = np.arange(0, nmax + 1)
ax.semilogy(nn, (2 / 3) ** nn, color=ACCENT, ls="--", label=r"$(2/3)^n$")
ax.set_xlim(0, nmax)
ax.set_xticks([0, 10, 20, 30, 40, 50])
ax.set_ylim(1e-14, 10)
ax.set_yticks([1e0, 1e-4, 1e-8, 1e-12])
ax.minorticks_off()
ax.set_xlabel(r"$n$")
ax.legend(loc="lower left")
save(fig, "fig34-4-ritz-convergence")
