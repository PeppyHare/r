"""Lecture 38: CG convergence for 500 x 500 sparse matrices depending on tau (Figure 38.1)."""
import numpy as np
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2

M = 500


def sparse_spd(tau, m=M, seed=584):
    """1 on the diagonal, symmetric uniform[-1,1] off-diagonal entries, those with |a_ij| > tau zeroed.

    The same underlying random numbers are used for every tau.
    """
    rng = np.random.default_rng(seed)
    U = np.triu(rng.uniform(-1, 1, (m, m)), 1)
    U[np.abs(U) > tau] = 0.0
    return np.eye(m) + U + U.T


def cg(A, b, nsteps):
    """Algorithm 38.1. Returns the true residual norms ||b - A x_n|| for n = 0..nsteps.

    (The recurrence residual r_n keeps shrinking far below machine precision; the explicitly
    computed one levels off at rounding level, which is what the figure shows.)
    """
    x = np.zeros_like(b)
    r = b.copy()
    p = r.copy()
    res = [np.linalg.norm(r)]
    for _ in range(nsteps):
        Ap = A @ p
        rr = r @ r
        alpha = rr / (p @ Ap)
        x = x + alpha * p
        r = r - alpha * Ap
        beta = (r @ r) / rr
        p = r + beta * p
        res.append(np.linalg.norm(b - A @ x))
    return np.array(res)


if __name__ == "__main__":
    b = np.random.default_rng(5840).standard_normal(M)
    fig, ax = plt.subplots(figsize=(5.4, 3.8))
    n = np.arange(21)
    styles = {0.01: ("o", "-", BLACK), 0.05: ("s", "-", ACCENT), 0.1: ("^", "-", GREY), 0.2: ("D", "--", ACCENT2)}
    label_at = {0.01: (3.2, 1e-12, "right"), 0.05: (9.2, 1e-10, "right"), 0.1: (14, 2e-5, "right"), 0.2: (17.5, 1.5e3, "center")}
    for tau, (mk, ls, col) in styles.items():
        A = sparse_spd(tau)
        ev = np.linalg.eigvalsh(A)
        print("tau=%.2f  nnz=%d  lambda_min=%.3f  lambda_max=%.3f  kappa=%.3g"
              % (tau, np.count_nonzero(A), ev[0], ev[-1], abs(ev).max() / abs(ev).min()))
        res = cg(A, b, 20)
        print("   ||r_n||:", " ".join("%.1e" % v for v in res))
        ax.semilogy(n, res, ls=ls, marker=mk, color=col, ms=3.5, lw=1.0)
        xl, yl, ha = label_at[tau]
        ax.text(xl, yl, r"$\tau = %g$" % tau, color=col, ha=ha, va="center")
    ax.set_xlim(0, 20)
    ax.set_ylim(1e-16, 1e4)
    ax.set_xticks([0, 5, 10, 15, 20])
    ax.set_yticks([1e-16, 1e-12, 1e-8, 1e-4, 1e0, 1e4])
    ax.set_xlabel("$n$")
    ax.set_ylabel(r"$\|r_n\|$")
    save(fig, "fig38-1-cg-convergence")
