"""Lecture 32: direct vs iterative convergence schematic, and matrix-multiplication exponents."""
import numpy as np
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2

# ---- Figure 32.1: schematic of residual norm against work --------------------------------
fig, ax = plt.subplots(figsize=(5.4, 2.6))
top, bot = 1.0, 0.0
x_it, x_dir, x_end = 1.6, 5.0, 6.6
ax.plot([0, x_dir, x_dir, x_end - 0.5], [top, top, bot, bot], color=BLACK)
ax.plot([0, x_it, x_it + 1.0], [top, bot, bot], color=ACCENT, ls="--")
ax.text(x_end - 0.4, bot, r"$\cdots$", va="center", ha="left")
ax.text(x_it + 1.1, bot, r"$\cdots$", va="center", ha="left", color=ACCENT)
ax.text(2.6, top + 0.05, "direct", ha="center", va="bottom")
ax.text(1.05, 0.52, "iterative", ha="left", va="center", color=ACCENT)
ax.set_xlim(0, 7.4)
ax.set_ylim(-0.22, 1.2)
ax.set_xticks([x_dir])
ax.set_xticklabels([r"$O(m^3)$"])
ax.set_yticks([bot, top])
ax.set_yticklabels([r"$O(\epsilon_{\mathrm{machine}})$", r"$O(1)$"])
ax.set_xlabel(r"work $\longrightarrow$")
ax.set_ylabel("norm of residual\n(log scale)")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "fig32-1-direct-vs-iterative")

# ---- Figure 32.2: best known exponent for dense matrix multiplication / Ax = b ------------
# (year, exponent) at each improvement, up to the mid-1990s when the book was written.
hist = [
    (1969, 2.808),  # Strassen
    (1978, 2.796),  # Pan
    (1979, 2.780),  # Bini, Capovani, Lotti, Romani
    (1981, 2.522),  # Schonhage
    (1982, 2.496),  # Coppersmith & Winograd
    (1986, 2.479),  # Strassen
    (1987, 2.376),  # Coppersmith & Winograd
]
years = [1940] + [y for y, _ in hist] + [1996]
expo = [3.0] + [w for _, w in hist]
fig, ax = plt.subplots(figsize=(5.4, 2.6))
ax.step(years, expo + [expo[-1]], where="post", color=BLACK)
ax.set_xlim(1940, 2000)
ax.set_ylim(2.0, 3.05)
ax.set_xticks(range(1940, 2001, 10))
ax.set_yticks([2.0, 2.5, 3.0])
ax.set_yticks(np.arange(2.0, 3.01, 0.1), minor=True)
ax.grid(True, which="both", color=LIGHT, lw=0.5, ls=":")
ax.set_xlabel("year")
ax.set_ylabel("exponent")
ax.annotate(r"$\log_2 7 \approx 2.81$", (1969, 2.808), xytext=(1954, 2.62),
            arrowprops=dict(arrowstyle="-", color=GREY, lw=0.6), color=BLACK)
ax.annotate(r"$2.376$", (1987, 2.376), xytext=(1978, 2.2),
            arrowprops=dict(arrowstyle="-", color=GREY, lw=0.6), color=BLACK)
save(fig, "fig32-2-exponent-history")
