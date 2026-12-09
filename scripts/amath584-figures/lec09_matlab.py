"""Lecture 9: the two MATLAB experiments (discrete Legendre polynomials; CGS vs MGS)."""
import numpy as np
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2


def clgs(A):
    """Classical Gram-Schmidt (Algorithm 7.1)."""
    m, n = A.shape
    Q = np.zeros((m, n))
    R = np.zeros((n, n))
    for j in range(n):
        v = A[:, j].copy()
        for i in range(j):
            R[i, j] = Q[:, i] @ A[:, j]
            v -= R[i, j] * Q[:, i]
        R[j, j] = np.linalg.norm(v)
        Q[:, j] = v / R[j, j]
    return Q, R


def mgs(A):
    """Modified Gram-Schmidt (Algorithm 8.1)."""
    m, n = A.shape
    V = A.copy()
    Q = np.zeros((m, n))
    R = np.zeros((n, n))
    for i in range(n):
        R[i, i] = np.linalg.norm(V[:, i])
        Q[:, i] = V[:, i] / R[i, i]
        for j in range(i + 1, n):
            R[i, j] = Q[:, i] @ V[:, j]
            V[:, j] -= R[i, j] * Q[:, i]
    return Q, R


# --- Experiment 1: discrete Legendre polynomials -------------------------------------------
x = np.arange(-128, 129) / 128
A = np.vander(x, 4, increasing=True)
Q, R = np.linalg.qr(A)
Q = Q / Q[-1, :]          # rescale each column so that its last entry is 1

fig, ax = plt.subplots()
ax.axhline(0, color=LIGHT, lw=0.6)
styles = [(BLACK, "-"), (ACCENT, "--"), (ACCENT2, "-."), (GREY, ":")]
for k, (c, ls) in enumerate(styles):
    ax.plot(x[::2], Q[::2, k], color=c, ls=ls, lw=1.4, label=r"$k=%d$" % k)
ax.set_xlim(-1, 1)
ax.set_ylim(-1.1, 1.1)
ax.set_xticks([-1, -0.5, 0, 0.5, 1])
ax.set_yticks([-1, -0.5, 0, 0.5, 1])
ax.set_xlabel(r"$x$")
ax.legend(loc="lower right", ncol=2, fontsize=9, handlelength=2.6)
save(fig, "lec09-discrete-legendre")

# --- Experiment 2: classical vs modified Gram-Schmidt --------------------------------------
rng = np.random.default_rng(584)
U, _ = np.linalg.qr(rng.standard_normal((80, 80)))
V, _ = np.linalg.qr(rng.standard_normal((80, 80)))
S = np.diag(2.0 ** -np.arange(1, 81))
A = U @ S @ V
_, RC = clgs(A)
_, RM = mgs(A)
j = np.arange(1, 81)
eps = np.finfo(float).eps

fig, ax = plt.subplots(figsize=(5.6, 3.6))
ax.semilogy(j, 2.0 ** -j, color=GREY, ls="--", lw=0.9)
ax.axhline(np.sqrt(eps), color=GREY, ls=":", lw=0.9)
ax.axhline(eps, color=GREY, ls=":", lw=0.9)
ax.semilogy(j, np.diag(RC), "o", color=ACCENT2, mfc="none", ms=4, mew=0.8, label="classical Gram-Schmidt")
ax.semilogy(j, np.diag(RM), "x", color=BLACK, ms=4, mew=0.8, label="modified Gram-Schmidt")
ax.set_xlim(0, 80)
ax.set_ylim(1e-25, 1e1)
ax.set_yticks([1e0, 1e-5, 1e-10, 1e-15, 1e-20, 1e-25])
ax.minorticks_off()
ax.set_xlabel(r"$j$")
ax.set_ylabel(r"$r_{jj}$")
ax.text(81, np.sqrt(eps), r"$\sqrt{\epsilon_{\mathrm{machine}}}$", va="center", ha="left")
ax.text(81, eps, r"$\epsilon_{\mathrm{machine}}$", va="center", ha="left")
ax.text(66, 2.0 ** -66 * 1e-2, r"$2^{-j}$", ha="right", va="top")
ax.legend(loc="lower left", fontsize=9)
save(fig, "fig09-1-cgs-vs-mgs")
print("CGS plateau (median j>40): %.1e   MGS plateau (median j>60): %.1e"
      % (np.median(np.diag(RC)[40:]), np.median(np.diag(RM)[60:])))
