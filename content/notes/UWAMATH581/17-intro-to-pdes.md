---
title: "Introduction to PDEs and Numerical Methods for Solving Them"
weight: 170
---

# Introduction to PDEs and Numerical Methods for Solving Them

For the rest of the course we turn to the numerical solution of PDEs: differential equations that involve partial derivatives of a function. For ODEs we always dealt with problems of the form

{{< katex display >}}
u'(t) = f(t, u) \qquad \text{plus boundary or initial conditions}
{{< /katex >}}

where {{< katex >}} u : [a, b] \to \mathbb{R} {{< /katex >}} or \\( \mathbb{C} \\) depends on a single scalar input, which we think of as time or space. For PDEs, \\( u \\) typically depends on several variables, so we have to consider partial derivatives with respect to each input coordinate.

## Three Fundamental Types of PDEs

### Parabolic PDEs

Parabolic PDEs roughly describe time-dependent diffusive phenomena, like heat or chemical tracers. Take \\( t \in [0, T] \\) as a time variable, \\( x \in [a, b] \\) as a spatial variable, and a function {{< katex >}} u : [0, T] \times [a, b] \to \mathbb{R} {{< /katex >}}. The **heat equation** with Dirichlet boundary conditions is

{{< katex display >}}
\begin{aligned}
\pdv{u}{t}(t, x) &= \frac{\partial^2 u}{\partial x^2}(t, x) + f(t, x) && (t, x) \in (0, T] \times (a, b) \\
u(0, x) &= u_0(x) && x \in (a, b) \qquad \text{(I.C.)} \\
u(t, a) &= c_a, \quad u(t, b) = c_b && t \in (0, T] \qquad \text{(B.C.)}
\end{aligned}
{{< /katex >}}

Such PDEs are often posed for {{< katex >}} \vec{x} \in \mathbb{R}^d {{< /katex >}} with \\( d = 2, 3 \\) or even higher. Then the second derivative on the right-hand side is replaced by the **Laplacian**

{{< katex display >}}
\pdv{u}{t}(t, \vec{x}) = \nabla^2 u(t, \vec{x}) + f(t, \vec{x}) \qquad (t, \vec{x}) \in (0, T] \times \Omega
\qquad\qquad
\nabla^2 u = \sum_{j=1}^d \frac{\partial^2 u}{\partial x_j^2}
{{< /katex >}}

where {{< katex >}} \Omega \subseteq \mathbb{R}^d {{< /katex >}} is an open set. This PDE still needs initial and boundary conditions to be well-posed:

{{< katex display >}}
\begin{aligned}
u(0, \vec{x}) &= u_0(\vec{x}) && \vec{x} \in \Omega \qquad \text{(I.C.)} \\
u(t, \vec{x}) &= c(t, \vec{x}) && t \in (0, T], \ \vec{x} \in \partial\Omega \qquad \text{(B.C.)}
\end{aligned}
{{< /katex >}}

Here {{< katex >}} \partial\Omega = \overline{\Omega} \setminus \Omega {{< /katex >}} is the boundary of the spatial domain: points in the closure of \\( \Omega \\) but not in its interior.

<p align="center"> <img alt="img/amath581/heat_domain.svg" src="/r/img/amath581/heat_domain.svg" width="100%" /> </p>

<p align="center"><em>Space-time domains of the heat equation. (a) The 1D problem: the PDE is imposed in the interior {{< katex >}} (0, T] \times (a, b) {{< /katex >}} (shaded), the initial condition on the bottom edge {{< katex >}} t = 0 {{< /katex >}}, and the boundary conditions on the lateral edges {{< katex >}} x = a {{< /katex >}} and {{< katex >}} x = b {{< /katex >}}. The corners (open circles) are excluded from both. (b) The higher-dimensional analogue: the space-time cylinder {{< katex >}} (0, T] \times \Omega {{< /katex >}}. The PDE is imposed inside the cylinder, the initial condition on its base {{< katex >}} \{0\} \times \Omega {{< /katex >}}, and the boundary conditions on its lateral surface {{< katex >}} (0, T] \times \partial\Omega {{< /katex >}}.</em></p>

