"""Lecture 1: the change-of-basis diagram for multiplication by A^{-1} and A."""
import numpy as np
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2


def change_of_basis(left, right, top, bottom):
    """Two circles holding two coordinate descriptions of b, joined by labelled arrows.

    left/right are lists of text lines; top/bottom label the arrows.
    """
    fig, ax = plt.subplots(figsize=(5.6, 2.2))
    r, cx, h = 1.2, 2.5, 0.78
    dx = np.sqrt(r**2 - h**2)
    for c, lines in ((-cx, left), (cx, right)):
        ax.add_patch(plt.Circle((c, 0), r, fill=False, ec=BLACK, lw=1.2))
        ax.text(c, 0, "\n".join(lines), ha="center", va="center", fontsize=8.5, linespacing=1.35)
    arrow = dict(arrowstyle="-|>", color=BLACK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=9)
    ax.annotate("", xy=(cx - dx, h), xytext=(-cx + dx, h), arrowprops=arrow)
    ax.annotate("", xy=(-cx + dx, -h), xytext=(cx - dx, -h), arrowprops=arrow)
    ax.text(0, h + 0.1, top, ha="center", va="bottom", fontsize=9)
    ax.text(0, -h - 0.1, bottom, ha="center", va="top", fontsize=9)
    ax.set_xlim(-cx - r - 0.05, cx + r + 0.05)
    ax.set_ylim(-r - 0.25, r + 0.25)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig


if __name__ == "__main__":
    fig = change_of_basis(
        [r"$b$:", "coefficients of", r"the expansion of $b$", r"in $\{e_1,\ldots,e_m\}$"],
        [r"$A^{-1}b$:", "coefficients of", r"the expansion of $b$", r"in $\{a_1,\ldots,a_m\}$"],
        r"multiplication by $A^{-1}$",
        r"multiplication by $A$",
    )
    save(fig, "lec01-change-of-basis")
