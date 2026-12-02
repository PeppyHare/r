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

## Turning the Sylvester Form into a Single System

Sylvester solvers exist, but they're often not the best choice for PDEs: our matrices are very sparse and can have low-rank structure that Sylvester solvers may not exploit. (Bartels-Stewart works with dense matrices and costs {{< katex >}} \mathcal{O}(N^3) {{< /katex >}}.) So we'd often rather turn the Sylvester equation into a standard linear system {{< katex >}} A \vec{u} = \vec{f} {{< /katex >}}. The tool for this is the Kronecker product.

> [!NOTE]
>
> ### Definition: **Kronecker Product**
>
> Given {{< katex >}} A \in \mathbb{R}^{p \times q} {{< /katex >}} and {{< katex >}} B \in \mathbb{R}^{r \times s} {{< /katex >}}, their **Kronecker product** is the block matrix
>
> {{< katex display >}}
A \otimes B = \begin{bmatrix}
a_{11} B & a_{12} B & \cdots & a_{1q} B \\
a_{21} B & a_{22} B & \cdots & a_{2q} B \\
\vdots & \vdots & \ddots & \vdots \\
a_{p1} B & a_{p2} B & \cdots & a_{pq} B
\end{bmatrix} \in \mathbb{R}^{pr \times qs}
{{< /katex >}}
>
> i.e. the \\( (i, j) \\)-th block of {{< katex >}} A \otimes B {{< /katex >}} is \\( B \\) scaled by {{< katex >}} a_{ij} {{< /katex >}}.

For example,

{{< katex display >}}
\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} \otimes \begin{bmatrix} 0 & 5 \\ 6 & 7 \end{bmatrix}
= \begin{bmatrix}
0 & 5 & 0 & 10 \\
6 & 7 & 12 & 14 \\
0 & 15 & 0 & 20 \\
18 & 21 & 24 & 28
\end{bmatrix}
{{< /katex >}}

The Kronecker product is not commutative: {{< katex >}} A \otimes B \neq B \otimes A {{< /katex >}} in general, although the two have the same size.

The reason we care is the following very useful identity, which uses the **vectorization** {{< katex >}} \operatorname{vec}(X) {{< /katex >}} of a matrix: stack its columns into one long vector. For {{< katex >}} X \in \mathbb{R}^{q \times r} {{< /katex >}},

{{< katex display >}}
\operatorname{vec}(X) = (X_{1,1}, X_{2,1}, \ldots, X_{q,1}, \, X_{1,2}, \ldots, X_{q,2}, \, \ldots, \, X_{1,r}, \ldots, X_{q,r})^\top \in \mathbb{R}^{qr}
{{< /katex >}}

so the first \\( q \\) entries are the first column of \\( X \\), the next \\( q \\) the second column, and so on: {{< katex >}} X_{i,j} {{< /katex >}} is entry {{< katex >}} i + (j-1)q {{< /katex >}} of {{< katex >}} \operatorname{vec}(X) {{< /katex >}}. For example,

{{< katex display >}}
\operatorname{vec}\left( \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} \right) = (1, 3, 2, 4)^\top
{{< /katex >}}

> [!IMPORTANT]
>
> **Theorem: Vectorization of a Matrix Product**
>
> For {{< katex >}} A \in \mathbb{R}^{p \times q} {{< /katex >}}, {{< katex >}} X \in \mathbb{R}^{q \times r} {{< /katex >}}, and {{< katex >}} B \in \mathbb{R}^{r \times s} {{< /katex >}},
>
> {{< katex display >}}
\operatorname{vec}(A X B) = (B^\top \otimes A) \operatorname{vec}(X)
{{< /katex >}}

> [!WARNING]
>
> In NumPy, {{< katex >}} \operatorname{vec}(X) {{< /katex >}} is `X.flatten(order="F")` (column-major). The default `X.flatten()` stacks the *rows*, which corresponds to {{< katex >}} \operatorname{vec}(X^\top) {{< /katex >}}.

Rewrite the Sylvester equation as

{{< katex display >}}
-\tilde{D}_y \tilde{U} I_{N+1} - I_{M-1} \tilde{U} \tilde{D}_x^\top = \tilde{F}
{{< /katex >}}

where {{< katex >}} I_k {{< /katex >}} is the {{< katex >}} k \times k {{< /katex >}} identity. Applying the identity to each term,

{{< katex display >}}
\begin{aligned}
&-\left( I_{N+1} \otimes \tilde{D}_y \right) \operatorname{vec}(\tilde{U}) - \left( \tilde{D}_x \otimes I_{M-1} \right) \operatorname{vec}(\tilde{U}) \\
&\quad = \underbrace{-\left( I_{N+1} \otimes \tilde{D}_y + \tilde{D}_x \otimes I_{M-1} \right)}_{A} \underbrace{\operatorname{vec}(\tilde{U})}_{\tilde{\vec{u}}} = \underbrace{\operatorname{vec}(\tilde{F})}_{\tilde{\vec{f}}} \\
&\quad \Rightarrow \quad A \tilde{\vec{u}} = \tilde{\vec{f}}
\end{aligned}
{{< /katex >}}

