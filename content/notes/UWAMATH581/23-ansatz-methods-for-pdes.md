---
title: "Survey of Ansatz Methods for PDEs"
weight: 230
---

# Survey of Ansatz Methods for PDEs

Here we give a brief survey of ansatz methods for PDEs. The ideas are familiar from [ansatz methods for BVPs](15-ansatz-methods.md), and involve similar calculations and setups, just in higher dimensions. For more, see Trefethen, *Spectral Methods in MATLAB* (2000) for an introduction to spectral methods, and Braess, *Finite Elements* (2001) for a mathematical treatment or Zienkiewicz, Taylor, and Zhu, *The Finite Element Method: Its Basis and Fundamentals* (2013) for a more hands-on treatment of finite elements.

As a prototypical example, we'll consider the Poisson equation once more:

{{< katex display >}}
\begin{aligned}
-\nabla^2 u &= f && \text{in } \Omega \\
u &= 0 && \text{on } \partial\Omega
\end{aligned}
{{< /katex >}}

where {{< katex >}} \Omega \subseteq \mathbb{R}^2 {{< /katex >}} is a bounded open set whose boundary {{< katex >}} \partial\Omega {{< /katex >}} is Lipschitz (i.e. locally, it's the graph of a Lipschitz function).

<p align="center"> <img alt="img/amath581/poisson_domain_general.svg" src="/r/img/amath581/poisson_domain_general.svg" width="350" /> </p>

<p align="center"><em>A generic domain {{< katex >}} \Omega {{< /katex >}}. The PDE holds in the interior of {{< katex >}} \Omega {{< /katex >}} (shaded) and the Dirichlet boundary condition on {{< katex >}} \partial\Omega {{< /katex >}}. The arrows show the outward unit normal vector {{< katex >}} n(x) {{< /katex >}} at a few points {{< katex >}} x \in \partial\Omega {{< /katex >}}.</em></p>

## The Weak Form

Very much like for [BVPs](16-finite-element-method.md#weak-forms-and-weak-solutions), we can work with the PDE above or with its weak form. Multiplying the PDE by a test function \\( v \\) and integrating by parts (i.e. using Green's first identity),

{{< katex display >}}
\int_\Omega (-\nabla^2 u) v \, \dd x = \int_\Omega \nabla u \cdot \nabla v \, \dd x - \int_{\partial\Omega} v \, \nabla u \cdot n \, \dd S
{{< /katex >}}

where {{< katex >}} n(x) {{< /katex >}} is the outward unit normal to {{< katex >}} \partial\Omega {{< /katex >}}. As for BVPs, if we assume {{< katex >}} v = 0 {{< /katex >}} on {{< katex >}} \partial\Omega {{< /katex >}}, then the boundary term vanishes and we end up with the weak form.

> [!NOTE]
>
> ### Definition: **Weak Form of the Poisson Equation**
>
> {{< katex display >}}
\int_\Omega \nabla u \cdot \nabla v \, \dd x = \int_\Omega f v \, \dd x
\qquad \text{for all } v \in H^1_0(\Omega)
{{< /katex >}}
>
> where {{< katex >}} H^1_0(\Omega) {{< /katex >}} is the set of test functions with {{< katex >}} \int_\Omega \left( |v|^2 + |\nabla v|^2 \right) \dd x < +\infty {{< /katex >}} and {{< katex >}} v = 0 {{< /katex >}} on {{< katex >}} \partial\Omega {{< /katex >}}.

{{< katex >}} H^1_0(\Omega) {{< /katex >}} is an example of what are called **Sobolev spaces** in PDEs and numerical analysis. Two typical examples of test functions:

<p align="center"> <img alt="img/amath581/poisson_domain_test_functions.webp" src="/r/img/amath581/poisson_domain_test_functions.webp" width="500" /> </p>

<p align="center"><em>Test functions {{< katex >}} v {{< /katex >}} drawn as surfaces over {{< katex >}} \Omega {{< /katex >}}, both vanishing on {{< katex >}} \partial\Omega {{< /katex >}}: a smooth bump whose support (dashed circle) lies inside {{< katex >}} \Omega {{< /katex >}}, and a tent function {{< katex >}} \phi_j {{< /katex >}} that equals one at the node {{< katex >}} x_j {{< /katex >}} of a triangular mesh, is linear on each triangle, and vanishes outside the patch of six triangles sharing {{< katex >}} x_j {{< /katex >}}.</em></p>

## Spectral Methods

When the domain {{< katex >}} \Omega {{< /katex >}} is simple, e.g. a rectangle, we can often solve PDEs like the Poisson equation very efficiently with spectral methods. For example, take {{< katex >}} \Omega = (0, \pi)^2 {{< /katex >}} and observe that the Fourier sine functions

{{< katex display >}}
\psi_{m,n}(x, y) = \sin(mx) \sin(ny) \qquad m, n = 1, 2, \ldots
{{< /katex >}}

satisfy the boundary conditions, {{< katex >}} \psi_{m,n} = 0 {{< /katex >}} on {{< katex >}} \partial\Omega {{< /katex >}}, and moreover

{{< katex display >}}
-\nabla^2 \psi_{m,n} = (m^2 + n^2) \psi_{m,n}
{{< /katex >}}

In other words, these functions are precisely the eigenfunctions of {{< katex >}} -\nabla^2 {{< /katex >}} (with zero Dirichlet boundary conditions), with eigenvalues {{< katex >}} m^2 + n^2 {{< /katex >}}. So if we write

{{< katex display >}}
u(x, y) = \sum_{m,n=1}^{N} c_{m,n} \psi_{m,n}(x, y)
\qquad \text{and} \qquad
f(x, y) = \sum_{m,n=1}^{N} f_{m,n} \psi_{m,n}(x, y)
{{< /katex >}}

and plug them into the PDE, we get

{{< katex display >}}
\sum_{m,n=1}^{N} (m^2 + n^2) c_{m,n} \psi_{m,n} = \sum_{m,n=1}^{N} f_{m,n} \psi_{m,n}
{{< /katex >}}

The {{< katex >}} \psi_{m,n} {{< /katex >}} are linearly independent (in fact orthogonal), so we can match coefficients on both sides:

{{< katex display >}}
(m^2 + n^2) c_{m,n} = f_{m,n} \quad \Rightarrow \quad c_{m,n} = \frac{f_{m,n}}{m^2 + n^2}
{{< /katex >}}

Computing the {{< katex >}} c_{m,n} {{< /katex >}} is nearly trivial, so the main computational cost is in computing the basis coefficients {{< katex >}} f_{m,n} {{< /katex >}} of the right-hand side. On rectangular domains this can be done very efficiently with fast Fourier (sine) transforms, in {{< katex >}} \mathcal{O}(N^2 \log N) {{< /katex >}} operations, i.e. nearly linear in the number of unknowns {{< katex >}} N^2 {{< /katex >}}. On top of that, if the solution \\( u \\) is smooth, the truncated sum converges very quickly, giving a method that's fast and accurate at the same time.

> [!TIP]
>
> On simple domains and for smooth problems, spectral methods are really hard to beat.

The course notebook `poisson_2d_spectral.ipynb` demonstrates both properties. It takes the smooth manufactured solution {{< katex >}} u(x, y) = g(x) g(y) {{< /katex >}} with {{< katex >}} g(x) = \sin(x) / (1.2 - \cos(x)) {{< /katex >}}, computes {{< katex >}} f = -\nabla^2 u {{< /katex >}}, and samples \\( f \\) on the uniform grid {{< katex >}} x_j = j\pi/(N+1) {{< /katex >}}, {{< katex >}} y_k = k\pi/(N+1) {{< /katex >}} for {{< katex >}} j, k = 1, \ldots, N {{< /katex >}}. On this grid, mapping between the values of \\( f \\) and the coefficients {{< katex >}} f_{m,n} {{< /katex >}} (and between the {{< katex >}} c_{m,n} {{< /katex >}} and the values of \\( u \\)) is precisely a 2D discrete sine transform. So the entire solver is a forward transform, a division by {{< katex >}} m^2 + n^2 {{< /katex >}}, and an inverse transform.

<p align="center"> <img alt="img/amath581/poisson_spectral_solution.webp" src="/r/img/amath581/poisson_spectral_solution.webp" width="100%" /> </p>

<p align="center"><em>The right-hand side {{< katex >}} f {{< /katex >}} (left), the spectral solution with {{< katex >}} N = 64 {{< /katex >}} (middle), and its error (right), which is at the level of round-off.</em></p>

<p align="center" style="display: flex; gap: 2%;"> <img alt="img/amath581/poisson_spectral_convergence.svg" src="/r/img/amath581/poisson_spectral_convergence.svg" width="49%" style="min-width: 0" /> <img alt="img/amath581/poisson_spectral_timing.svg" src="/r/img/amath581/poisson_spectral_timing.svg" width="49%" style="min-width: 0" /> </p>

<p align="center"><em>Left: maximum error on the grid versus the number of modes {{< katex >}} N {{< /katex >}} in each direction, compared to the {{< katex >}} \mathcal{O}(N^{-2}) {{< /katex >}} rate of a second-order finite difference method. Right: run time versus {{< katex >}} N {{< /katex >}}, compared to {{< katex >}} \mathcal{O}(N^2 \log N) {{< /katex >}} and {{< katex >}} \mathcal{O}(N^2) {{< /katex >}} reference lines.</em></p>

- The error decays exponentially in \\( N \\) and reaches machine precision at {{< katex >}} N \approx 55 {{< /katex >}}, while a [second-order finite difference method](20-poisson-2d-part-2.md#convergence) would still have an error of order {{< katex >}} 10^{-3} {{< /katex >}} at {{< katex >}} N = 80 {{< /katex >}}.
- The run time follows the {{< katex >}} \mathcal{O}(N^2 \log N) {{< /katex >}} scaling, and problems with more than {{< katex >}} 10^7 {{< /katex >}} unknowns are solved in under a second.

## Finite Element Methods

For irregular problems, like generic domains or solutions that aren't very smooth, we often use a finite element method, the extension of the [method for BVPs](16-finite-element-method.md#the-finite-element-method). Consider once more a generic domain like the one above, and a set of mesh points in it, some in the interior and some on the boundary.

<p align="center" style="display: flex; align-items: center; gap: 2%;"> <img alt="img/amath581/poisson_domain_mesh.svg" src="/r/img/amath581/poisson_domain_mesh.svg" width="45%" style="min-width: 0" /> <img alt="img/amath581/poisson_domain_mesh_tent.svg" src="/r/img/amath581/poisson_domain_mesh_tent.svg" width="53%" style="min-width: 0" /> </p>

<p align="center"><em>Left: a cartoon of a triangular finite element mesh on {{< katex >}} \Omega {{< /katex >}} with 13 mesh points, 9 on the boundary {{< katex >}} \partial\Omega {{< /katex >}} and 4 in the interior, and 15 triangles (elements). One element {{< katex >}} T_k {{< /katex >}} and one interior node {{< katex >}} \vec{x}_j {{< /katex >}} are highlighted. The mesh only approximates {{< katex >}} \Omega {{< /katex >}}: the curved boundary is replaced by a polygon. Right: the same mesh in 3D with the tent function {{< katex >}} \phi_j {{< /katex >}} of the node {{< katex >}} \vec{x}_j {{< /katex >}}, which is linear on each triangle, one at {{< katex >}} \vec{x}_j {{< /katex >}}, and zero at all other nodes, so it's supported on the patch of triangles sharing {{< katex >}} \vec{x}_j {{< /katex >}}.</em></p>

From here on, bold letters denote points in {{< katex >}} \mathbb{R}^2 {{< /katex >}}, e.g. {{< katex >}} \vec{x} = (x, y) {{< /katex >}} and {{< katex >}} \vec{x}_n = (x_n, y_n) {{< /katex >}}, to distinguish them from the scalar coordinates \\( x \\) and \\( y \\). Let {{< katex >}} \{ \vec{x}_n \}_{n=0}^{N} {{< /katex >}} be a collection of nodes in {{< katex >}} \overline{\Omega} {{< /katex >}}, and let {{< katex >}} \mathcal{I} \subset \{0, \ldots, N\} {{< /katex >}} be the indices of the interior nodes, i.e. those not on {{< katex >}} \partial\Omega {{< /katex >}}. We define basis functions {{< katex >}} \{ \phi_i \}_{i \in \mathcal{I}} {{< /katex >}} so that

{{< katex display >}}
\phi_i(\vec{x}_n) = \begin{cases}
1 & \text{if } i = n \\
0 & \text{otherwise}
\end{cases}
\qquad n = 0, \ldots, N
{{< /katex >}}

If we ask for the {{< katex >}} \phi_i {{< /katex >}} to be linear on each triangle of the mesh, we get precisely the 2D extension of the [hat functions](15-ansatz-methods.md#hat-functions). Now write

{{< katex display >}}
\hat{u}(\vec{x}) = \sum_{i \in \mathcal{I}} c_i \phi_i(\vec{x})
{{< /katex >}}

with the goal of computing the coefficients {{< katex >}} c_i {{< /katex >}}. All the basis functions are zero at the boundary nodes by definition, so {{< katex >}} \hat{u} {{< /katex >}} automatically satisfies the Dirichlet boundary condition. (More precisely, {{< katex >}} \hat{u} {{< /katex >}} vanishes on the polygonal boundary of the mesh, which approximates {{< katex >}} \partial\Omega {{< /katex >}}.) Substituting this into the weak form and choosing {{< katex >}} v = \phi_j {{< /katex >}} for each {{< katex >}} j \in \mathcal{I} {{< /katex >}} gives the system of equations

{{< katex display >}}
\sum_{i \in \mathcal{I}} c_i \int_\Omega \nabla \phi_i \cdot \nabla \phi_j \, \dd \vec{x} = \int_\Omega f \phi_j \, \dd \vec{x} \qquad j \in \mathcal{I}
{{< /katex >}}

As in 1D, this is just a linear system {{< katex >}} A \vec{c} = \vec{f} {{< /katex >}}, where {{< katex >}} \vec{c} = (c_i)_{i \in \mathcal{I}} {{< /katex >}} and {{< katex >}} \vec{f} = (f_i)_{i \in \mathcal{I}} {{< /katex >}} with {{< katex >}} f_i = \int_\Omega f \phi_i \, \dd \vec{x} {{< /katex >}}. To compute {{< katex >}} \vec{c} {{< /katex >}}, we need the load vector entries {{< katex >}} f_i {{< /katex >}} and the [stiffness matrix](16-finite-element-method.md#computing-the-stiffness-matrix)

{{< katex display >}}
A_{ij} = \int_\Omega \nabla \phi_i \cdot \nabla \phi_j \, \dd \vec{x}
{{< /katex >}}

### Assembling the Stiffness Matrix

Most of the computational effort in setting up a finite element method goes into this step. Each {{< katex >}} \phi_i {{< /katex >}} is zero outside the few triangles that share the node {{< katex >}} \vec{x}_i {{< /katex >}}, so we break {{< katex >}} \Omega {{< /katex >}} into the triangles {{< katex >}} \{ T_k \}_{k=1}^{K} {{< /katex >}} formed by the mesh points. Let {{< katex >}} \mathcal{K}(i, j) \subset \{1, \ldots, K\} {{< /katex >}} be the indices of the triangles on which both {{< katex >}} \phi_i {{< /katex >}} and {{< katex >}} \phi_j {{< /katex >}} are nonzero; then

{{< katex display >}}
A_{ij} = \sum_{k \in \mathcal{K}(i,j)} \int_{T_k} \nabla \phi_i \cdot \nabla \phi_j \, \dd \vec{x}
{{< /katex >}}

The set {{< katex >}} \mathcal{K}(i, j) {{< /katex >}} is empty unless either

- {{< katex >}} i = j {{< /katex >}}, in which case it's the patch of triangles sharing {{< katex >}} \vec{x}_i {{< /katex >}}, or
- the nodes {{< katex >}} \vec{x}_i {{< /katex >}} and {{< katex >}} \vec{x}_j {{< /katex >}} are connected by an edge of the mesh, in which case it contains the (at most two) triangles sharing that edge.

So \\( A \\) is sparse, and we only need to compute the integrals for its nonzero entries. The rest of the work is bookkeeping of the nonzero indices, and computing the integrals:

- For piecewise linear {{< katex >}} \phi_i {{< /katex >}}, the integrals are easy, since each {{< katex >}} \nabla \phi_i {{< /katex >}} is constant on each triangle.
- For more complex settings, like nonlinear bases, we can use [quadrature rules](09-runge-kutta.md#quadrature) such as Gaussian quadrature after a change of coordinates.

Once \\( A \\) and {{< katex >}} \vec{f} {{< /katex >}} are computed, we solve the linear system. Because the ordering of the nodes, and so of the rows of \\( A \\), is essentially arbitrary, we typically can't use structured algorithms such as tridiagonal solves. Instead we often use sparse iterative solvers such as [CG or GMRES](22-kronecker-products.md#a-performance-comparison).
