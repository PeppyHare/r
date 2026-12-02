---
title: "Weak Solutions and the Finite Element Method"
weight: 160
---

# Weak Solutions and the Finite Element Method

Consider once more our toy BVP

{{< katex display >}}
-u''(t) = f(t) \qquad t \in (0, 1) \qquad u(0) = u(1) = 0
{{< /katex >}}

Last time we introduced a [spectral collocation method](15-ansatz-methods.md#spectral-collocation-with-a-sine-basis): write {{< katex >}} u(t) = \sum_{n=0}^N c_n \varphi_n(t) {{< /katex >}}, plug it into the BVP, and ask for zero residual on a grid. We also introduced the [hat functions](15-ansatz-methods.md#hat-functions) {{< katex >}} \phi_n {{< /katex >}}. These are natural for piecewise linear interpolation on arbitrary grids, but they're not suitable for collocation: the hat functions aren't differentiable at the grid points, so we can't plug {{< katex >}} u = \sum_n c_n \phi_n {{< /katex >}} into the BVP.

The natural use for hat functions is a different approach, which relies on the **weak form** of the problem.

## Weak Forms and Weak Solutions

Multiply both sides of the BVP by an arbitrary smooth function \\( v(t) \\) and integrate over the domain:

{{< katex display >}}
\int_0^1 -u''(t) \, v(t) \dd t = \int_0^1 f(t) \, v(t) \dd t
{{< /katex >}}

Integrating by parts on the left,

{{< katex display >}}
\int_0^1 u'(t) \, v'(t) \dd t + \big( u' v \big)\big|_{t=0} - \big( u' v \big)\big|_{t=1} = \int_0^1 f(t) \, v(t) \dd t
{{< /katex >}}

If we choose \\( v \\) so that \\( v(0) = v(1) = 0 \\), the boundary terms vanish, and we get

{{< katex display >}}
\int_0^1 u'(t) \, v'(t) \dd t = \int_0^1 f(t) \, v(t) \dd t \qquad u(0) = u(1) = 0
{{< /katex >}}

<p align="center"> <img alt="img/amath581/weak_form_cartoon.svg" src="/r/img/amath581/weak_form_cartoon.svg" width="600" /> </p>

<p align="center"><em>A solution {{< katex >}} u {{< /katex >}} and a possible test function {{< katex >}} v {{< /katex >}} (the shaded bump). Both vanish at the boundary.</em></p>

> [!NOTE]
>
> ### Definition: **Weak Form**
>
> The problem above is the **weak form** of the BVP. In contrast, the original problem {{< katex >}} -u'' = f {{< /katex >}} is the **strong form**.
>
> We say \\( u \\) is a **weak solution** of the BVP if the weak form holds for all **test functions** \\( v \\) that vanish at the boundary. A solution of the strong form is called a **strong** or **classical solution**.

The term *weak* comes from the fact that a solution of the weak form can be less regular than one of the strong form. To impose the strong form we need \\( u \\) to be twice continuously differentiable, while to impose the weak form we only need \\( u' \\) to be square integrable. A piecewise linear function like {{< katex >}} \sum_n c_n \phi_n {{< /katex >}} qualifies: its derivative is piecewise constant. The weak formulation is the foundation of an important family of numerical solvers called the **finite element method** (FEM).

## The Finite Element Method

The idea behind the FEM is to impose the weak form for solutions of the form

{{< katex display >}}
u(t) = \sum_{n=1}^{N-1} c_n \phi_n(t)
{{< /katex >}}

using the hat functions. We dropped {{< katex >}} \phi_0 {{< /katex >}} and {{< katex >}} \phi_N {{< /katex >}} so that \\( u(0) = u(1) = 0 \\), i.e. the boundary conditions are satisfied. (In general we could use arbitrary basis functions {{< katex >}} \varphi_n {{< /katex >}}.) Substituting into the weak form,

{{< katex display >}}
\sum_{n=1}^{N-1} c_n \int_0^1 \phi_n'(t) \, v'(t) \dd t = \int_0^1 f(t) \, v(t) \dd t
{{< /katex >}}

We can't impose this for *all* test functions \\( v \\), so we impose it for a finite collection. A simple choice is {{< katex >}} v \in \{ \phi_1, \ldots, \phi_{N-1} \} {{< /katex >}}, the same functions as in the ansatz (this choice is known as the **Galerkin method**):

{{< katex display >}}
\sum_{n=1}^{N-1} c_n \int_0^1 \phi_n'(t) \, \phi_j'(t) \dd t = \int_0^1 f(t) \, \phi_j(t) \dd t \qquad j = 1, \ldots, N-1
{{< /katex >}}

Writing {{< katex >}} f_j = \int_0^1 f(t) \, \phi_j(t) \dd t {{< /katex >}}, {{< katex >}} \vec{f} = (f_1, \ldots, f_{N-1}) {{< /katex >}}, and

{{< katex display >}}
A_{jn} = \int_0^1 \phi_n'(t) \, \phi_j'(t) \dd t \qquad j, n \in \{1, \ldots, N-1\}
{{< /katex >}}

this is the linear system

{{< katex display >}}
A \vec{c} = \vec{f}
{{< /katex >}}

for the coefficients {{< katex >}} \vec{c} = (c_1, \ldots, c_{N-1}) {{< /katex >}} that define \\( u \\). (In FEM language, \\( A \\) is the **stiffness matrix** and \\( \vec{f} \\) the **load vector**.)

### Computing the Stiffness Matrix

All that's left is to compute the integrals defining {{< katex >}} A_{jn} {{< /katex >}} and {{< katex >}} f_j {{< /katex >}}. Each {{< katex >}} \phi_n {{< /katex >}} is only nonzero on {{< katex >}} (t_{n-1}, t_{n+1}) {{< /katex >}}, so in row \\( j \\) of \\( A \\) every entry is zero except

{{< katex display >}}
\begin{aligned}
A_{j,j-1} &= \int_{t_{j-1}}^{t_j} \phi_{j-1}'(t) \, \phi_j'(t) \dd t \\
A_{j,j} &= \int_{t_{j-1}}^{t_{j+1}} |\phi_j'(t)|^2 \dd t \\
A_{j,j+1} &= \int_{t_j}^{t_{j+1}} \phi_{j+1}'(t) \, \phi_j'(t) \dd t
\end{aligned}
{{< /katex >}}

with the convention that we drop {{< katex >}} A_{j,j-1} {{< /katex >}} for \\( j = 1 \\) and {{< katex >}} A_{j,j+1} {{< /katex >}} for \\( j = N-1 \\).

<p align="center"> <img alt="img/amath581/hat_overlap_stiffness.svg" src="/r/img/amath581/hat_overlap_stiffness.svg" width="600" /> </p>

<p align="center"><em>The entries of row {{< katex >}} j {{< /katex >}} of {{< katex >}} A {{< /katex >}} and their relation to the {{< katex >}} \phi_n {{< /katex >}}. Only {{< katex >}} \phi_{j-1} {{< /katex >}}, {{< katex >}} \phi_j {{< /katex >}}, and {{< katex >}} \phi_{j+1} {{< /katex >}} overlap with {{< katex >}} \phi_j {{< /katex >}}, so the compact support of the hat functions makes most entries of {{< katex >}} A {{< /katex >}} zero.</em></p>

Since we prescribed the {{< katex >}} \phi_j {{< /katex >}}, we can compute these integrals analytically. Write {{< katex >}} \Delta t_j = t_j - t_{j-1} {{< /katex >}} for the length of the \\( j \\)-th cell. The derivative of each hat function is piecewise constant:

{{< katex display >}}
\phi_j'(t) = \begin{cases}
\dfrac{1}{\Delta t_j} & t \in (t_{j-1}, t_j) \\[6pt]
-\dfrac{1}{\Delta t_{j+1}} & t \in (t_j, t_{j+1}) \\[6pt]
0 & \text{otherwise}
\end{cases}
{{< /katex >}}

Therefore

{{< katex display >}}
\begin{aligned}
A_{j,j-1} &= \int_{t_{j-1}}^{t_j} \left( -\frac{1}{\Delta t_j} \right) \frac{1}{\Delta t_j} \dd t = -\frac{1}{\Delta t_j} \\
A_{j,j} &= \int_{t_{j-1}}^{t_j} \frac{1}{\Delta t_j^2} \dd t + \int_{t_j}^{t_{j+1}} \frac{1}{\Delta t_{j+1}^2} \dd t = \frac{1}{\Delta t_j} + \frac{1}{\Delta t_{j+1}} \\
A_{j,j+1} &= \int_{t_j}^{t_{j+1}} \frac{1}{\Delta t_{j+1}} \left( -\frac{1}{\Delta t_{j+1}} \right) \dd t = -\frac{1}{\Delta t_{j+1}}
\end{aligned}
{{< /katex >}}

In particular, \\( A \\) is symmetric and tridiagonal. On a uniform grid with {{< katex >}} \Delta t_j = \Delta t {{< /katex >}},

{{< katex display >}}
A = \frac{1}{\Delta t} \begin{bmatrix}
2 & -1 & & & \\
-1 & 2 & -1 & & \\
& \ddots & \ddots & \ddots & \\
& & -1 & 2 & -1 \\
& & & -1 & 2
\end{bmatrix}
{{< /katex >}}

which is exactly \\( \Delta t \\) times the matrix of the second-order [centered finite difference](13-finite-differences.md#example-poissons-equation) discretization of \\( -u'' \\).

### Computing the Load Vector

For the right-hand side,

{{< katex display >}}
f_j = \int_{t_{j-1}}^{t_{j+1}} f(t) \, \phi_j(t) \dd t
{{< /katex >}}

which can be estimated with [quadrature rules](09-runge-kutta.md#quadrature) like the trapezoidal rule or Simpson's rule.

It's instructive to use the composite trapezoidal rule on the two cells {{< katex >}} [t_{j-1}, t_j] {{< /katex >}} and {{< katex >}} [t_j, t_{j+1}] {{< /katex >}}. Since {{< katex >}} \phi_j(t_j) = 1 {{< /katex >}} and {{< katex >}} \phi_j(t_{j-1}) = \phi_j(t_{j+1}) = 0 {{< /katex >}},

{{< katex display >}}
\begin{aligned}
f_j &\approx \frac{\Delta t_j}{2} \Big( f(t_{j-1}) \phi_j(t_{j-1}) + f(t_j) \phi_j(t_j) \Big) + \frac{\Delta t_{j+1}}{2} \Big( f(t_j) \phi_j(t_j) + f(t_{j+1}) \phi_j(t_{j+1}) \Big) \\
&= \frac{\Delta t_j + \Delta t_{j+1}}{2} f(t_j)
\end{aligned}
{{< /katex >}}

On a uniform grid this is simply {{< katex >}} f_j \approx \Delta t \, f(t_j) {{< /katex >}}, so the \\( j \\)-th equation of {{< katex >}} A \vec{c} = \vec{f} {{< /katex >}} reads

{{< katex display >}}
\frac{-c_{j-1} + 2c_j - c_{j+1}}{\Delta t^2} = f(t_j) \qquad j = 1, \ldots, N-1
{{< /katex >}}

with {{< katex >}} c_0 = c_N = 0 {{< /katex >}}. Furthermore, since {{< katex >}} \phi_n(t_j) = 1 {{< /katex >}} if \\( n = j \\) and \\( 0 \\) otherwise, {{< katex >}} u(t_j) = c_j {{< /katex >}}: the coefficients are exactly the values of the FEM solution at the grid points.

> [!IMPORTANT]
>
> With hat functions on a uniform grid and the trapezoidal rule for the load vector, the FEM reproduces *exactly* the second-order centered finite difference scheme for {{< katex >}} -u'' = f {{< /katex >}}.
>
> The advantage of the FEM point of view is that it extends naturally to non-uniform grids, to more accurate quadrature rules for {{< katex >}} f_j {{< /katex >}}, and to higher-order basis functions.
