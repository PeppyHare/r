"""Lecture 40: CG with and without a diagonal preconditioner (Figure 40.1).

A is 1000 x 1000 symmetric: 0.5 + sqrt(i) on the diagonal, 1 on the first and the 100th sub- and
superdiagonals; b = (1, ..., 1)^T; M = diag(A).
"""
import numpy as np
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2

m = 1000
i = np.arange(1, m + 1)
dA = 0.5 + np.sqrt(i)


def matvec(x):
    y = dA * x
    y[:-1] += x[1:]
    y[1:] += x[:-1]
    y[:-100] += x[100:]
    y[100:] += x[:-100]
    return y


def pcg(b, nsteps, minv=None):
    """Preconditioned CG (minv = diagonal of M^{-1}; None for plain CG).

    Equivalent to CG applied to (40.4) with C = sqrt(M). Returns the true
    residual norms ||b - A x_n|| of the original system for n = 0..nsteps.
    """
    if minv is None:
        minv = np.ones_like(b)
    x = np.zeros_like(b)
    r = b.copy()
    z = minv * r
    p = z.copy()
    res = [np.linalg.norm(r)]
    for _ in range(nsteps):
        Ap = matvec(p)
        rz = r @ z
        alpha = rz / (p @ Ap)
        x = x + alpha * p
        r = r - alpha * Ap
        z = minv * r
        p = z + ((r @ z) / rz) * p
        res.append(np.linalg.norm(b - matvec(x)))
    return np.array(res)


b = np.ones(m)
N = 40
plain = pcg(b, N)
prec = pcg(b, N, 1.0 / dA)
print("plain: ||r_40||/||r_0|| = %.2e" % (plain[-1] / plain[0]))
print("prec : ||r_30|| = %.2e, ||r_40|| = %.2e" % (prec[30], prec[40]))

fig, ax = plt.subplots(figsize=(5.4, 3.8))
n = np.arange(N + 1)
ax.semilogy(n, plain, "-o", color=BLACK, ms=3, lw=1.0)
ax.semilogy(n, prec, "-s", color=ACCENT, ms=3, lw=1.0)
ax.text(24, 3e-1, "not preconditioned", color=BLACK, ha="left", va="bottom")
ax.text(19.5, 1e-10, "preconditioned", color=ACCENT, ha="right", va="center")
ax.set_xlim(0, N)
ax.set_ylim(1e-16, 1e2)
ax.set_xticks(range(0, N + 1, 10))
ax.set_yticks([1e-16, 1e-12, 1e-8, 1e-4, 1e0])
ax.set_xlabel("$n$")
ax.set_ylabel(r"$\|r_n\|$")
save(fig, "fig40-1-preconditioned-cg")
