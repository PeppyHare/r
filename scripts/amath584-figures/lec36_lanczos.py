"""Lecture 36: Lanczos iteration on A = diag(0, .01, ..., 2, 2.5, 3.0)  (Figures 36.1-36.3).

Plain Lanczos (Algorithm 36.1, no reorthogonalization) from a random starting vector, in
floating point, so that the "ghost" eigenvalues of Figure 36.3 appear by themselves.
"""
import numpy as np
from scipy.linalg import eigvalsh_tridiagonal
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2

NSTEPS = 120


def lanczos(d, b, nsteps):
    """Algorithm 36.1 for A = diag(d). Returns alpha[0:nsteps], beta[0:nsteps]."""
    q_prev = np.zeros_like(b)
    q = b / np.linalg.norm(b)
    beta_prev = 0.0
    alpha, beta = [], []
    for _ in range(nsteps):
        v = d * q
        a = q @ v
        v = v - beta_prev * q_prev - a * q
        bt = np.linalg.norm(v)
        q_prev, q = q, v / bt
        beta_prev = bt
        alpha.append(a)
        beta.append(bt)
    return np.array(alpha), np.array(beta)


d = np.concatenate([np.arange(201) / 100.0, [2.5, 3.0]])
rng = np.random.default_rng(584)
alpha, beta = lanczos(d, rng.standard_normal(d.size), NSTEPS)
# ritz[n] = sorted Ritz values at step n (eigenvalues of T_n)
ritz = {n: eigvalsh_tridiagonal(alpha[:n], beta[:n - 1]) if n > 1 else alpha[:1]
        for n in range(1, NSTEPS + 1)}

print("step  9 leading Ritz values:", ritz[9][-3:])
print("step 20 leading Ritz values:", ["%.14f" % t for t in ritz[20][-3:]])


def strands(nmax):
    """Polylines joining Ritz values at successive steps.

    The Ritz values at steps n and n+1 interlace. Counting from the bottom, the lower half of
    the values at step n are joined to the values with the same index at step n+1; the upper
    half are joined counting from the top. The newcomer at each step thus starts a new strand
    in the middle. Returns x, y arrays with NaN separators (one plot call).
    """
    xs, ys = [], []
    # strand k from the bottom is born at step 2k-1; strand k from the top at step 2k
    for k in range(1, nmax + 1):
        for born, pick in ((2 * k - 1, lambda r: r[k - 1]), (2 * k, lambda r: r[-k])):
            if born > nmax:
                continue
            steps = range(born, nmax + 1)
            xs += list(steps) + [np.nan]
            ys += [pick(ritz[n]) for n in steps] + [np.nan]
    return np.array(xs), np.array(ys)


# ---- Figure 36.1: Lanczos polynomial at step 9 -------------------------------------------
theta = ritz[9]
x = np.linspace(-0.4, 3.3, 500)
p = np.prod(x[:, None] - theta[None, :], axis=1)
p[(p < -4.6) | (p > 2.6)] = np.nan
fig, ax = plt.subplots()
ax.axhline(0, color=LIGHT, lw=0.8)
for xv in (0, 2, 2.5, 3):
    ax.axvline(xv, color=LIGHT, lw=0.8, ls=":")
ax.plot(x, p, color=BLACK)
ax.plot(theta, 0 * theta, "o", color=ACCENT2, ms=4, label="Ritz values (roots of $p$)")
ax.set_xlim(-0.5, 3.5)
ax.set_ylim(-4, 2)
ax.set_xticks([0, 1, 2, 2.5, 3])
ax.set_xticklabels(["0", "1", "2", "2.5", "3"])
ax.set_yticks([-4, -2, 0, 2])
ax.set_xlabel("$x$")
ax.set_ylabel("$p(x)$")
ax.legend(loc="lower left", handletextpad=0.2)
save(fig, "fig36-1-lanczos-polynomial")

# ---- Figure 36.2: Ritz values, steps 1..20 -----------------------------------------------
fig, ax = plt.subplots()
xs, ys = strands(20)
ax.plot(xs, ys, "-", color=BLACK, lw=0.7, marker=".", ms=3.5)
# Chebyshev points of [0, 2], as many as there are Ritz values in [0, 2] at step 20
ncheb = int(np.sum(ritz[20] < 2.25))
j = np.arange(1, ncheb + 1)
cheb = 1 + np.cos((j - 0.5) * np.pi / ncheb)
ax.plot(np.full(ncheb, 21.0), cheb, "o", color=ACCENT, ms=3, mfc="white", mew=0.9, clip_on=False)
ax.text(21.5, 1.0, "Chebyshev\npoints\nof $[0,2]$", color=ACCENT, va="center", ha="left", fontsize=9)
ax.set_xlim(0, 21)
ax.set_ylim(-0.2, 3.3)
ax.set_xticks([0, 5, 10, 15, 20])
ax.set_yticks([0, 1, 2, 2.5, 3])
ax.set_yticklabels(["0", "1", "2", "2.5", "3"])
ax.set_xlabel("step number $n$")
ax.set_ylabel("Ritz values")
save(fig, "fig36-2-ritz-values-20-steps")

# ---- Figure 36.3: Ritz values, steps 1..120, with ghosts ---------------------------------
fig, ax = plt.subplots(figsize=(6.2, 3.9))
xs, ys = strands(NSTEPS)
ax.plot(xs, ys, "-", color=BLACK, lw=0.45)
# label the multiplicity of the Ritz values at 3.0 and 2.5 where each new copy has arrived
for lam in (3.0, 2.5):
    mult = np.array([np.sum(np.abs(ritz[n] - lam) < 1e-3) for n in range(1, NSTEPS + 1)])
    for c in range(1, mult.max() + 1):
        n_first = int(np.argmax(mult >= c)) + 1
        print("eigenvalue %.1f: copy %d present from step %d" % (lam, c, n_first))
        ax.text(min(n_first + 4, 122.5), lam + 0.05, str(c), color=ACCENT2, ha="center", va="bottom", fontsize=9)
ax.set_xlim(0, 125)
ax.set_ylim(-0.2, 3.35)
ax.set_xticks([0, 40, 80, 120])
ax.set_yticks([0, 1, 2, 2.5, 3])
ax.set_yticklabels(["0", "1", "2", "2.5", "3"])
ax.set_xlabel("step number $n$")
ax.set_ylabel("Ritz values")
save(fig, "fig36-3-ghost-eigenvalues")