This is completely equivalent to the Sylvester problem, but in standard form. And since {{< katex >}} \tilde{D}_x {{< /katex >}} and {{< katex >}} \tilde{D}_y {{< /katex >}} are sparse, \\( A \\) is very sparse too: at most 5 nonzeros per row, one for each point of the [5-point stencil](17-intro-to-pdes.md#discretizing-the-whole-operator). So we can solve the system with efficient sparse direct or iterative solvers.

### Comparing Solvers

The course notebook `poisson_2d_vectorized.ipynb` compares solvers on a {{< katex >}} 128 \times 128 {{< /katex >}} grid. There are {{< katex >}} (M-1)(N+1) = 16{,}383 {{< /katex >}} unknowns, and \\( A \\) has 81,403 nonzeros (about 5 per row): 0.99 MB in sparse (CSR) format, versus 2 GB for a dense \\( A \\). The two formulations agree to round-off ({{< katex >}} \sim 10^{-12} {{< /katex >}}), as they should, since they solve exactly the same discrete equations.

The solvers compared:

- **Sylvester:** `scipy.linalg.solve_sylvester` (Bartels-Stewart) on the dense {{< katex >}} \tilde{D}_y {{< /katex >}} and {{< katex >}} \tilde{D}_x {{< /katex >}}.
- **Sparse LU:** `scipy.sparse.linalg.splu` (SuperLU) factorization of \\( A \\), followed by triangular solves.
- **CG:** unpreconditioned conjugate gradients. CG requires a symmetric positive definite matrix, but \\( A \\) isn't symmetric because of the 2's in the first and last rows of {{< katex >}} \tilde{D}_x {{< /katex >}}. Multiplying the equations at the Neumann nodes \\( n = 0 \\) and \\( n = N \\) by {{< katex >}} \tfrac{1}{2} {{< /katex >}}, i.e. solving {{< katex >}} W A \tilde{\vec{u}} = W \tilde{\vec{f}} {{< /katex >}} with {{< katex >}} W = \operatorname{diag}(\tfrac{1}{2}, 1, \ldots, 1, \tfrac{1}{2}) \otimes I_{M-1} {{< /katex >}}, makes it symmetric positive definite without changing the solution.
- **GMRES:** unpreconditioned, applied directly to \\( A \\), with restart lengths 20 (the default) and 200.

The iterative solvers use a relative residual tolerance of {{< katex >}} 10^{-10} {{< /katex >}}. From the course's run of the notebook:

| solver | time [s] | peak memory [MB] | iterations | max error vs. exact |
|---|---|---|---|---|
| Sylvester (Bartels-Stewart) | 0.079 | 1.2 | – | 2.24e-4 |
| sparse LU (SuperLU) | 0.19 | 18.7 | – | 2.24e-4 |
| CG (symmetrized) | 0.45 | 0.6 | 536 | 2.24e-4 |
| GMRES, restart 20 | 16.1 | 5.0 | 5611 | 2.24e-4 |
| GMRES, restart 200 | 3.57 | 27.3 | 201 | 2.24e-4 |

- All the solvers produce the same solution up to the solver tolerance, and the error against the exact solution is the discretization error {{< katex >}} \mathcal{O}(\Delta x^2) {{< /katex >}} for all of them.
- Sylvester and sparse LU are both direct methods and are very fast at this size. The Sylvester solver works with dense {{< katex >}} 127 \times 127 {{< /katex >}} and {{< katex >}} 129 \times 129 {{< /katex >}} matrices, while sparse LU works with the {{< katex >}} 16{,}383 \times 16{,}383 {{< /katex >}} sparse matrix \\( A \\). The fill-in of the LU factors (far more nonzeros than the roughly 5 per row of \\( A \\)) dominates its memory use.
- Unpreconditioned CG converges in a few hundred iterations and needs very little memory (a handful of vectors of length {{< katex >}} (M-1)(N+1) {{< /katex >}}). The iteration count grows with the condition number of \\( A \\), which scales like {{< katex >}} \Delta x^{-2} {{< /katex >}}, so the iterations grow like \\( N \\) under refinement.
- GMRES is very sensitive to its restart length. With the default of 20 it needs thousands of iterations; with 200 it converges much faster, at the cost of storing 200 Krylov vectors (about {{< katex >}} 200 \times 16{,}383 \times 8 {{< /katex >}} bytes {{< katex >}} \approx 25 {{< /katex >}} MB). Since \\( A \\) can be symmetrized, CG is the better Krylov method for this problem.
- In practice, iterative methods are combined with a **preconditioner** (e.g. incomplete LU or multigrid), which reduces the iteration counts dramatically.