<p align="center"> <img alt="img/amath581/heat_2d_snapshots.webp" src="/r/img/amath581/heat_2d_snapshots.webp" width="100%" /> </p>

<p align="center"><em>The heat equation on the unit square with {{< katex >}} f = 0 {{< /katex >}}, zero Dirichlet boundary conditions, and an initial condition made of two Gaussian bumps. The solution diffuses, smooths out, and decays to zero.</em></p>

<p align="center"> <img alt="img/amath581/heat_2d_animation.webp" src="/r/img/amath581/heat_2d_animation.webp" width="400" /> </p>

<p align="center"><em>The same heat equation simulation, animated.</em></p>

### Elliptic PDEs

Elliptic PDEs describe the steady (equilibrium) states of parabolic PDEs, so they have no time dependence or dynamics. Setting {{< katex >}} \partial u / \partial t = 0 {{< /katex >}} in the heat equation gives the **Poisson equation**, perhaps the most well-known elliptic PDE:

{{< katex display >}}
\begin{aligned}
-\nabla^2 u(\vec{x}) &= f(\vec{x}) && \vec{x} \in \Omega \\
u(\vec{x}) &= c(\vec{x}) && \vec{x} \in \partial\Omega
\end{aligned}
{{< /katex >}}

No initial condition is needed now, but we still need a boundary condition.

<p align="center"> <img alt="img/amath581/poisson_2d.webp" src="/r/img/amath581/poisson_2d.webp" width="100%" /> </p>

<p align="center"><em>The Poisson equation {{< katex >}} -\nabla^2 u = f {{< /katex >}} on the unit square with zero Dirichlet boundary conditions. The source {{< katex >}} f {{< /katex >}} (left) is a positive and a negative Gaussian bump, like a heat source and a heat sink; the solution {{< katex >}} u {{< /katex >}} is shown in the center and right.</em></p>

### Hyperbolic PDEs

Hyperbolic PDEs describe the propagation of waves, or conservation laws. The typical example is the **wave equation**

{{< katex display >}}
\begin{aligned}
\frac{\partial^2 u}{\partial t^2}(t, \vec{x}) &= \nabla^2 u(t, \vec{x}) + f(t, \vec{x}) && (t, \vec{x}) \in (0, T] \times \Omega \\
u(0, \vec{x}) &= u_0(\vec{x}), \quad \pdv{u}{t}(0, \vec{x}) = v_0(\vec{x}) && \vec{x} \in \Omega \qquad \text{(I.C.)} \\
u(t, \vec{x}) &= c(t, \vec{x}) && t \in (0, T], \ \vec{x} \in \partial\Omega \qquad \text{(B.C.)}
\end{aligned}
{{< /katex >}}

Since the PDE is second order in time, we need two initial conditions: the initial displacement {{< katex >}} u_0 {{< /katex >}} and the initial velocity {{< katex >}} v_0 {{< /katex >}}.

<p align="center"> <img alt="img/amath581/wave_2d_snapshots.webp" src="/r/img/amath581/wave_2d_snapshots.webp" width="100%" /> </p>

<p align="center"><em>The wave equation on the unit square with {{< katex >}} f = 0 {{< /katex >}}, zero Dirichlet boundary conditions, an initial Gaussian pulse {{< katex >}} u_0 {{< /katex >}}, and zero initial velocity. Unlike the heat equation, the pulse doesn't decay: it propagates outward as a ring and reflects off the boundary.</em></p>

<p align="center"> <img alt="img/amath581/wave_2d_animation.webp" src="/r/img/amath581/wave_2d_animation.webp" width="400" /> </p>

<p align="center"><em>The same wave equation simulation, animated.</em></p>

## Numerical Approaches

