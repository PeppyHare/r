---
title: "Kronecker Products and Vectorized Finite Difference Methods"
weight: 220
---

# Kronecker Products and Vectorized Finite Difference Methods

Our finite difference discretizations of 2D PDEs have led to *matrix equations*: a [Sylvester equation](20-poisson-2d-part-2.md#assembling-the-system-in-sylvester-form) for Poisson's equation and a [matrix ODE](21-wave-equation-2d.md#step-2-write-the-semi-discrete-pde-as-a-system-of-odes) for the wave equation. Specialized solvers exist for these, but they're often not the best choice for PDEs: our matrices are very sparse and can have low-rank structure that, e.g., Sylvester solvers may not exploit. (Bartels-Stewart works with dense matrices and costs {{< katex >}} \mathcal{O}(N^3) {{< /katex >}}.) So we'd often rather turn matrix equations into standard systems {{< katex >}} A \vec{u} = \vec{f} {{< /katex >}} or {{< katex >}} \vec{u}' = A \vec{u} {{< /katex >}} for a single long vector {{< katex >}} \vec{u} {{< /katex >}}. The main tool for this is the Kronecker product.

## The Kronecker Product and Vectorization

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

A few more properties that will come in handy:

> [!IMPORTANT]
>
> **Theorem: Properties of the Kronecker Product**
>
> - It's not commutative: {{< katex >}} A \otimes B \neq B \otimes A {{< /katex >}} in general, although the two have the same size.
> - **Mixed product property:** if the products {{< katex >}} AC {{< /katex >}} and {{< katex >}} BD {{< /katex >}} are defined, then
>
> {{< katex display >}}
(A \otimes B)(C \otimes D) = (AC) \otimes (BD)
{{< /katex >}}
>
> - {{< katex >}} (A \otimes B)^\top = A^\top \otimes B^\top {{< /katex >}}, and if \\( A \\) and \\( B \\) are invertible, {{< katex >}} (A \otimes B)^{-1} = A^{-1} \otimes B^{-1} {{< /katex >}}.

## Vectorizing Poisson's Equation in 2D

Recall the [Sylvester form](20-poisson-2d-part-2.md#assembling-the-system-in-sylvester-form) of the discretized 2D Poisson equation,

{{< katex display >}}
-\tilde{D}_y \tilde{U} - \tilde{U} \tilde{D}_x^\top = \tilde{F} \qquad \tilde{U}, \tilde{F} \in \mathbb{R}^{(M-1) \times (N+1)}
{{< /katex >}}

We can rewrite it as

{{< katex display >}}
-\tilde{D}_y \tilde{U} I_{N+1} - I_{M-1} \tilde{U} \tilde{D}_x^\top = \tilde{F}
{{< /katex >}}

where {{< katex >}} I_k {{< /katex >}} is the {{< katex >}} k \times k {{< /katex >}} identity. Applying the vectorization identity to each term,

{{< katex display >}}
\begin{aligned}
&-\left( I_{N+1} \otimes \tilde{D}_y \right) \operatorname{vec}(\tilde{U}) - \left( \tilde{D}_x \otimes I_{M-1} \right) \operatorname{vec}(\tilde{U}) \\
&\quad = \underbrace{-\left( I_{N+1} \otimes \tilde{D}_y + \tilde{D}_x \otimes I_{M-1} \right)}_{A} \underbrace{\operatorname{vec}(\tilde{U})}_{\tilde{\vec{u}}} = \underbrace{\operatorname{vec}(\tilde{F})}_{\tilde{\vec{f}}} \\
&\quad \Rightarrow \quad A \tilde{\vec{u}} = \tilde{\vec{f}}
\end{aligned}
{{< /katex >}}

This is completely equivalent to the Sylvester problem, but in standard form. And since {{< katex >}} \tilde{D}_x {{< /katex >}} and {{< katex >}} \tilde{D}_y {{< /katex >}} are sparse, \\( A \\) is very sparse too: every row of \\( A \\) corresponds to the [5-point stencil](17-intro-to-pdes.md#discretizing-the-whole-operator) at one unknown grid point, so it has at most 5 nonzeros per row. So we can solve the system with efficient sparse direct or iterative solvers.

### A Performance Comparison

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

## Vectorizing the Wave Equation in 2D

Next we return to the [matrix ODE](21-wave-equation-2d.md#step-2-write-the-semi-discrete-pde-as-a-system-of-odes) for the 2D wave equation,

{{< katex display >}}
U'(t) = V(t) \qquad V'(t) = \tilde{D} U(t) + U(t) \tilde{D}^\top \qquad U(0) = C \qquad V(0) = D
{{< /katex >}}

Writing {{< katex >}} \vec{u}(t) = \operatorname{vec}(U(t)) {{< /katex >}} and {{< katex >}} \vec{v}(t) = \operatorname{vec}(V(t)) {{< /katex >}}, the vectorization identity gives

{{< katex display >}}
\operatorname{vec}\left( \tilde{D} U I_{N+1} + I_{N+1} U \tilde{D}^\top \right) = L \vec{u} \qquad L = I_{N+1} \otimes \tilde{D} + \tilde{D} \otimes I_{N+1} \in \mathbb{R}^{(N+1)^2 \times (N+1)^2}
{{< /katex >}}

so the matrix ODE becomes the standard linear ODE system

{{< katex display >}}
\vec{w}'(t) = B \vec{w}(t) \qquad
\vec{w} = \begin{bmatrix} \vec{u} \\ \vec{v} \end{bmatrix} \qquad
B = \begin{bmatrix} 0 & I \\ L & 0 \end{bmatrix} \qquad
\vec{w}(0) = \begin{bmatrix} \operatorname{vec}(C) \\ \operatorname{vec}(D) \end{bmatrix}
{{< /katex >}}

Just like for Poisson's equation, \\( L \\), and therefore \\( B \\), is very sparse. Applied to this system, the [θ-method](21-wave-equation-2d.md#the-θ-method) reads

{{< katex display >}}
\big( I - \theta \Delta t B \big) \vec{w}^{k+1} = \big( I + (1 - \theta) \Delta t B \big) \vec{w}^k
{{< /katex >}}

and the Sylvester equation for {{< katex >}} U^{k+1} {{< /katex >}} becomes the sparse linear system

{{< katex display >}}
\big( I - \theta^2 \Delta t^2 L \big) \vec{u}^{k+1} = \vec{u}^k + \Delta t \vec{v}^k + \theta (1 - \theta) \Delta t^2 L \vec{u}^k
{{< /katex >}}

This gives an alternative implementation of the method. Since the matrix {{< katex >}} I - \theta^2 \Delta t^2 L {{< /katex >}} doesn't change from one step to the next, it can be factored once with a sparse LU decomposition before time stepping begins, and then each time step only requires a forward and a backward substitution.

### Stability of the θ-Method

The vectorized form also lets us explain the behavior of the three methods in the [numerical experiments](21-wave-equation-2d.md#numerical-experiments) from last time, since it's a linear ODE system of the kind we studied in [Part I](08-stiffness.md#stability-for-systems) of the course. Applying the θ-method to the [test ODE](07-absolute-stability.md#absolute-stability-on-the-test-ode) {{< katex >}} w' = \lambda w {{< /katex >}} gives

{{< katex display >}}
w^{k+1} = w^k + \Delta t \big( (1 - \theta) \lambda w^k + \theta \lambda w^{k+1} \big)
\quad \Rightarrow \quad
w^{k+1} = R(\lambda \Delta t) w^k
\qquad R(z) = \frac{1 + (1 - \theta) z}{1 - \theta z}
{{< /katex >}}

So we need to know the eigenvalues of \\( B \\). If {{< katex >}} L \vec{q} = \mu \vec{q} {{< /katex >}}, then

{{< katex display >}}
B \begin{bmatrix} \vec{q} \\ \lambda \vec{q} \end{bmatrix}
= \begin{bmatrix} \lambda \vec{q} \\ \mu \vec{q} \end{bmatrix}
= \lambda \begin{bmatrix} \vec{q} \\ \lambda \vec{q} \end{bmatrix}
\qquad \text{whenever} \qquad \lambda^2 = \mu
{{< /katex >}}

To find the eigenvalues of \\( L \\) we use its Kronecker structure. If {{< katex >}} \tilde{D} \vec{q}_i = \mu_i \vec{q}_i {{< /katex >}} for {{< katex >}} i = 0, \ldots, N {{< /katex >}}, then the mixed product property gives

{{< katex display >}}
L (\vec{q}_j \otimes \vec{q}_i) = (I_{N+1} \vec{q}_j) \otimes (\tilde{D} \vec{q}_i) + (\tilde{D} \vec{q}_j) \otimes (I_{N+1} \vec{q}_i) = (\mu_i + \mu_j)(\vec{q}_j \otimes \vec{q}_i)
{{< /katex >}}

i.e. the eigenvalues of \\( L \\) are the sums {{< katex >}} \mu_i + \mu_j {{< /katex >}} of pairs of eigenvalues of {{< katex >}} \tilde{D} {{< /katex >}}, with eigenvectors {{< katex >}} \vec{q}_j \otimes \vec{q}_i {{< /katex >}}. Following the [calculation for the heat equation](18-method-of-lines.md#stiffness-of-the-semi-discrete-system), but with cosines in place of sines to match the Neumann conditions, one can show that the eigenvectors of {{< katex >}} \tilde{D} {{< /katex >}} are

{{< katex display >}}
\vec{q}_j = \big( \cos(j \pi x_0), \ldots, \cos(j \pi x_N) \big)
\qquad
\mu_j = -\frac{4}{h^2} \sin^2\left( \frac{j \pi h}{2} \right)
\qquad j = 0, \ldots, N
{{< /katex >}}

So the eigenvalues of \\( L \\) are all real and non-positive, {{< katex >}} \mu \leq 0 {{< /katex >}}, with the most negative one equal to {{< katex >}} -8/h^2 {{< /katex >}}. The eigenvalues of \\( B \\) are then {{< katex >}} \lambda = \pm i\omega {{< /katex >}} with {{< katex >}} \omega = \sqrt{-\mu} \geq 0 {{< /katex >}}: they lie on the **imaginary axis**. This is the discrete analogue of the fact that solutions of the wave equation oscillate without growing or decaying.

Now a direct calculation shows that, for every {{< katex >}} \omega > 0 {{< /katex >}},

{{< katex display >}}
|R(i\omega \Delta t)|^2 = \frac{1 + (1 - \theta)^2 \omega^2 \Delta t^2}{1 + \theta^2 \omega^2 \Delta t^2}
\quad
\begin{cases}
> 1 & \text{if } \theta < 1/2 \\
= 1 & \text{if } \theta = 1/2 \\
< 1 & \text{if } \theta > 1/2
\end{cases}
{{< /katex >}}

since {{< katex >}} (1 - \theta)^2 > \theta^2 {{< /katex >}} exactly when {{< katex >}} \theta < 1/2 {{< /katex >}}. We conclude:

- **Forward Euler**, and in fact any {{< katex >}} \theta < 1/2 {{< /katex >}}, is unstable for the wave equation *for every* {{< katex >}} \Delta t > 0 {{< /katex >}}: all oscillatory modes are amplified at every step. Reducing {{< katex >}} \Delta t {{< /katex >}} only slows down the growth.
- **Backward Euler**, and any {{< katex >}} \theta > 1/2 {{< /katex >}}, is stable for every {{< katex >}} \Delta t {{< /katex >}}, but it damps all oscillatory modes, an effect known as **numerical dissipation**. The numerical waves lose amplitude over time, even though the true solution doesn't.
- **Crank-Nicolson** is stable for every {{< katex >}} \Delta t {{< /katex >}} and neither amplifies nor damps the modes, mimicking the behavior of the true solution.

These are precisely the behaviors of the energy we observed in the [experiments](21-wave-equation-2d.md#numerical-experiments).

> [!IMPORTANT]
>
> The wave equation is the prototypical example of a [hyperbolic PDE](17-intro-to-pdes.md#hyperbolic-pdes). For such problems, the choice of time integrator should be guided by the location of the eigenvalues of the semi-discrete system on the *imaginary axis*, rather than on the negative real axis as was the case for the [heat equation](18-method-of-lines.md#stiffness-of-the-semi-discrete-system).
