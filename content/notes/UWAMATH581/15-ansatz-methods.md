---
title: "Ansatz Methods and Spectral Collocation"
weight: 150
---

# Ansatz Methods and Spectral Collocation

## From Mesh Functions to Functions

Up to now we've represented solutions of ODEs (IVPs or BVPs) on an interval {{< katex >}} [a, b] \subseteq \mathbb{R} {{< /katex >}} using **mesh functions**: we store a numerical solution {{< katex >}} \vec{u} = (u_0, \ldots, u_N) \approx (u(t_0), \ldots, u(t_N)) {{< /katex >}} on a grid {{< katex >}} t_0, \ldots, t_N {{< /katex >}}.

But \\( \vec{u} \\) is a vector in {{< katex >}} \mathbb{R}^{N+1} {{< /katex >}} (or {{< katex >}} \mathbb{C}^{N+1} {{< /katex >}}), while the true solution is a function {{< katex >}} u : [a, b] \to \mathbb{R} {{< /katex >}}. There's a mismatch between what our algorithms produce and what we're trying to approximate. What if we want an approximation of \\( u(t) \\) for some {{< katex >}} t \in (t_n, t_{n+1}) {{< /katex >}}?

A natural approach is to build one from the numerical estimates {{< katex >}} u_n {{< /katex >}} and {{< katex >}} u_{n+1} {{< /katex >}}. The simplest is the **piecewise linear interpolant**

{{< katex display >}}
\hat{u}(t) = \frac{u_{n+1} - u_n}{t_{n+1} - t_n} (t - t_n) + u_n \qquad \text{if } t \in [t_n, t_{n+1})
{{< /katex >}}

Now \\( \hat{u} \\) is a proper function on \\( [a, b] \\), which is the object we were after all along.

<p align="center"> <img alt="img/amath581/piecewise_linear_interpolant_demo.svg" src="/r/img/amath581/piecewise_linear_interpolant_demo.svg" width="600" /> </p>

<p align="center"><em>The IVP {{< katex >}} u' = \cos(2t) u {{< /katex >}}, {{< katex >}} u(0) = 1 {{< /katex >}}: the true solution, the forward Euler mesh function {{< katex >}} \vec{u} {{< /katex >}} (dots), and its piecewise linear interpolant {{< katex >}} \hat{u} {{< /katex >}}.</em></p>

## Hat Functions

Define the **hat functions** {{< katex >}} \phi_n {{< /katex >}}:

{{< katex display >}}
\phi_0(t) = \begin{cases}
\dfrac{t_1 - t}{t_1 - t_0} & t \in [t_0, t_1] \\[6pt]
0 & \text{otherwise}
\end{cases}
\qquad
\phi_N(t) = \begin{cases}
\dfrac{t - t_{N-1}}{t_N - t_{N-1}} & t \in [t_{N-1}, t_N] \\[6pt]
0 & \text{otherwise}
\end{cases}
{{< /katex >}}

and for the interior indices \\( n = 1, \ldots, N-1 \\)

{{< katex display >}}
\phi_n(t) = \begin{cases}
\dfrac{t - t_{n-1}}{t_n - t_{n-1}} & t \in [t_{n-1}, t_n] \\[6pt]
\dfrac{t_{n+1} - t}{t_{n+1} - t_n} & t \in [t_n, t_{n+1}] \\[6pt]
0 & \text{otherwise}
\end{cases}
{{< /katex >}}

<p align="center"> <img alt="img/amath581/hat_functions.svg" src="/r/img/amath581/hat_functions.svg" width="600" /> </p>

<p align="center"><em>The hat functions {{< katex >}} \phi_n {{< /katex >}}. Each is equal to 1 at its own mesh point {{< katex >}} t_n {{< /katex >}} and 0 at every other mesh point.</em></p>

With a little algebra (left for homework), one can show

{{< katex display >}}
\hat{u}(t) = \sum_{n=0}^N u_n \phi_n(t)
{{< /katex >}}

