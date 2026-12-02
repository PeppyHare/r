---
title: "Solving Poisson's Equation in 2D: Part I"
weight: 190
---

# Solving Poisson's Equation in 2D: Part I

We return to Poisson's equation, but now on a 2D domain. This is our first proper encounter with finite difference methods for PDEs, and with the details that come from partial derivatives in several directions.

Consider the second-order elliptic PDE

{{< katex display >}}
\begin{aligned}
-\partial_{xx} u(y, x) - \partial_{yy} u(y, x) = -\nabla^2 u(y, x) &= f(y, x) && (y, x) \in (0, 1)^2 \\
\partial_x u(y, 0) &= 0 \\
\partial_x u(y, 1) &= 0 \\
u(0, x) &= 0 \\
u(1, x) &= 1
\end{aligned}
{{< /katex >}}

That is, the Poisson equation on the unit box with Neumann boundary conditions on the left and right faces and Dirichlet conditions on the bottom and top faces. (Note the argument order \\( (y, x) \\): it matches the row/column order of the matrix \\( U \\) we'll store the solution in.) We'll discretize with finite differences, following the same [three steps](13-finite-differences.md#general-structure-of-a-finite-difference-method) as for BVPs.

<p align="center"> <img alt="img/amath581/poisson_domain.svg" src="/r/img/amath581/poisson_domain.svg" width="45%" style="min-width: 0" /> <img alt="img/amath581/poisson_grid_stencils.svg" src="/r/img/amath581/poisson_grid_stencils.svg" width="45%" style="min-width: 0" /> </p>

<p align="center"><em>Left: the domain. The PDE is imposed in the interior {{< katex >}} (0, 1)^2 {{< /katex >}} (shaded), Dirichlet conditions on the bottom and top faces, and Neumann conditions on the left and right faces. Right: a uniform grid with 5 points in {{< katex >}} x {{< /katex >}} and 6 in {{< katex >}} y {{< /katex >}}, showing interior nodes, Dirichlet nodes along the top and bottom (including the corners), Neumann nodes along the left and right, and ghost points (open circles) outside the Neumann faces. The highlighted stencils are the 5-point stencil for {{< katex >}} \nabla^2 u {{< /katex >}} at an interior node {{< katex >}} (m, n) {{< /katex >}}, the 3-point centered difference for {{< katex >}} \partial_x u {{< /katex >}} at a Neumann node (which uses a ghost point), and the single point where a Dirichlet value is imposed.</em></p>

## Step 1: Choosing a Grid

The problem is 2D and we need second derivatives in both \\( x \\) and \\( y \\), so a 2D grid is natural. Pick

{{< katex display >}}
\begin{aligned}
y_m &= m \Delta y, \quad m = 0, \ldots, M, \quad \Delta y = 1/M \\
x_n &= n \Delta x, \quad n = 0, \ldots, N, \quad \Delta x = 1/N
\end{aligned}
{{< /katex >}}

Since we have Neumann conditions on the left and right boundaries, we also include the [ghost points](14-variable-coefficient-bvp.md#step-1-a-uniform-grid) {{< katex >}} x_{-1} = -\Delta x {{< /katex >}} and {{< katex >}} x_{N+1} = (N+1)\Delta x {{< /katex >}}. (You could instead use one-sided difference formulae for the Neumann conditions, in which case you don't need ghost points.) The 2D mesh is then {{< katex >}} (y_m, x_n) {{< /katex >}} for \\( n = -1, \ldots, N+1 \\) and \\( m = 0, \ldots, M \\): we **tensorize** the 1D grids in each coordinate.

Write {{< katex >}} u_{m,n} \approx u(y_m, x_n) {{< /katex >}} and {{< katex >}} f_{m,n} = f(y_m, x_n) {{< /katex >}}. In this notation the {{< katex >}} u_{m,n} {{< /katex >}} are naturally stored as a matrix

{{< katex display >}}
U = (u_{m,n}) \in \mathbb{R}^{(M+1) \times (N+3)}
{{< /katex >}}

with \\( N + 3 \\) columns: \\( N + 1 \\) mesh points in \\( x \\) plus two ghost points. Rows of \\( U \\) correspond to \\( y \\), columns to \\( x \\).

## Step 2: Discretization

### Partial Derivatives in the Interior

At an interior point {{< katex >}} (y_m, x_n) {{< /katex >}}, away from the boundaries, the PDE reads

{{< katex display >}}
-\partial_{xx} u(y_m, x_n) - \partial_{yy} u(y_m, x_n) = f(y_m, x_n)
{{< /katex >}}

We estimate each partial derivative with the centered difference formula in the pertinent direction, for \\( m = 1, \ldots, M-1 \\) and \\( n = 0, \ldots, N \\):

{{< katex display >}}
\begin{aligned}
\partial_{xx} u(y_m, x_n) &= \frac{u(y_m, x_{n-1}) - 2u(y_m, x_n) + u(y_m, x_{n+1})}{\Delta x^2} + \mathcal{O}(\Delta x^2) \\
&\approx \frac{1}{\Delta x^2} \left( u_{m,n-1} - 2u_{m,n} + u_{m,n+1} \right) \\[6pt]
\partial_{yy} u(y_m, x_n) &= \frac{u(y_{m-1}, x_n) - 2u(y_m, x_n) + u(y_{m+1}, x_n)}{\Delta y^2} + \mathcal{O}(\Delta y^2) \\
&\approx \frac{1}{\Delta y^2} \left( u_{m-1,n} - 2u_{m,n} + u_{m+1,n} \right)
\end{aligned}
{{< /katex >}}

Notice that {{< katex >}} \partial_{xx} {{< /katex >}} is computed along the **rows** of \\( U \\), while {{< katex >}} \partial_{yy} {{< /katex >}} is computed along the **columns**.

### Dirichlet Boundary Conditions

As usual, Dirichlet conditions are the easiest: for \\( n = 0, \ldots, N \\) we simply set

{{< katex display >}}
\begin{aligned}
u_{0,n} &= u(y_0, x_n) = u(0, x_n) = 0 && \text{(bottom boundary)} \\
u_{M,n} &= u(y_M, x_n) = u(1, x_n) = 1 && \text{(top boundary)}
\end{aligned}
{{< /katex >}}

### Neumann Boundary Conditions

To impose the Neumann conditions we use the ghost points \\( n = -1 \\) and \\( n = N+1 \\) with centered differences, for \\( m = 1, \ldots, M-1 \\). On the left and right boundaries respectively,

{{< katex display >}}
\begin{aligned}
0 = \partial_x u(y_m, 0) &= \frac{u(y_m, x_1) - u(y_m, x_{-1})}{2\Delta x} + \mathcal{O}(\Delta x^2) \approx \frac{1}{2\Delta x} \left( u_{m,1} - u_{m,-1} \right) \\
0 = \partial_x u(y_m, 1) &= \frac{u(y_m, x_{N+1}) - u(y_m, x_{N-1})}{2\Delta x} + \mathcal{O}(\Delta x^2) \approx \frac{1}{2\Delta x} \left( u_{m,N+1} - u_{m,N-1} \right)
\end{aligned}
{{< /katex >}}

## Step 3: Assemble into a Matrix Equation

Now we assemble the discrete equations into a matrix equation. Here we keep \\( U \\) as a matrix of unknowns; [next time](20-poisson-2d-part-2.md) we'll see a formulation that treats \\( U \\) as a long vector.

### The Discretization Matrix Along *y*

For the derivatives along the \\( y \\)-coordinate, define

{{< katex display >}}
D_y = \frac{1}{\Delta y^2} \begin{bmatrix}
\Delta y^2 & 0 & 0 & \cdots & 0 & 0 & 0 \\
1 & -2 & 1 & & & & \\
& 1 & -2 & 1 & & & \\
& & \ddots & \ddots & \ddots & & \\
& & & 1 & -2 & 1 & \\
& & & & 1 & -2 & 1 \\
0 & 0 & 0 & \cdots & 0 & 0 & \Delta y^2
\end{bmatrix} \in \mathbb{R}^{(M+1) \times (M+1)}
{{< /katex >}}

Left-multiplying \\( U \\) by {{< katex >}} D_y {{< /katex >}} applies the centered difference formula along each column of \\( U \\):

{{< katex display >}}
(D_y U)_{m,n} = \frac{1}{\Delta y^2} \left( u_{m-1,n} - 2u_{m,n} + u_{m+1,n} \right) \approx \partial_{yy} u(y_m, x_n) \qquad m = 1, \ldots, M-1
{{< /katex >}}

The first and last rows of {{< katex >}} D_y {{< /katex >}} are identity rows, so

{{< katex display >}}
(D_y U)_{0,n} = u_{0,n} \qquad (D_y U)_{M,n} = u_{M,n} \qquad n = -1, \ldots, N+1
{{< /katex >}}

These rows of \\( U \\) aren't genuine unknowns, since the Dirichlet conditions fix {{< katex >}} u_{0,n} = 0 {{< /katex >}} and {{< katex >}} u_{M,n} = 1 {{< /katex >}}. We'll use this to eliminate them [later](20-poisson-2d-part-2.md#eliminating-the-boundary-unknowns).

### The Discretization Matrix Along *x*

The centered differences in \\( x \\) act on the *rows* of \\( U \\). The rows of \\( U \\) are the columns of {{< katex >}} U^\top {{< /katex >}}, so we can work with the latter and read off the matrix

{{< katex display >}}
D_x = \frac{1}{\Delta x^2} \begin{bmatrix}
-\frac{\Delta x}{2} & 0 & \frac{\Delta x}{2} & \cdots & 0 & 0 & 0 \\
1 & -2 & 1 & & & & \\
& 1 & -2 & 1 & & & \\
& & \ddots & \ddots & \ddots & & \\
& & & 1 & -2 & 1 & \\
& & & & 1 & -2 & 1 \\
0 & 0 & 0 & \cdots & -\frac{\Delta x}{2} & 0 & \frac{\Delta x}{2}
\end{bmatrix} \in \mathbb{R}^{(N+3) \times (N+3)}
{{< /katex >}}

where the rows and columns of {{< katex >}} D_x {{< /katex >}} are indexed by \\( n = -1, \ldots, N+1 \\) to match the columns of \\( U \\). Left-multiplying {{< katex >}} U^\top {{< /katex >}} by {{< katex >}} D_x {{< /katex >}}, or equivalently right-multiplying \\( U \\) by {{< katex >}} D_x^\top {{< /katex >}}, applies the centered difference formula along each row of \\( U \\): for \\( n = 0, \ldots, N \\),

{{< katex display >}}
(U D_x^\top)_{m,n} = (D_x U^\top)_{n,m} = \frac{1}{\Delta x^2} \left( u_{m,n-1} - 2u_{m,n} + u_{m,n+1} \right) \approx \partial_{xx} u(y_m, x_n)
{{< /katex >}}

The first and last rows of {{< katex >}} D_x {{< /katex >}}, which correspond to the ghost points, encode the Neumann conditions instead:

{{< katex display >}}
(U D_x^\top)_{m,-1} = \frac{1}{2\Delta x} \left( u_{m,1} - u_{m,-1} \right)
\qquad
(U D_x^\top)_{m,N+1} = \frac{1}{2\Delta x} \left( u_{m,N+1} - u_{m,N-1} \right)
{{< /katex >}}

These are exactly the centered difference approximations of {{< katex >}} \partial_x u(y_m, 0) {{< /katex >}} and {{< katex >}} \partial_x u(y_m, 1) {{< /katex >}} from above. Setting them to zero, as the Neumann conditions require, gives

{{< katex display >}}
u_{m,-1} = u_{m,1} \qquad u_{m,N+1} = u_{m,N-1}
{{< /katex >}}

so the ghost values aren't genuine unknowns either, and can be eliminated just like the Dirichlet rows of {{< katex >}} D_y {{< /katex >}}.

## A Critical Flaw

It's tempting to combine {{< katex >}} D_y {{< /katex >}} and {{< katex >}} D_x {{< /katex >}} directly into the matrix equation

{{< katex display >}}
-D_y U - U D_x^\top = F
{{< /katex >}}

where {{< katex >}} F \in \mathbb{R}^{(M+1) \times (N+3)} {{< /katex >}} is the right-hand side matrix with entries

{{< katex display >}}
\begin{aligned}
F_{0,n} &= 0 && n = -1, \ldots, N+1 && \text{(bottom Dirichlet B.C.)} \\
F_{M,n} &= -1 && n = -1, \ldots, N+1 && \text{(top Dirichlet B.C.)} \\
F_{m,-1} &= 0 && m = 1, \ldots, M-1 && \text{(left Neumann B.C.)} \\
F_{m,N+1} &= 0 && m = 1, \ldots, M-1 && \text{(right Neumann B.C.)} \\
F_{m,n} &= f(y_m, x_n) && m = 1, \ldots, M-1, \ n = 0, \ldots, N && \text{(interior)}
\end{aligned}
{{< /katex >}}

The \\( -1 \\) in the top row accounts for the minus sign in front of {{< katex >}} D_y U {{< /katex >}}: the identity rows of {{< katex >}} D_y {{< /katex >}} turn the Dirichlet rows of the equation into {{< katex >}} -u_{0,n} = F_{0,n} {{< /katex >}} and {{< katex >}} -u_{M,n} = F_{M,n} {{< /katex >}}. (The {{< katex >}} U D_x^\top {{< /katex >}} term happens to vanish on these rows, because the Dirichlet data is constant along each boundary and the rows of \\( D_x \\) annihilate constant vectors.)

> [!WARNING]
>
> **This does not work.** {{< katex >}} D_y {{< /katex >}} acts on *every* column of \\( U \\), including the ghost columns, and {{< katex >}} D_x^\top {{< /katex >}} acts on *every* row of \\( U \\), including the Dirichlet rows. For example, the equation in the left ghost column reads
>
> {{< katex display >}}
-(D_y U)_{m,-1} - \frac{1}{2\Delta x} \left( u_{m,1} - u_{m,-1} \right) = 0
{{< /katex >}}
>
> which is *not* the Neumann condition, since {{< katex >}} (D_y U)_{m,-1} \approx \partial_{yy} u {{< /katex >}} is not zero in general. The resulting method fails to converge.

We can see this with a simple numerical example (the course notebook `poisson_2d_sylvester_naive.ipynb`). Use the manufactured solution

{{< katex display >}}
u(y, x) = y + \sin(\pi y)\cos(\pi x) + \tfrac{1}{2} \sin(2\pi y)\cos(3\pi x)
{{< /katex >}}

which satisfies all four boundary conditions exactly: both sine terms vanish at \\( y = 0, 1 \\), and {{< katex >}} \partial_x \cos(k\pi x) = -k\pi \sin(k\pi x) {{< /katex >}} vanishes at \\( x = 0, 1 \\). The corresponding right-hand side is

{{< katex display >}}
f = -\nabla^2 u = 2\pi^2 \sin(\pi y)\cos(\pi x) + \tfrac{13}{2}\pi^2 \sin(2\pi y)\cos(3\pi x)
{{< /katex >}}

<p align="center"> <img alt="img/amath581/poisson_naive_solutions.webp" src="/r/img/amath581/poisson_naive_solutions.webp" width="100%" /> </p>

<p align="center"><em>Solutions of the naive formulation for {{< katex >}} N = M = 8, 16, 32 {{< /katex >}}, compared with the exact solution (right). They don't approach the exact solution as the grid is refined.</em></p>

To see where things go wrong, look at the Neumann condition along the left boundary. By the equation above, the naive method actually imposes

{{< katex display >}}
\frac{u_{m,1} - u_{m,-1}}{2\Delta x} = -(D_y U)_{m,-1}
{{< /katex >}}

i.e. the discrete {{< katex >}} \partial_x u(y, 0) {{< /katex >}} equals the \\( y \\)-second difference of the computed ghost column, rather than zero. This discrepancy doesn't go away as the grid is refined.

<p align="center"> <img alt="img/amath581/poisson_naive_neumann.svg" src="/r/img/amath581/poisson_naive_neumann.svg" width="49%" style="min-width: 0" /> <img alt="img/amath581/poisson_naive_convergence.svg" src="/r/img/amath581/poisson_naive_convergence.svg" width="45%" style="min-width: 0" /> </p>

<p align="center"><em>Left: the centered difference approximation of {{< katex >}} \partial_x u(y, 0) {{< /katex >}} from the naive solution (lines) coincides with {{< katex >}} -(D_y U)_{m,-1} {{< /katex >}} (markers), and is far from zero. Right: the maximum error doesn't decrease under refinement, let alone at the expected rate {{< katex >}} \mathcal{O}(\Delta x^2) {{< /katex >}}.</em></p>

| \\( N = M \\) | 4 | 8 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|---|
| max error | 0.644 | 0.800 | 1.24 | 1.51 | 1.66 | 1.74 |

The error even grows slightly. Every finite difference formula we used is second-order accurate, so the culprit is how the boundary equations were assembled: in the ghost columns, the {{< katex >}} D_y U {{< /katex >}} term adds an {{< katex >}} \mathcal{O}(1) {{< /katex >}} contribution that turns the Neumann condition into the wrong boundary condition. [Next time](20-poisson-2d-part-2.md) we fix this, and discuss other strategies for implementing and solving the resulting systems.
