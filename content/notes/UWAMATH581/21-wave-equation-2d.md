---
title: "Solving the Wave Equation in 2D"
weight: 210
---

# Solving the Wave Equation in 2D

Now we combine the [method of lines](18-method-of-lines.md) with the 2D finite difference discretization from [Poisson's equation](19-poisson-2d-part-1.md) to solve the 2D wave equation

{{< katex display >}}
\begin{aligned}
&\partial_{tt} u(t, y, x) = \partial_{yy} u(t, y, x) + \partial_{xx} u(t, y, x) && (t, y, x) \in (0, T] \times (0, 1)^2 \\
&u(0, y, x) = c(y, x), \quad \partial_t u(0, y, x) = d(y, x) && (y, x) \in (0, 1)^2 \\
&\partial_x u(t, y, 0) = \partial_x u(t, y, 1) = 0 && t \in [0, T], \ y \in [0, 1] \\
&\partial_y u(t, 0, x) = \partial_y u(t, 1, x) = 0 && t \in [0, T], \ x \in [0, 1]
\end{aligned}
{{< /katex >}}

That is, the wave equation on the unit box with homogeneous Neumann boundary conditions on all four faces, no source term, an arbitrary initial displacement {{< katex >}} c(y, x) {{< /katex >}}, and an arbitrary initial velocity {{< katex >}} d(y, x) {{< /katex >}}. Physically, \\( u \\) can be thought of as the height of the surface of the water in a square tank with reflecting walls. Unlike the heat equation, the wave equation is second order in time, so we need two initial conditions.

<p align="center" style="display: flex; align-items: center; gap: 2%;"> <img alt="img/amath581/wave_domain.svg" src="/r/img/amath581/wave_domain.svg" width="38%" style="min-width: 0" /> <img alt="img/amath581/wave_grid_ghost.svg" src="/r/img/amath581/wave_grid_ghost.svg" width="58%" style="min-width: 0" /> </p>

<p align="center"><em>Left: the domain. The PDE holds in the interior {{< katex >}} (0, 1)^2 {{< /katex >}} for {{< katex >}} t \in (0, T] {{< /katex >}}, with homogeneous Neumann conditions on all four faces. Right: a uniform grid with 5 points in each direction. Every node, including the corners, is an unknown, and ghost points sit outside all four faces. The highlighted 5-point stencils at an interior node, a node on the right face, and the bottom left corner use zero, one, and two ghost points.</em></p>

We follow the same three steps as for the [heat equation](18-method-of-lines.md): discretize in space, write down the resulting system of ODEs, and solve it with an appropriate time integrator.

## Step 1: Discretize in Space

We use the same tensor grid as for [Poisson's equation](19-poisson-2d-part-1.md#step-1-choosing-a-grid), but for simplicity with the same spacing and number of points in both directions: {{< katex >}} y_m = mh {{< /katex >}} and {{< katex >}} x_n = nh {{< /katex >}} for {{< katex >}} m, n = 0, \ldots, N {{< /katex >}}, with {{< katex >}} h = 1/N {{< /katex >}} (so {{< katex >}} \Delta y = \Delta x = h {{< /katex >}}), along with the ghost points {{< katex >}} y_{-1}, y_{N+1} {{< /katex >}} and {{< katex >}} x_{-1}, x_{N+1} {{< /katex >}}. Since the PDE is now time dependent, we write

{{< katex display >}}
u_{m,n}(t) \approx u(t, y_m, x_n) \qquad U(t) = \big( u_{m,n}(t) \big) \in \mathbb{R}^{(N+1) \times (N+1)}
{{< /katex >}}

so the unknown is a matrix-valued function of time. Since there are no Dirichlet boundaries, every grid point, including the corners, carries an unknown.

At every grid point we discretize the Laplacian with the [5-point stencil](17-intro-to-pdes.md#discretizing-the-whole-operator):

{{< katex display >}}
\partial_{yy} u(t, y_m, x_n) + \partial_{xx} u(t, y_m, x_n) \approx \frac{u_{m-1,n} - 2u_{m,n} + u_{m+1,n}}{h^2} + \frac{u_{m,n-1} - 2u_{m,n} + u_{m,n+1}}{h^2}
{{< /katex >}}

for {{< katex >}} m, n = 0, \ldots, N {{< /katex >}}. As for [Poisson's equation](20-poisson-2d-part-2.md#ghost-points), the centered difference approximations of the Neumann conditions give

{{< katex display >}}
u_{m,-1} = u_{m,1} \qquad u_{m,N+1} = u_{m,N-1} \qquad u_{-1,n} = u_{1,n} \qquad u_{N+1,n} = u_{N-1,n}
{{< /katex >}}

which we use to eliminate all the ghost points. The grids and boundary conditions are the same in both directions, so elimination gives the same matrix in \\( x \\) and in \\( y \\): the matrix {{< katex >}} \tilde{D}_x {{< /katex >}} from [last time](20-poisson-2d-part-2.md#ghost-points) with {{< katex >}} \Delta x = h {{< /katex >}}, which we now just call

{{< katex display >}}
\tilde{D} = \frac{1}{h^2} \begin{bmatrix}
-2 & 2 & & & & & \\
1 & -2 & 1 & & & & \\
& 1 & -2 & 1 & & & \\
& & \ddots & \ddots & \ddots & & \\
& & & 1 & -2 & 1 & \\
& & & & 1 & -2 & 1 \\
& & & & & 2 & -2
\end{bmatrix} \in \mathbb{R}^{(N+1) \times (N+1)}
{{< /katex >}}

with rows and columns indexed by {{< katex >}} 0, \ldots, N {{< /katex >}}. Left multiplication of \\( U \\) by {{< katex >}} \tilde{D} {{< /katex >}} applies the difference formula along the columns of \\( U \\) (the \\( y \\)-direction), and right multiplication by {{< katex >}} \tilde{D}^\top {{< /katex >}} applies it along the rows (the \\( x \\)-direction), so

{{< katex display >}}
\big( \tilde{D} U(t) + U(t) \tilde{D}^\top \big)_{m,n} \approx \partial_{yy} u(t, y_m, x_n) + \partial_{xx} u(t, y_m, x_n) \qquad m, n = 0, \ldots, N
{{< /katex >}}

with the Neumann conditions already built in.

## Step 2: Write the Semi-Discrete PDE as a System of ODEs

Evaluating the PDE at the grid points and replacing the Laplacian with the approximation above gives the semi-discrete problem

{{< katex display >}}
U''(t) = \tilde{D} U(t) + U(t) \tilde{D}^\top \qquad U(0) = C \qquad U'(0) = D
{{< /katex >}}

where {{< katex >}} C = \big( c(y_m, x_n) \big) {{< /katex >}} and {{< katex >}} D = \big( d(y_m, x_n) \big) {{< /katex >}} are the initial conditions on the grid. This is a **matrix ODE**, since the unknown {{< katex >}} U(t) {{< /katex >}} is a matrix rather than a vector, and it's second order in time. As in [Part I](02-ivps-and-bvps.md) of the course, we convert it into a first-order system by introducing the velocity {{< katex >}} V(t) = U'(t) {{< /katex >}}:

{{< katex display >}}
\left\{
\begin{aligned}
U'(t) &= V(t) \\
V'(t) &= \tilde{D} U(t) + U(t) \tilde{D}^\top
\end{aligned}
\right.
\qquad U(0) = C \qquad V(0) = D
{{< /katex >}}

## Step 3: Solve the ODE System

How should we solve the matrix ODE? Explicit methods can be applied to the matrix form directly, since they only evaluate the right-hand side. For example, with {{< katex >}} t_k = k \Delta t {{< /katex >}} for {{< katex >}} k = 0, \ldots, K {{< /katex >}}, {{< katex >}} \Delta t = T/K {{< /katex >}}, {{< katex >}} U^k \approx U(t_k) {{< /katex >}}, and {{< katex >}} V^k \approx V(t_k) {{< /katex >}}, forward Euler reads

{{< katex display >}}
U^{k+1} = U^k + \Delta t V^k \qquad V^{k+1} = V^k + \Delta t \big( \tilde{D} U^k + U^k \tilde{D}^\top \big)
{{< /katex >}}

which only involves matrix products. Implicit methods are a different story. Backward Euler requires

{{< katex display >}}
U^{k+1} = U^k + \Delta t V^{k+1} \qquad V^{k+1} = V^k + \Delta t \big( \tilde{D} U^{k+1} + U^{k+1} \tilde{D}^\top \big)
{{< /katex >}}

and eliminating {{< katex >}} V^{k+1} {{< /katex >}}, we find that {{< katex >}} U^{k+1} {{< /katex >}} solves

{{< katex display >}}
U^{k+1} - \Delta t^2 \big( \tilde{D} U^{k+1} + U^{k+1} \tilde{D}^\top \big) = U^k + \Delta t V^k
{{< /katex >}}

at every time step. This is a [Sylvester equation](20-poisson-2d-part-2.md#assembling-the-system-in-sylvester-form), just like the one for Poisson's equation. To see this explicitly, split the identity term as {{< katex >}} U^{k+1} = \tfrac{1}{2} U^{k+1} + \tfrac{1}{2} U^{k+1} {{< /katex >}} and define {{< katex >}} A = \tfrac{1}{2} I - \Delta t^2 \tilde{D} {{< /katex >}}. Then the equation reads

{{< katex display >}}
A U^{k+1} + U^{k+1} A^\top = U^k + \Delta t V^k
{{< /katex >}}

which we solve for {{< katex >}} U^{k+1} {{< /katex >}}, and then update {{< katex >}} V^{k+1} = (U^{k+1} - U^k) / \Delta t {{< /katex >}}.

### The θ-Method

A convenient family of time integrators that contains both of these methods is the θ-method.

> [!NOTE]
>
> ### Definition: **θ-Method**
>
> For an ODE {{< katex >}} Y' = F(t, Y) {{< /katex >}} and a parameter {{< katex >}} \theta \in [0, 1] {{< /katex >}}, the **θ-method** is
>
> {{< katex display >}}
Y^{k+1} = Y^k + \Delta t \Big( (1 - \theta) F(t_k, Y^k) + \theta F(t_{k+1}, Y^{k+1}) \Big)
{{< /katex >}}

That is, a weighted average of the forward and backward Euler updates:

- {{< katex >}} \theta = 0 {{< /katex >}} gives forward Euler, and is the only explicit member of the family.
- {{< katex >}} \theta = 1 {{< /katex >}} gives backward Euler.
- {{< katex >}} \theta = \tfrac{1}{2} {{< /katex >}} gives the [trapezoid method](05-accuracy.md#trapezoid-method), which in the context of PDEs is known as the **Crank-Nicolson method**.

The method is first-order accurate, except for {{< katex >}} \theta = \tfrac{1}{2} {{< /katex >}}, which is second-order accurate. Applied to the first-order matrix ODE for \\( U \\) and \\( V \\), the θ-method becomes

{{< katex display >}}
\begin{aligned}
U^{k+1} - \theta \Delta t V^{k+1} &= U^k + (1 - \theta) \Delta t V^k \\
V^{k+1} - \theta \Delta t \big( \tilde{D} U^{k+1} + U^{k+1} \tilde{D}^\top \big) &= V^k + (1 - \theta) \Delta t \big( \tilde{D} U^k + U^k \tilde{D}^\top \big)
\end{aligned}
{{< /katex >}}

Substituting the second equation into the first to eliminate {{< katex >}} V^{k+1} {{< /katex >}} gives

{{< katex display >}}
\begin{aligned}
U^{k+1} - \theta^2 \Delta t^2 \big( \tilde{D} U^{k+1} + U^{k+1} \tilde{D}^\top \big) &= U^k + \Delta t V^k + \theta (1 - \theta) \Delta t^2 \big( \tilde{D} U^k + U^k \tilde{D}^\top \big) \\
V^{k+1} &= V^k + (1 - \theta) \Delta t \big( \tilde{D} U^k + U^k \tilde{D}^\top \big) + \theta \Delta t \big( \tilde{D} U^{k+1} + U^{k+1} \tilde{D}^\top \big)
\end{aligned}
{{< /katex >}}

Writing {{< katex >}} R^k {{< /katex >}} for the right-hand side of the first equation and {{< katex >}} A = \tfrac{1}{2} I - \theta^2 \Delta t^2 \tilde{D} {{< /katex >}}, the first equation is precisely the Sylvester equation

{{< katex display >}}
A U^{k+1} + U^{k+1} A^\top = R^k
{{< /katex >}}

which we can solve with `scipy.linalg.solve_sylvester`, as for Poisson's equation. So each step of the θ-method is one Sylvester solve followed by an explicit update of {{< katex >}} V^{k+1} {{< /katex >}}. For {{< katex >}} \theta = 0 {{< /katex >}}, {{< katex >}} A = \tfrac{1}{2} I {{< /katex >}} and the Sylvester equation is just {{< katex >}} U^{k+1} = R^k {{< /katex >}}, so no solve is needed.

## Numerical Experiments

The course notebook `wave_2d_theta_method.ipynb` implements this scheme with {{< katex >}} N = 50 {{< /katex >}} ({{< katex >}} h = 0.02 {{< /katex >}}), a Gaussian bump centered in the domain as the initial displacement \\( c \\), zero initial velocity {{< katex >}} d = 0 {{< /katex >}}, and {{< katex >}} \Delta t = 0.005 {{< /katex >}} on {{< katex >}} t \in (0, 1] {{< /katex >}}. It compares forward Euler, Crank-Nicolson, and backward Euler.

<p align="center"> <img alt="img/amath581/wave_2d_theta_snapshots.webp" src="/r/img/amath581/wave_2d_theta_snapshots.webp" width="100%" /> </p>

<p align="center"><em>Snapshots of the solution using forward Euler (top), Crank-Nicolson (middle), and backward Euler (bottom), all with {{< katex >}} \Delta t = 0.005 {{< /katex >}}. The color scale is clipped to {{< katex >}} [-0.3, 0.3] {{< /katex >}}.</em></p>

<p align="center"> <img alt="img/amath581/wave_2d_theta_comparison.webp" src="/r/img/amath581/wave_2d_theta_comparison.webp" width="100%" /> </p>

<p align="center"><em>The three methods side by side over {{< katex >}} t \in [0, 1] {{< /katex >}}.</em></p>

The bump splits into a circular wave that reflects off the walls of the box. Crank-Nicolson resolves this nicely, backward Euler visibly damps the wave, and forward Euler develops high-frequency oscillations that eventually destroy the solution. To quantify this, we monitor the discrete energy

{{< katex display >}}
E^k = \frac{1}{2} \sum_{m,n=0}^{N} w_m w_n \Big( (V^k_{m,n})^2 - U^k_{m,n} \big( \tilde{D} U^k + U^k \tilde{D}^\top \big)_{m,n} \Big)
{{< /katex >}}

where {{< katex >}} w_0 = w_N = h/2 {{< /katex >}} and {{< katex >}} w_n = h {{< /katex >}} otherwise are the trapezoidal rule weights. This approximates the energy

{{< katex display >}}
\frac{1}{2} \int_{(0,1)^2} (\partial_t u)^2 + |\nabla u|^2 \, \dd y \, \dd x
{{< /katex >}}

which the true solution conserves. (The second term is the discrete version of {{< katex >}} -\int u \nabla^2 u = \int |\nabla u|^2 {{< /katex >}}, using integration by parts and the Neumann conditions.)

<p align="center"> <img alt="img/amath581/wave_2d_theta_energy.svg" src="/r/img/amath581/wave_2d_theta_energy.svg" width="500" /> </p>

<p align="center"><em>Relative discrete energy {{< katex >}} E^k / E^0 {{< /katex >}} of the three numerical solutions.</em></p>

- **Crank-Nicolson** conserves the energy to machine precision.
- **Backward Euler** loses energy: it decays to about 18% of its initial value.
- **Forward Euler** gains energy: it grows by a factor of nearly {{< katex >}} 10^4 {{< /katex >}}.

Reducing {{< katex >}} \Delta t {{< /katex >}} slows down the growth of the energy for forward Euler and its decay for backward Euler, but doesn't eliminate them. We'll explain these observations [next time](22-kronecker-products.md#stability-of-the-θ-method) by analyzing the stability of the θ-method.