Our goal for the rest of the course is to develop numerical algorithms for these three types of PDEs, along with some of their nonlinear extensions. The key ideas will be very familiar from IVPs and BVPs.

### The Method of Lines

Consider the 1D heat equation and discretize it in \\( x \\) only, using a uniform grid with spacing \\( \Delta x \\) and centered differences:

{{< katex display >}}
\begin{aligned}
\pdv{u}{t}(t, x_i) &= \frac{\partial^2 u}{\partial x^2}(t, x_i) + f(t, x_i) \\
&\approx \frac{u(t, x_{i-1}) - 2u(t, x_i) + u(t, x_{i+1})}{\Delta x^2} + f(t, x_i)
\end{aligned}
{{< /katex >}}

Define {{< katex >}} u_i(t) = u(t, x_i) {{< /katex >}}. The semi-discrete problem is just a coupled system of ODEs,

{{< katex display >}}
u_i'(t) = \frac{u_{i-1}(t) - 2u_i(t) + u_{i+1}(t)}{\Delta x^2} + f_i(t)
{{< /katex >}}

together with an initial condition, so it's an IVP we can solve with our earlier techniques.

> [!NOTE]
>
> ### Definition: **Method of Lines**
>
> The **method of lines** is a semi-discrete formulation of a time-dependent PDE: discretize in space only, turning the PDE into a system of ODEs in time.

This ODE system turns out to be very [stiff](08-stiffness.md), as we'll [see later](18-method-of-lines.md#stiffness-of-the-semi-discrete-system), so many considerations from our discussion of ODEs remain relevant.

### Discretizing the Whole Operator

Alternatively, we can approximate the whole PDE differential operator at once, e.g. with finite differences. Consider the Poisson equation in 2D with {{< katex >}} \Omega = (0, 1) \times (0, 1) {{< /katex >}}. Write {{< katex >}} \vec{x} = (x, y) {{< /katex >}}, take a 2D uniform grid {{< katex >}} (x_i, y_j) {{< /katex >}} with {{< katex >}} x_i = i \Delta x {{< /katex >}} and {{< katex >}} y_j = j \Delta y {{< /katex >}}, and let {{< katex >}} u_{i,j} = u(x_i, y_j) {{< /katex >}}. The Laplacian can be approximated as

{{< katex display >}}
\begin{aligned}
\nabla^2 u(x_i, y_j) &= \frac{\partial^2 u}{\partial x^2}(x_i, y_j) + \frac{\partial^2 u}{\partial y^2}(x_i, y_j) \\
&\approx \frac{u_{i-1,j} - 2u_{i,j} + u_{i+1,j}}{\Delta x^2} + \frac{u_{i,j-1} - 2u_{i,j} + u_{i,j+1}}{\Delta y^2}
\end{aligned}
{{< /katex >}}

This is the **5-point stencil** for the Laplacian, since it couples each node {{< katex >}} (x_i, y_j) {{< /katex >}} only to its four nearest neighbors.

<p align="center"> <img alt="img/amath581/laplacian_stencil.svg" src="/r/img/amath581/laplacian_stencil.svg" width="100%" /> </p>

<p align="center"><em>Finite difference discretization of the Laplacian on {{< katex >}} \Omega = (0, 1)^2 {{< /katex >}}. (a) A uniform grid with spacings {{< katex >}} \Delta x {{< /katex >}} and {{< katex >}} \Delta y {{< /katex >}}. The values {{< katex >}} u_{i,j} {{< /katex >}} at the boundary nodes (filled) are given by the boundary condition, while the values at the interior nodes (hollow) are unknown. The 5-point stencil centered at an interior node {{< katex >}} (x_i, y_j) {{< /katex >}} is highlighted. (b) The 5-point stencil with the weight multiplying each {{< katex >}} u_{i,j} {{< /katex >}} in the approximation of {{< katex >}} \nabla^2 u(x_i, y_j) {{< /katex >}}.</em></p>
