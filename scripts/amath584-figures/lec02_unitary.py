"""Lecture 2: the change-of-basis diagram for multiplication by Q^* and Q."""
import numpy as np
from figstyle import plt, save, BLACK, GREY, LIGHT, ACCENT, ACCENT2
from lec01_matvec import change_of_basis

fig = change_of_basis(
    [r"$b$:", "coefficients of", r"the expansion of $b$", r"in $\{e_1,\ldots,e_m\}$"],
    [r"$Q^{\ast}b$:", "coefficients of", r"the expansion of $b$", r"in $\{q_1,\ldots,q_m\}$"],
    r"multiplication by $Q^{\ast}$",
    r"multiplication by $Q$",
)
save(fig, "lec02-change-of-basis-unitary")
