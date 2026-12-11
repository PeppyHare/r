---
title: "Solving Poisson's Equation in 2D: Part II"
weight: 200
---

# Solving Poisson's Equation in 2D: Part II

[Last time](19-poisson-2d-part-1.md) we introduced a finite difference discretization of the 2D Poisson equation and reduced it to a matrix equation in the so-called **Sylvester form**. But our first approach was flawed: the boundary conditions were polluted, and the method didn't converge. Here we fix that, and discuss strategies for solving the resulting linear systems.

## Eliminating the Boundary Unknowns

The fix is to eliminate the boundary unknowns *before* assembling the matrix equation, so that every remaining equation is the discretized PDE at an unknown grid point. This is quite different from BVPs, where we could impose boundary conditions directly by replacing the corresponding rows of the linear system and right-hand side.

### Ghost Points

Recall that the zero Neumann conditions on the left and right of the domain imply

{{< katex display >}}
u_{m,-1} = u_{m,1} \qquad u_{m,N+1} = u_{m,N-1}
{{< /katex >}}

so we can remove the ghost points {{< katex >}} u_{m,-1} {{< /katex >}} and {{< katex >}} u_{m,N+1} {{< /katex >}} entirely, by substituting these values into the centered difference formulae at the nodes \\( n = 0 \\) and \\( n = N \\):

{{< katex display >}}
\begin{aligned}
\frac{1}{\Delta x^2} \left( u_{m,-1} - 2u_{m,0} + u_{m,1} \right) &= \frac{1}{\Delta x^2} \left( -2u_{m,0} + 2u_{m,1} \right) \\
\frac{1}{\Delta x^2} \left( u_{m,N-1} - 2u_{m,N} + u_{m,N+1} \right) &= \frac{1}{\Delta x^2} \left( 2u_{m,N-1} - 2u_{m,N} \right)
\end{aligned}
{{< /katex >}}

That is, the ghost columns of \\( U \\) and the ghost rows and columns of {{< katex >}} D_x {{< /katex >}} are removed, and their contributions are folded into the first and last rows of

{{< katex display >}}
\tilde{D}_x = \frac{1}{\Delta x^2} \begin{bmatrix}
-2 & 2 & & & & & \\
1 & -2 & 1 & & & & \\
& 1 & -2 & 1 & & & \\
& & \ddots & \ddots & \ddots & & \\
& & & 1 & -2 & 1 & \\
& & & & 1 & -2 & 1 \\
& & & & & 2 & -2
\end{bmatrix} \in \mathbb{R}^{(N+1) \times (N+1)}
{{< /katex >}}

whose rows and columns are now indexed by \\( n = 0, \ldots, N \\).

### Dirichlet Rows

Similarly, we eliminate the Dirichlet rows. Since {{< katex >}} u_{0,n} = 0 {{< /katex >}} and {{< katex >}} u_{M,n} = 1 {{< /katex >}} are known, the centered differences in \\( y \\) at the nodes next to the boundaries become

{{< katex display >}}
\begin{aligned}
\frac{1}{\Delta y^2} \left( u_{0,n} - 2u_{1,n} + u_{2,n} \right) &= \frac{1}{\Delta y^2} \left( -2u_{1,n} + u_{2,n} \right) \\
\frac{1}{\Delta y^2} \left( u_{M-2,n} - 2u_{M-1,n} + u_{M,n} \right) &= \frac{1}{\Delta y^2} \left( u_{M-2,n} - 2u_{M-1,n} \right) + \frac{1}{\Delta y^2}
\end{aligned}
{{< /katex >}}

where the known boundary contributions will be moved to the right-hand side. What remains is the matrix obtained by deleting the first and last rows and columns of {{< katex >}} D_y {{< /katex >}},

{{< katex display >}}
\tilde{D}_y = \frac{1}{\Delta y^2} \begin{bmatrix}
-2 & 1 & & & \\
1 & -2 & 1 & & \\
& \ddots & \ddots & \ddots & \\
& & 1 & -2 & 1 \\
& & & 1 & -2
\end{bmatrix} \in \mathbb{R}^{(M-1) \times (M-1)}
{{< /katex >}}

whose rows and columns are indexed by \\( m = 1, \ldots, M-1 \\). The remaining unknowns are collected in the matrix

{{< katex display >}}
\tilde{U} = (u_{m,n}) \qquad m = 1, \ldots, M-1, \quad n = 0, \ldots, N \qquad \tilde{U} \in \mathbb{R}^{(M-1) \times (N+1)}
{{< /katex >}}

### Assembling the System in Sylvester Form

We can finally combine the differentiation matrices into a single matrix equation approximating the Poisson problem:

{{< katex display >}}
-\underbrace{\tilde{D}_y \tilde{U}}_{\approx \, \partial_{yy} u} - \underbrace{\tilde{U} \tilde{D}_x^\top}_{\approx \, \partial_{xx} u} = \tilde{F}
{{< /katex >}}

where {{< katex >}} \tilde{F} \in \mathbb{R}^{(M-1) \times (N+1)} {{< /katex >}} has entries

