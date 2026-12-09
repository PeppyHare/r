"""Lecture 35: GMRES least squares picture, and Examples 35.1 / 35.2 (eigenvalues and
convergence curves for a well-behaved matrix and for one whose spectrum surrounds the origin)."""
import numpy as np
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2

# ---- Figure 35.1: the least squares problem ------------------------------------------------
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
s = 0.13
ax.plot(*np.array([foot - s * d, foot - s * d + s * nrm, foot + s * nrm]).T, color=BLACK, lw=0.8)
ax.text(pt[0] - 0.05, pt[1] + 0.1, r"$b$", ha="center", va="bottom")
mid = (foot + pt) / 2
ax.text(mid[0] + 0.12, mid[1] + 0.05, r"$r_n = p_n(A)\,b$", ha="left", va="center", color=ACCENT)
ax.text(foot[0] + 0.1, foot[1] - 0.1, r"$AQ_n y$", ha="left", va="top")
ax.text(-1.0, -0.85, r"$A\mathcal{K}_n$", ha="center", va="top")
ax.set_aspect("equal")
ax.set_xlim(-2.7, 3.6)
ax.set_ylim(-1.75, 2.0)
ax.axis("off")
save(fig, "fig35-1-gmres-least-squares")

# ---- The two matrices ----------------------------------------------------------------------
m, nmax = 200, 12
rng = np.random.default_rng(584)
A1 = 2 * np.eye(m) + 0.5 * rng.standard_normal((m, m)) / np.sqrt(m)   # (35.17)
theta = np.arange(m) * np.pi / (m - 1)
A2 = A1 + np.diag((-2 + 2 * np.sin(theta)) + 1j * np.cos(theta))
b = np.ones(m)


def gmres_residuals(A, b, nmax):
    """||r_n|| / ||b|| for n = 0..nmax, by Arnoldi plus the small Hessenberg least squares
    problem  min || H~_n y - ||b|| e_1 ||  at each step."""
    Q = np.zeros((len(b), nmax + 1), dtype=A.dtype)
    H = np.zeros((nmax + 1, nmax), dtype=A.dtype)
    beta = np.linalg.norm(b)
    Q[:, 0] = b / beta
    res = [1.0]
    for n in range(nmax):
        v = A @ Q[:, n]
        for j in range(n + 1):
            H[j, n] = np.vdot(Q[:, j], v)
            v = v - H[j, n] * Q[:, j]
        H[n + 1, n] = np.linalg.norm(v)
        Q[:, n + 1] = v / H[n + 1, n]
        rhs = np.zeros(n + 2, dtype=A.dtype)
        rhs[0] = beta
        y = np.linalg.lstsq(H[: n + 2, : n + 1], rhs, rcond=None)[0]
        res.append(np.linalg.norm(H[: n + 2, : n + 1] @ y - rhs) / beta)
    return np.array(res)


def eig_plot(A, name, circle):
    ev, V = np.linalg.eig(A)
    print("%s: kappa(A) = %.2f, kappa(V) = %.1f" % (name, np.linalg.cond(A), np.linalg.cond(V)))
    fig, ax = plt.subplots(figsize=(4.4, 2.9))
    ax.axhline(0, color=GREY, lw=0.8)
    ax.axvline(0, color=GREY, lw=0.8)
    if circle:
        t = np.linspace(0, 2 * np.pi, 200)
        ax.plot(2 + 0.5 * np.cos(t), 0.5 * np.sin(t), color=BLACK, ls="--", lw=0.8)
    ax.plot(ev.real, ev.imag, ".", color=BLACK, ms=3.5)
    ax.set_aspect("equal")
    ax.set_xlim(-0.6, 3.0)
    ax.set_ylim(-1.2, 1.2)
    ax.set_xticks([0, 1, 2])
    ax.set_yticks([-1, 0, 1])
    ax.set_yticklabels([r"$-i$", r"$0$", r"$i$"])
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.tick_params(length=0)
    save(fig, name)


def conv_plot(res, name, rate):
    n = np.arange(len(res))
    fig, ax = plt.subplots(figsize=(5.0, 3.1))
    ax.semilogy(n, 4.0 ** (-n), color=ACCENT if rate else GREY, ls="--", label=r"$4^{-n}$")
    ax.semilogy(n, res, "o", color=BLACK, label=r"$\|r_n\|/\|b\|$")
    ax.set_xlim(0, 12.3)
    ax.set_ylim(1e-6, 10)
    ax.set_xticks(range(0, 13, 2))
    ax.set_yticks([1e0, 1e-2, 1e-4, 1e-6])
    ax.minorticks_off()
    ax.set_xlabel(r"$n$")
    ax.legend(loc="upper right" if rate else "lower left")
    save(fig, name)


eig_plot(A1, "fig35-2-eigenvalues-disk", True)
r1 = gmres_residuals(A1, b, nmax)
conv_plot(r1, "fig35-3-gmres-fast", True)
eig_plot(A2, "fig35-4-eigenvalues-arc", False)
r2 = gmres_residuals(A2, b, nmax)
conv_plot(r2, "fig35-5-gmres-slow", False)
print("Example 35.1 residuals:", " ".join("%.1e" % r for r in r1))
print("Example 35.2 residuals:", " ".join("%.2f" % r for r in r2))
