---
title: "Solving the Heat Equation with the Method of Lines"
weight: 180
---

# Solving the Heat Equation with the Method of Lines

Here we take a close look at the [method of lines](17-intro-to-pdes.md#the-method-of-lines) for the 1D heat equation

{{< katex display >}}
\begin{aligned}
&\pdv{u}{t} = \frac{\partial^2 u}{\partial x^2} + f && (t, x) \in (0, 1] \times (0, 1) \\
&u(0, x) = c(x) && x \in (0, 1) \\
&u(t, 0) = u(t, 1) = 0 && t \in [0, 1]
\end{aligned}
{{< /katex >}}

by turning the PDE into a system of ODEs. For an arbitrary time-dependent PDE, the method of lines consists of three steps:

1. **Discretize the PDE in space** using a method of choice, e.g. FDM, spectral, FEM, etc.
2. **Write down a system of ODEs** for the coefficients describing the spatial discretization.
3. **Solve the system of ODEs** using an appropriate time integrator.

## Step 1: Discretize in Space

We use the finite difference method, as in the previous lecture. Take a uniform spatial grid {{< katex >}} x_m = m \Delta x {{< /katex >}} for {{< katex >}} m = 0, \ldots, M {{< /katex >}}, {{< katex >}} \Delta x = 1/M {{< /katex >}}. The right-hand side of the PDE only involves {{< katex >}} u_{xx} {{< /katex >}}, so we use the centered difference formula

{{< katex display >}}
u_{xx}(t, x_m) = \frac{u(t, x_{m-1}) - 2u(t, x_m) + u(t, x_{m+1})}{\Delta x^2} + \mathcal{O}(\Delta x^2)
{{< /katex >}}

The Dirichlet boundary conditions give {{< katex >}} u(t, x_0) = u(t, x_M) = 0 {{< /katex >}}. Evaluating the PDE at the points {{< katex >}} (t, x_m) {{< /katex >}} for \\( t \in (0, 1] \\),

{{< katex display >}}
\begin{aligned}
&\pdv{u}{t}(t, x_m) = \frac{u(t, x_{m-1}) - 2u(t, x_m) + u(t, x_{m+1})}{\Delta x^2} + f(t, x_m) \\
&\hphantom{\pdv{u}{t}(t, x_m) =} + \mathcal{O}(\Delta x^2) \\
&u(0, x_m) = c(x_m) && m = 1, \ldots, M-1 \\
&u(t, x_0) = u(t, x_M) = 0 && t \in [0, 1]
\end{aligned}
{{< /katex >}}

## Step 2: Write the Semi-Discrete PDE as a System of ODEs

Introduce functions {{< katex >}} u_m : [0, 1] \to \mathbb{R} {{< /katex >}} with {{< katex >}} u_m(t) \approx u(t, x_m) {{< /katex >}}. Thanks to the boundary conditions, {{< katex >}} u_0(t) = u_M(t) = 0 {{< /katex >}} immediately. For the rest, dropping the {{< katex >}} \mathcal{O}(\Delta x^2) {{< /katex >}} error terms gives the ODE system

{{< katex display >}}
\begin{aligned}
u_1' &= \frac{1}{\Delta x^2} \big( -2u_1(t) + u_2(t) \big) + f_1(t) \\
u_m' &= \frac{1}{\Delta x^2} \big( u_{m-1}(t) - 2u_m(t) + u_{m+1}(t) \big) + f_m(t) \qquad m = 2, \ldots, M-2 \\
u_{M-1}' &= \frac{1}{\Delta x^2} \big( u_{M-2}(t) - 2u_{M-1}(t) \big) + f_{M-1}(t)
\end{aligned}
{{< /katex >}}

with initial condition {{< katex >}} u_m(0) = c_m = c(x_m) {{< /katex >}} and source functions {{< katex >}} f_m(t) = f(t, x_m) {{< /katex >}}. In matrix form,

{{< katex display >}}
\vec{u}'(t) = A \vec{u}(t) + \vec{f}(t) \qquad \vec{u}(0) = \vec{c}
{{< /katex >}}

where

{{< katex display >}}
A = \frac{1}{\Delta x^2} \begin{bmatrix}
-2 & 1 & & & \\
1 & -2 & 1 & & \\
& \ddots & \ddots & \ddots & \\
& & 1 & -2 & 1 \\
& & & 1 & -2
\end{bmatrix} \in \mathbb{R}^{(M-1) \times (M-1)}
{{< /katex >}}

and {{< katex >}} \vec{u}(t) = (u_1(t), \ldots, u_{M-1}(t)) {{< /katex >}}, {{< katex >}} \vec{f}(t) = (f_1(t), \ldots, f_{M-1}(t)) {{< /katex >}}, {{< katex >}} \vec{c} = (c_1, \ldots, c_{M-1}) {{< /katex >}}.

## Step 3: Solve the ODE System

With the ODE system in hand, we can use our favorite methods from [Part I](03-euler-methods.md) to approximate {{< katex >}} \vec{u}(t) {{< /katex >}}. With forward Euler,

{{< katex display >}}
\vec{u}_{n+1} = \vec{u}_n + \Delta t \left( A \vec{u}_n + \vec{f}_n \right) \qquad n = 0, \ldots, N-1
{{< /katex >}}

where {{< katex >}} \Delta t = 1/N {{< /katex >}} as usual. We could just as well use Runge-Kutta or linear multistep methods, or implicit methods like backward Euler,

{{< katex display >}}
\vec{u}_{n+1} = \vec{u}_n + \Delta t \left( A \vec{u}_{n+1} + \vec{f}_{n+1} \right)
\quad \Longleftrightarrow \quad
(I - \Delta t A) \vec{u}_{n+1} = \vec{u}_n + \Delta t \vec{f}_{n+1}
{{< /katex >}}

Choosing the solver is a delicate matter here, because the system can become very stiff.

## Stiffness of the Semi-Discrete System

To see this, consider the simpler problem {{< katex >}} \vec{f} = 0 {{< /katex >}}, so the system is {{< katex >}} \vec{u}' = A \vec{u} {{< /katex >}}. The matrix \\( A \\) is symmetric (and negative definite), so it's diagonalizable. In fact its eigenvectors and eigenvalues are

{{< katex display >}}
\vec{q}_k = \big( \sin(k\pi x_1), \sin(k\pi x_2), \ldots, \sin(k\pi x_{M-1}) \big)
{{< /katex >}}

{{< katex display >}}
\lambda_k = -\frac{4}{\Delta x^2} \sin^2\left( \frac{k \pi \Delta x}{2} \right)
\qquad k = 1, \ldots, M-1
{{< /katex >}}

i.e. {{< katex >}} (\vec{q}_k)_m = \sin(k \pi m \Delta x) {{< /katex >}}. We can verify this directly with the identity {{< katex >}} \sin(\alpha - \beta) + \sin(\alpha + \beta) = 2\sin(\alpha)\cos(\beta) {{< /katex >}}:

{{< katex display >}}
\frac{(\vec{q}_k)_{m-1} - 2(\vec{q}_k)_m + (\vec{q}_k)_{m+1}}{\Delta x^2}
= \frac{2\cos(k\pi\Delta x) - 2}{\Delta x^2} (\vec{q}_k)_m
= -\frac{4}{\Delta x^2} \sin^2\left( \frac{k\pi\Delta x}{2} \right) (\vec{q}_k)_m
{{< /katex >}}

The first and last rows are covered because {{< katex >}} (\vec{q}_k)_0 = \sin(0) = 0 {{< /katex >}} and {{< katex >}} (\vec{q}_k)_M = \sin(k\pi) = 0 {{< /katex >}}. (These are the discrete analogues of the eigenfunctions {{< katex >}} \sin(k\pi x) {{< /katex >}} of {{< katex >}} \partial_{xx} {{< /katex >}}, the same sine basis we used for [spectral collocation](15-ansatz-methods.md#spectral-collocation-with-a-sine-basis).)

All the eigenvalues are negative, and they range between

{{< katex display >}}
\lambda_1 = -\frac{4}{\Delta x^2} \sin^2\left( \frac{\pi \Delta x}{2} \right) \approx -\pi^2
\qquad \text{and} \qquad
\lambda_{M-1} = -\frac{4}{\Delta x^2} \cos^2\left( \frac{\pi \Delta x}{2} \right) \approx -\frac{4}{\Delta x^2}
{{< /katex >}}

so the [stiffness ratio](08-stiffness.md#stiffness-ratio) grows like {{< katex >}} \Delta x^{-2} {{< /katex >}}. Recall that for forward Euler to be [absolutely stable for a system](08-stiffness.md#stability-for-systems) we need

{{< katex display >}}
\Delta t \leq \min_k \frac{2}{|\lambda_k|}
{{< /katex >}}

which here, for small \\( \Delta x \\), gives the condition

{{< katex display >}}
\Delta t \leq \frac{1}{2} \Delta x^2
{{< /katex >}}

(Exactly, {{< katex >}} \Delta t \leq \frac{\Delta x^2}{2\cos^2(\pi \Delta x / 2)} {{< /katex >}}, which is slightly larger.) In other words, as we refine the spatial grid, the time step has to shrink *quadratically* to keep the solution stable.

> [!IMPORTANT]
>
> This is a very severe constraint, and other explicit solvers inherit it too. It comes from the semi-discrete system {{< katex >}} \vec{u}' = A\vec{u} + \vec{f} {{< /katex >}} being very stiff. Other parabolic PDEs behave the same way, so when solving them we try to avoid explicit ODE solvers and rely on implicit ones.

## Numerical Experiments

Take \\( f = 0 \\), \\( M = 50 \\) (so {{< katex >}} \Delta x^2 / 2 = 2 \times 10^{-4} {{< /katex >}}), and an initial condition \\( c(x) \\) that mixes a skinny and a wide Gaussian. The skinny Gaussian has a lot of high-frequency content, i.e. large components along the eigenvectors {{< katex >}} \vec{q}_k {{< /katex >}} with large {{< katex >}} |\lambda_k| {{< /katex >}}, exactly the modes forward Euler amplifies when \\( \Delta t \\) is too large. Since the solution decays quickly, we only solve on \\( t \in (0, 0.1] \\).

<p align="center"> <img alt="img/amath581/heat_fe_vs_be.webp" src="/r/img/amath581/heat_fe_vs_be.webp" width="100%" /> </p>

<p align="center"><em>The heat equation with {{< katex >}} f = 0 {{< /katex >}}, solved with backward Euler (left) and with forward Euler with a time step slightly below (middle) and slightly above (right) the stability threshold {{< katex >}} \Delta t \leq \Delta x^2 / 2 {{< /katex >}}.</em></p>

- Backward Euler with {{< katex >}} \Delta t / \Delta x^2 = 2.5 {{< /katex >}} and forward Euler with {{< katex >}} \Delta t / \Delta x^2 \approx 0.48 {{< /katex >}} give essentially the same solution, even though backward Euler takes about five times fewer steps.
- Increasing the forward Euler step only slightly, to {{< katex >}} \Delta t / \Delta x^2 \approx 0.507 {{< /katex >}} (just past the exact threshold of about \\( 0.5005 \\) for \\( M = 50 \\)), pushes {{< katex >}} 1 + \Delta t \lambda_{M-1} {{< /katex >}} below \\( -1 \\). The highest-frequency mode {{< katex >}} \vec{q}_{M-1} {{< /katex >}} (a zigzag on the grid) flips sign and grows at every step, and eventually swamps the solution.
- With {{< katex >}} \Delta t = 10^{-3} {{< /katex >}}, the step backward Euler used, forward Euler blows up and reaches values of order {{< katex >}} 10^{90} {{< /katex >}} by \\( t = 0.1 \\).

Finally, we solve with a nontrivial, time-independent source term \\( f(x) \\) (a mixture of three Gaussians), using backward Euler with an even larger time step {{< katex >}} \Delta t / \Delta x^2 = 5 {{< /katex >}} on \\( t \in (0, 0.5] \\), which is long enough for the solution to settle. The solution converges to the steady state {{< katex >}} u_\infty {{< /katex >}}, which solves the [BVP](12-bvp-motivation.md#poissons-equation) {{< katex >}} -u_\infty'' = f {{< /katex >}}, {{< katex >}} u_\infty(0) = u_\infty(1) = 0 {{< /katex >}}: a parabolic PDE relaxing to its elliptic steady state.

<p align="center"> <img alt="img/amath581/heat_forced.webp" src="/r/img/amath581/heat_forced.webp" width="100%" /> </p>

<p align="center"><em>The heat equation with a source term {{< katex >}} f(x) {{< /katex >}} that is a mixture of three Gaussians (left). The backward Euler solution (right) converges to the steady state {{< katex >}} u_\infty {{< /katex >}} (middle) as {{< katex >}} t {{< /katex >}} grows.</em></p>