{{< katex display >}}
\tilde{F}_{m,n} = \begin{cases}
f(y_m, x_n) & m = 1, \ldots, M-2 \\[2pt]
f(y_{M-1}, x_n) + \dfrac{1}{\Delta y^2} & m = M-1
\end{cases}
\qquad n = 0, \ldots, N
{{< /katex >}}

The extra term in the last row is the contribution of the top Dirichlet value {{< katex >}} u_{M,n} = 1 {{< /katex >}}; the bottom value {{< katex >}} u_{0,n} = 0 {{< /katex >}} contributes nothing to the first row. For general Dirichlet data {{< katex >}} u(0, x) = g_0(x) {{< /katex >}} and {{< katex >}} u(1, x) = g_1(x) {{< /katex >}} we'd add {{< katex >}} g_0(x_n) / \Delta y^2 {{< /katex >}} to the first row and {{< katex >}} g_1(x_n) / \Delta y^2 {{< /katex >}} to the last row of {{< katex >}} \tilde{F} {{< /katex >}}.

> [!TIP]
>
> At this point it's always a good idea to do some sanity checks, e.g. that the matrices and products have the right shapes:
>
> {{< katex display >}}
\tilde{D}_y \in \mathbb{R}^{(M-1) \times (M-1)}, \ \tilde{U} \in \mathbb{R}^{(M-1) \times (N+1)} \ \Rightarrow \ \tilde{D}_y \tilde{U} \in \mathbb{R}^{(M-1) \times (N+1)}
{{< /katex >}}
>
> {{< katex display >}}
\tilde{D}_x^\top \in \mathbb{R}^{(N+1) \times (N+1)} \ \Rightarrow \ \tilde{U} \tilde{D}_x^\top \in \mathbb{R}^{(M-1) \times (N+1)}
{{< /katex >}}
>
> and {{< katex >}} \tilde{F} \in \mathbb{R}^{(M-1) \times (N+1)} {{< /katex >}} by construction, so the equation makes sense.

Once {{< katex >}} \tilde{U} {{< /katex >}} is computed, we recover the full \\( U \\) by appending the Dirichlet rows {{< katex >}} u_{0,n} = 0 {{< /katex >}} and {{< katex >}} u_{M,n} = 1 {{< /katex >}} and, if desired, the ghost columns using {{< katex >}} u_{m,-1} = u_{m,1} {{< /katex >}}, {{< katex >}} u_{m,N+1} = u_{m,N-1} {{< /katex >}}.

> [!NOTE]
>
> ### Definition: **Sylvester Equation**
>
> A matrix equation of the form {{< katex >}} A X + X B = C {{< /katex >}} for an unknown matrix \\( X \\) is called a **Sylvester equation**. It can be solved with specialized solvers, such as `scipy.linalg.solve_sylvester` (which uses the Bartels-Stewart algorithm).

### Convergence

Now we can do a convergence study to make sure the method actually converges. On the same [manufactured solution](19-poisson-2d-part-1.md#a-critical-flaw) as last time (course notebook `poisson_2d_sylvester_elimination.ipynb`):

<p align="center"> <img alt="img/amath581/poisson_sylvester_solutions.webp" src="/r/img/amath581/poisson_sylvester_solutions.webp" width="100%" /> </p>

<p align="center"><em>Solutions with the boundary unknowns eliminated, for {{< katex >}} N = M = 8, 16, 32 {{< /katex >}}, compared with the exact solution (right). Now they converge.</em></p>

<p align="center"> <img alt="img/amath581/poisson_sylvester_convergence.svg" src="/r/img/amath581/poisson_sylvester_convergence.svg" width="450" /> </p>

<p align="center"><em>The maximum error decays like {{< katex >}} \mathcal{O}(\Delta x^2) {{< /katex >}}.</em></p>

| \\( N = M \\) | 4 | 8 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|---|
| max error | 2.78e-1 | 5.98e-2 | 1.44e-2 | 3.58e-3 | 8.95e-4 | 2.24e-4 |
| rate | | 2.22 | 2.05 | 2.01 | 2.00 | 2.00 |

Every finite difference formula is second-order accurate, so we expect {{< katex >}} \mathcal{O}(\Delta x^2 + \Delta y^2) = \mathcal{O}(N^{-2}) {{< /katex >}}, and that's what we get.

<p align="center"> <img alt="img/amath581/poisson_sylvester_errors.webp" src="/r/img/amath581/poisson_sylvester_errors.webp" width="100%" /> </p>

<p align="center"><em>The pointwise error for {{< katex >}} N = M = 8, 16, 32 {{< /katex >}}. It shrinks by about a factor of 4 each time the grid is refined.</em></p>

## Beyond Sylvester Solvers

Sylvester solvers exist, but they're often not the best choice for PDEs: our matrices are very sparse and can have low-rank structure that Sylvester solvers may not exploit. [Later](22-kronecker-products.md) we'll see how to rewrite the Sylvester form as a standard sparse linear system {{< katex >}} A \vec{u} = \vec{f} {{< /katex >}} using Kronecker products, and compare the performance of various solvers for it.
