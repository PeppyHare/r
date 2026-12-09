"""Lecture 22: growth factors of Gaussian elimination with partial pivoting on random
matrices (Figures 22.1-22.4).

Random matrices are as in Exercise 12.3: independent real normal entries with mean 0 and
standard deviation m^(-1/2).  The growth factor is rho = max|u_ij| / max|a_ij| (22.2).
Figure 22.2 factors N_SAMPLES matrices of each dimension and takes a minute or so.
"""
import os
import numpy as np
import scipy.linalg as sla
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2

N_SAMPLES = 1_000_000


def growth_factor(A):
    U = sla.lu(A, permute_l=True)[1]
    return np.abs(U).max() / np.abs(A).max()


def batched_growth(A):
    """Growth factors for a stack A of shape (B, m, m), by partial pivoting (in place)."""
    B, m, _ = A.shape
    amax = np.abs(A).reshape(B, -1).max(axis=1)
    idx = np.arange(B)
    umax = np.zeros(B, dtype=A.dtype)
    for k in range(m - 1):
        p = k + np.abs(A[:, k:, k]).argmax(axis=1)
        rk = A[idx, k, k:].copy()
        A[idx, k, k:] = A[idx, p, k:]
        A[idx, p, k:] = rk
        row = A[:, k, k:]                       # row k of U
        np.maximum(umax, np.abs(row).max(axis=1), out=umax)
        l = A[:, k + 1:, k] / row[:, 0, None]
        A[:, k + 1:, k + 1:] -= l[:, :, None] * row[:, None, 1:]
    np.maximum(umax, np.abs(A[:, m - 1, m - 1]), out=umax)
    return umax / amax


def fig_22_1():
    rng = np.random.default_rng(584)
    ms = np.round(np.logspace(np.log10(3), 3, 496)).astype(int)
    rho = np.array([growth_factor(rng.standard_normal((m, m)) / np.sqrt(m)) for m in ms])
    print("fig 22.1: %d matrices, %d with rho >= sqrt(m), max rho/sqrt(m) = %.2f"
          % (len(ms), np.sum(rho >= np.sqrt(ms)), np.max(rho / np.sqrt(ms))))

    fig, ax = plt.subplots()
    # one path of very short round-capped strokes: far smaller in SVG than 496 markers
    xs = np.c_[ms, ms * 1.002, np.full(len(ms), np.nan)].ravel()
    ys = np.repeat(rho, 3)
    ax.loglog(xs, ys, "-", color=BLACK, lw=2.4, solid_capstyle="round")
    mm = np.array([3, 1000])
    ax.loglog(mm, np.sqrt(mm), "--", color=ACCENT, lw=1.0)
    ax.text(60, 11.5, r"$m^{1/2}$", color=ACCENT, ha="right", va="bottom")
    ax.set_xlim(2.7, 1100)
    ax.set_ylim(0.7, 40)
    ax.set_xlabel(r"dimension $m$")
    ax.set_ylabel(r"growth factor $\rho$")
    save(fig, "fig22-1-growth-factors")


def fig_22_2():
    rng = np.random.default_rng(584)
    width = 0.2
    edges = np.arange(0, 14 + width / 2, width)
    mid = 0.5 * (edges[:-1] + edges[1:])
    fig, ax = plt.subplots()
    styles = {8: (BLACK, "-"), 16: (ACCENT, "--"), 32: (ACCENT2, "-.")}
    chunk = 20000
    overall = 0.0
    for m in (8, 16, 32):
        counts = np.zeros(len(mid))
        for _ in range(N_SAMPLES // chunk):
            A = rng.standard_normal((chunk, m, m), dtype=np.float32)
            A /= np.float32(np.sqrt(m))
            rho = batched_growth(A)
            overall = max(overall, rho.max())
            counts += np.histogram(rho, bins=edges)[0]
        dens = counts / (N_SAMPLES * width)
        dens[counts == 0] = np.nan
        color, ls = styles[m]
        ax.semilogy(mid, dens, color=color, ls=ls, label=r"$m = %d$" % m)
        print("fig 22.2: m = %2d  mode at rho = %.1f" % (m, mid[np.nanargmax(dens)]))
    print("fig 22.2: largest growth factor among %d matrices: %.2f" % (3 * N_SAMPLES, overall))
    ax.set_xlim(0, 11)
    ax.set_ylim(3e-6, 2)
    ax.set_xticks(range(0, 12, 2))
    ax.grid(True, which="major", color=LIGHT, lw=0.5, ls=":")
    ax.set_xlabel(r"growth factor $\rho$")
    ax.set_ylabel("probability density")
    ax.legend(loc="upper right")
    save(fig, "fig22-2-growth-factor-density")


def spy(ax, mask, label):
    # embedded as a small bitmap: thousands of separate dots would make the SVG huge
    ax.imshow(np.kron(mask, np.ones((4, 4))), cmap="gray_r", vmin=0, vmax=1,
              interpolation="none")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel(label)


def fig_22_3_and_4():
    rng = np.random.default_rng(584)
    m = 128
    A = rng.standard_normal((m, m)) / np.sqrt(m)
    P, L, U = sla.lu(A)                       # A = P L U, i.e. P^T A = L U
    signs = np.tril(rng.choice([-1.0, 1.0], size=(m, m)), -1) + np.eye(m)
    Lt = np.abs(L) * signs                    # same magnitudes, random subdiagonal signs
    Li, Lti = np.linalg.inv(L), np.linalg.inv(Lt)
    print("fig 22.3: max|L^-1| = %.2f, max|Lt^-1| = %.3g" % (np.abs(Li).max(), np.abs(Lti).max()))

    def sci(x):
        e = int(np.floor(np.log10(x)))
        return r"%.2f \times 10^{%d}" % (x / 10 ** e, e)

    fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.5))
    spy(axs[0], np.abs(Li) >= 1,
        "random $A$\n" + r"$\max_{i,j}\ |(L^{-1})_{ij}| = %.2f$" % np.abs(Li).max())
    spy(axs[1], np.abs(Lti) >= 1,
        "random $\\tilde{L}$\n" + r"$\max_{i,j}\ |(\tilde{L}^{-1})_{ij}| = %s$" % sci(np.abs(Lti).max()))
    fig.subplots_adjust(wspace=0.12)
    save(fig, "fig22-3-inverse-of-l")

    fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.4))
    for ax, M, label in ((axs[0], P.T @ A, "random $A$"), (axs[1], Lt, "random $\\tilde{L}$")):
        Q = np.linalg.qr(M)[0]
        spy(ax, np.abs(Q) > 1 / np.sqrt(m), label)
    fig.subplots_adjust(wspace=0.12)
    save(fig, "fig22-4-q-portraits")


if __name__ == "__main__":
    fig_22_1()
    fig_22_3_and_4()
    if not os.environ.get("SKIP222"): fig_22_2()
