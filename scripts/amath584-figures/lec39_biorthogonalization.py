"""Lecture 39: classification of Krylov iterations (Figure 39.1) and GMRES vs BCG (Figure 39.2)."""
import numpy as np
from matplotlib.patches import Ellipse
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2
from lec38_cg import sparse_spd, M

# ---- Figure 39.1: classification ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.4, 2.5))
ax.set_aspect("equal")
ax.axis("off")
W, H = 2.9, 1.0
nodes = {
    "top": ((4.25, 2.6), "tridiagonal\northogonalization", "Lanczos\nCG"),
    "left": ((1.6, 0.7), "Hessenberg\northogonalization", "Arnoldi\nGMRES"),
    "right": ((6.9, 0.7), "tridiagonal\nbiorthogonalization", "BCG\nCGS\nQMR\nBi-CGSTAB\n" + r"$\vdots$"),
}
for (cx, cy), label, methods in nodes.values():
    ax.add_patch(Ellipse((cx, cy), W, H, fc="white", ec=BLACK, lw=1.0))
    ax.text(cx, cy, label, ha="center", va="center", style="italic", fontsize=9.5, linespacing=1.15)
    ax.text(cx + W / 2 + 0.12, cy, methods, ha="left", va="center", fontsize=9, linespacing=1.15)
(tx, ty) = nodes["top"][0]
for key, sgn in (("left", -1), ("right", 1)):
    (bx, by) = nodes[key][0]
    # from lower flank of the top ellipse to the upper flank of the lower one
    ax.plot([tx + sgn * 0.72, bx - sgn * 0.52], [ty - 0.435, by + 0.465], color=BLACK, lw=1.0)
ax.text(-0.1, 2.6, r"$A = A^{\ast}$", ha="left", va="center", color=GREY)
ax.text(-0.1, 1.55, r"$A \neq A^{\ast}$", ha="left", va="center", color=GREY)
ax.set_xlim(-0.2, 9.8)
ax.set_ylim(-0.25, 3.2)
save(fig, "fig39-1-krylov-classification")

# ---- Figure 39.2: GMRES and BCG ----------------------------------------------------------
# The tau = 0.01 matrix of Figure 38.1 with the signs of all entries randomized (independently,
# so the matrix is no longer symmetric).
rng = np.random.default_rng(39)
A = sparse_spd(0.01) * rng.choice([-1.0, 1.0], size=(M, M))
b = np.random.default_rng(5840).standard_normal(M)
N = 25


def gmres(A, b, nsteps):
    """GMRES via Arnoldi (modified Gram-Schmidt, one reorthogonalization pass);
    returns ||b - A x_n|| computed explicitly for n = 0..nsteps."""
    m = b.size
    Q = np.zeros((m, nsteps + 1))
    Hh = np.zeros((nsteps + 1, nsteps))
    beta0 = np.linalg.norm(b)
    Q[:, 0] = b / beta0
    res = [beta0]
    for n in range(nsteps):
        v = A @ Q[:, n]
        for _ in range(2):
            for j in range(n + 1):
                h = Q[:, j] @ v
                Hh[j, n] += h
                v = v - h * Q[:, j]
        Hh[n + 1, n] = np.linalg.norm(v)
        Q[:, n + 1] = v / Hh[n + 1, n]
        e1 = np.zeros(n + 2)
        e1[0] = beta0
        y = np.linalg.lstsq(Hh[:n + 2, :n + 1], e1, rcond=None)[0]
        res.append(np.linalg.norm(b - A @ (Q[:, :n + 1] @ y)))
    return np.array(res)


def bcg(A, b, nsteps):
    """Algorithm 39.1 with q_0 = s_0 = b; returns the true residual norms ||b - A x_n||, n = 0..nsteps."""
    x = np.zeros_like(b)
    r = b.copy()
    p = r.copy()
    s = b.copy()
    q = s.copy()
    res = [np.linalg.norm(r)]
    for _ in range(nsteps):
        Ap = A @ p
        sr = s @ r
        alpha = sr / (q @ Ap)
        x = x + alpha * p
        r = r - alpha * Ap
        s = s - alpha * (A.T @ q)
        beta = (s @ r) / sr
        p = r + beta * p
        q = s + beta * q
        res.append(np.linalg.norm(b - A @ x))
    return np.array(res)


ev = np.linalg.eigvals(A)
print("eigenvalues: %d with Re > 0, %d with Re < 0; max |lambda -/+ 1| = %.3f"
      % ((ev.real > 0).sum(), (ev.real < 0).sum(), np.abs(np.abs(ev.real) - 1 + 1j * ev.imag).max()))
rg = gmres(A, b, N)
rb = bcg(A, b, N)
print("GMRES:", " ".join("%.1e" % v for v in rg))
print("BCG  :", " ".join("%.1e" % v for v in rb))

fig, ax = plt.subplots(figsize=(5.4, 3.8))
n = np.arange(N + 1)
ax.semilogy(n, rb, "-o", color=ACCENT2, ms=4, mfc="white", mew=0.9, lw=1.0, label="BCG")
ax.semilogy(n, rg, "-o", color=BLACK, ms=3, lw=1.0, label="GMRES")
ax.set_xlim(0, N)
ax.set_ylim(1e-16, 1e5)
ax.set_xticks([0, 5, 10, 15, 20, 25])
ax.set_yticks([1e-15, 1e-10, 1e-5, 1e0, 1e5])
ax.set_xlabel("$n$")
ax.set_ylabel(r"$\|r_n\|$")
ax.legend(loc="upper right")
save(fig, "fig39-2-gmres-bcg")