(On each interval {{< katex >}} [t_n, t_{n+1}] {{< /katex >}} only {{< katex >}} \phi_n {{< /katex >}} and {{< katex >}} \phi_{n+1} {{< /katex >}} are nonzero, and they're the two linear functions that interpolate the values \\( 1, 0 \\) and \\( 0, 1 \\) at the endpoints.)

## Linear Ansatz Methods

This observation is the key idea behind **ansatz methods** for BVPs, and later for PDEs.

> [!NOTE]
>
> ### Definition: **Linear Ansatz Method**
>
> A linear ansatz method assumes that the numerical solution can be written as
>
> {{< katex display >}}
\hat{u}(t) = \sum_{n=0}^N c_n \varphi_n(t)
{{< /katex >}}
>
> where the {{< katex >}} \varphi_n : [a, b] \to \mathbb{R} {{< /katex >}} (or \\( \mathbb{C} \\)) are given **basis functions** and the coefficients {{< katex >}} c_n {{< /katex >}} describe the approximation. The method then computes the coefficients {{< katex >}} \{c_n\}_{n=0}^N {{< /katex >}} so that \\( \hat{u} \\) is a good approximation to the solution \\( u \\).

## Spectral Collocation with a Sine Basis

Consider our usual BVP

{{< katex display >}}
-u''(t) = f(t) \qquad t \in (0, 1) \qquad u(0) = u(1) = 0
{{< /katex >}}

Substituting the ansatz into the BVP gives

{{< katex display >}}
-\sum_{n=0}^N c_n \varphi_n''(t) = f(t) \quad t \in (0, 1) \qquad \sum_{n=0}^N c_n \varphi_n(0) = \sum_{n=0}^N c_n \varphi_n(1) = 0
{{< /katex >}}

and our goal is to compute the {{< katex >}} c_n {{< /katex >}}. Choosing the {{< katex >}} \varphi_n {{< /katex >}} intelligently simplifies this a lot. Take {{< katex >}} \varphi_n(t) = \sin(n \pi t) {{< /katex >}}:

- {{< katex >}} \varphi_n(0) = \varphi_n(1) = 0 {{< /katex >}}, so the Dirichlet boundary conditions are satisfied automatically.
- The basis functions are eigenfunctions of the second derivative:

{{< katex display >}}
\varphi_n''(t) = \left( \sin(n \pi t) \right)'' = -(n \pi)^2 \sin(n \pi t) = -(n \pi)^2 \varphi_n(t)
{{< /katex >}}

Since {{< katex >}} \varphi_0 \equiv 0 {{< /katex >}} we drop the \\( n = 0 \\) term, and we truncate the sum at \\( n = N - 1 \\) so the number of unknowns matches the number of interior grid points below. The BVP becomes

{{< katex display >}}
\sum_{n=1}^{N-1} c_n (n \pi)^2 \varphi_n(t) = f(t)
{{< /katex >}}

The {{< katex >}} \varphi_n {{< /katex >}} are known, so we just evaluate this equation on a uniform grid {{< katex >}} t_j = j \Delta t {{< /katex >}}, {{< katex >}} \Delta t = 1/N {{< /katex >}}:

{{< katex display >}}
\sum_{n=1}^{N-1} c_n (n \pi)^2 \varphi_n(j \Delta t) = f(j \Delta t) \qquad j = 1, \ldots, N-1
{{< /katex >}}

In matrix form,

{{< katex display >}}
A \vec{c} = \vec{f} \qquad A_{jn} = (n \pi)^2 \sin(n \pi j \Delta t) \qquad f_j = f(j \Delta t)
{{< /katex >}}

> [!NOTE]
>
> ### Definition: **Collocation Method**
>
> A collocation method is any ansatz method where we assume {{< katex >}} \hat{u} = \sum_n c_n \varphi_n {{< /katex >}} for some basis {{< katex >}} \varphi_n {{< /katex >}}, plug it into the BVP, and require the residual to be zero on a set of grid points (the **collocation points**).
>
> The method above, with the sine basis, is an instance of a **spectral collocation method** (see Trefethen, *Spectral Methods in MATLAB*, 2000).

This sine-basis method is incredibly fast. The matrix factors as {{< katex >}} A = S \Lambda {{< /katex >}} with {{< katex >}} S_{jn} = \sin(n \pi j / N) {{< /katex >}} and {{< katex >}} \Lambda = \operatorname{diag}\left( (n\pi)^2 \right) {{< /katex >}}. Applying {{< katex >}} S^{-1} {{< /katex >}} is (up to scaling, since {{< katex >}} S^2 = \frac{N}{2} I {{< /katex >}}) a **discrete sine transform**, which an FFT-style algorithm computes in {{< katex >}} \mathcal{O}(N \log N) {{< /katex >}} operations. So the whole system can be solved in {{< katex >}} \mathcal{O}(N \log N) {{< /katex >}}, compared to {{< katex >}} \mathcal{O}(N^3) {{< /katex >}} for a dense solve.
