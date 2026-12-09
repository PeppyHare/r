---
title: "Rayleigh Quotient, Inverse Iteration"
weight: 270
---

# Rayleigh Quotient, Inverse Iteration

Here we meet three classical eigenvalue algorithms: power iteration, inverse iteration, and Rayleigh quotient iteration. Each is useful on its own in some circumstances, especially inverse iteration, which is the standard way to find an eigenvector when the eigenvalue is known. Together they are the ingredients of the QR algorithm of Lectures 28 and 29.

## Restriction to Real Symmetric Matrices

Most algorithmic ideas in numerical linear algebra apply to general matrices or, with simplifications, to hermitian ones. That remains partly true for Lectures 27 through 30, but the differences between the general and hermitian cases are sizable here. So in these four lectures we consider only matrices that are real and symmetric, and we take {{< katex >}} \|\cdot\| = \|\cdot\|_2 {{< /katex >}} throughout.

For these four lectures, then: {{< katex >}} A = A^T \in \mathbb{R}^{m \times m} {{< /katex >}}, {{< katex >}} x \in \mathbb{R}^m {{< /katex >}}, {{< katex >}} x^* = x^T {{< /katex >}}, and {{< katex >}} \|x\| = \sqrt{x^T x} {{< /katex >}}. In particular {{< katex >}} A {{< /katex >}} has real eigenvalues and a complete set of orthogonal eigenvectors, written

{{< katex display >}}
\begin{aligned}
\text{real eigenvalues:} &\quad \lambda_1, \ldots, \lambda_m, \\
\text{orthonormal eigenvectors:} &\quad q_1, \ldots, q_m.
\end{aligned}
{{< /katex >}}

The eigenvectors are normalized by {{< katex >}} \|q_j\| = 1 {{< /katex >}}, and the ordering of the eigenvalues is specified when it is needed.

Most of what follows belongs to Phase 2 of the two phases of Lecture 25. By the time these ideas are applied, {{< katex >}} A {{< /katex >}} will be not just real and symmetric but tridiagonal. The tridiagonal structure is occasionally important mathematically (for instance in choosing shifts for the QR algorithm) and always important algorithmically, since it reduces many steps from {{< katex >}} O(m^3) {{< /katex >}} to {{< katex >}} O(m) {{< /katex >}} flops. See the operation counts at the end.

## Rayleigh Quotient

The *Rayleigh quotient* of a vector {{< katex >}} x \in \mathbb{R}^m {{< /katex >}} is the scalar

{{< katex display >}}
r(x) = \frac{x^T A x}{x^T x}. \tag{27.1}
{{< /katex >}}

If {{< katex >}} x {{< /katex >}} is an eigenvector, then {{< katex >}} r(x) = \lambda {{< /katex >}} is the corresponding eigenvalue.

**Motivation as a least squares problem.** Given {{< katex >}} x {{< /katex >}}, which scalar {{< katex >}} \alpha {{< /katex >}} "acts most like an eigenvalue" for {{< katex >}} x {{< /katex >}}, in the sense of minimizing {{< katex >}} \|Ax - \alpha x\|_2 {{< /katex >}}? This is an {{< katex >}} m \times 1 {{< /katex >}} least squares problem of the form {{< katex >}} x \alpha \approx Ax {{< /katex >}}, in which {{< katex >}} x {{< /katex >}} is the matrix, {{< katex >}} \alpha {{< /katex >}} is the unknown vector, and {{< katex >}} Ax {{< /katex >}} is the right-hand side. The normal equations (11.9) for this system read {{< katex >}} x^T x \, \alpha = x^T A x {{< /katex >}}, so the answer is {{< katex >}} \alpha = r(x) {{< /katex >}}. Thus {{< katex >}} r(x) {{< /katex >}} is a natural eigenvalue estimate when {{< katex >}} x {{< /katex >}} is close to, but not equal to, an eigenvector.

**Gradient.** To make this quantitative, we view {{< katex >}} x \in \mathbb{R}^m {{< /katex >}} as a variable, so that {{< katex >}} r {{< /katex >}} is a function {{< katex >}} \mathbb{R}^m \to \mathbb{R} {{< /katex >}}, and ask how {{< katex >}} r(x) {{< /katex >}} behaves locally when {{< katex >}} x {{< /katex >}} is near an eigenvector. The partial derivatives of {{< katex >}} r(x) {{< /katex >}} with respect to the coordinates {{< katex >}} x_j {{< /katex >}} are

{{< katex display >}}
\begin{aligned}
\frac{\partial r(x)}{\partial x_j}
&= \frac{\frac{\partial}{\partial x_j}(x^T A x)}{x^T x} - \frac{(x^T A x) \frac{\partial}{\partial x_j}(x^T x)}{(x^T x)^2} \\
&= \frac{2 (Ax)_j}{x^T x} - \frac{(x^T A x) \, 2 x_j}{(x^T x)^2}
= \frac{2}{x^T x} \bigl( Ax - r(x) x \bigr)_j .
\end{aligned}
{{< /katex >}}

Collecting these into an {{< katex >}} m {{< /katex >}}-vector gives the *gradient* of {{< katex >}} r(x) {{< /katex >}}:

{{< katex display >}}
\nabla r(x) = \frac{2}{x^T x} \bigl( Ax - r(x) x \bigr). \tag{27.2}
{{< /katex >}}

At an eigenvector {{< katex >}} x {{< /katex >}} of {{< katex >}} A {{< /katex >}}, the gradient is the zero vector. Conversely, if {{< katex >}} \nabla r(x) = 0 {{< /katex >}} with {{< katex >}} x \ne 0 {{< /katex >}}, then {{< katex >}} x {{< /katex >}} is an eigenvector and {{< katex >}} r(x) {{< /katex >}} is the corresponding eigenvalue.

**Geometric picture.** The eigenvectors of {{< katex >}} A {{< /katex >}} are the *stationary points* of the function {{< katex >}} r(x) {{< /katex >}}, and the eigenvalues of {{< katex >}} A {{< /katex >}} are the values of {{< katex >}} r(x) {{< /katex >}} at these stationary points. Since {{< katex >}} r(x) {{< /katex >}} does not depend on the scale of {{< katex >}} x {{< /katex >}}, the stationary points lie along lines through the origin in {{< katex >}} \mathbb{R}^m {{< /katex >}}. If we normalize by restricting to the unit sphere {{< katex >}} \|x\| = 1 {{< /katex >}}, they become isolated points (assuming the eigenvalues of {{< katex >}} A {{< /katex >}} are simple). For {{< katex >}} m = 3 {{< /katex >}} this gives three mutually orthogonal stationary points on the sphere, together with their antipodes: a maximum, a minimum, and a saddle of {{< katex >}} r(x) {{< /katex >}} (Figure 27.1).

<p align="center"> <img alt="Figure 27.1: level curves of the Rayleigh quotient on the unit sphere, with its three stationary points" src="/r/img/amath584/fig27-1-rayleigh-sphere.svg" width="45%" /> </p>

<p align="center"><em>Figure 27.1. Level curves of {{< katex >}} r(x) {{< /katex >}} on the unit sphere in {{< katex >}} \mathbb{R}^3 {{< /katex >}} for the matrix of Example 27.1 below. The stationary points are the normalized eigenvectors {{< katex >}} q_1, q_2, q_3 {{< /katex >}} (their antipodes are on the hidden side), and the values of {{< katex >}} r {{< /katex >}} there are the eigenvalues.</em></p>

**Quadratic accuracy.** Let {{< katex >}} q_J {{< /katex >}} be one of the eigenvectors of {{< katex >}} A {{< /katex >}}. Since {{< katex >}} \nabla r(q_J) = 0 {{< /katex >}} and {{< katex >}} r(x) {{< /katex >}} is smooth everywhere except at the origin {{< katex >}} x = 0 {{< /katex >}}, the first-order term of the Taylor expansion about {{< katex >}} q_J {{< /katex >}} vanishes, and

{{< katex display >}}
r(x) - r(q_J) = O(\|x - q_J\|^2) \quad \text{as } x \to q_J. \tag{27.3}
{{< /katex >}}

The Rayleigh quotient is a *quadratically accurate* estimate of an eigenvalue. This is the source of its power.

A more explicit derivation of (27.3) expands {{< katex >}} x {{< /katex >}} in the eigenvectors {{< katex >}} q_1, \ldots, q_m {{< /katex >}} of {{< katex >}} A {{< /katex >}}. If {{< katex >}} x = \sum_{j=1}^m a_j q_j {{< /katex >}}, then

{{< katex display >}}
r(x) = \frac{\sum_{j=1}^m a_j^2 \lambda_j}{\sum_{j=1}^m a_j^2}.
{{< /katex >}}

So {{< katex >}} r(x) {{< /katex >}} is a weighted mean of the eigenvalues of {{< katex >}} A {{< /katex >}}, with weights equal to the squares of the coordinates of {{< katex >}} x {{< /katex >}} in the eigenvector basis. Because the coordinates are squared, if {{< katex >}} \lvert a_j / a_J \rvert \le \epsilon {{< /katex >}} for all {{< katex >}} j \ne J {{< /katex >}}, then {{< katex >}} r(x) - r(q_J) = O(\epsilon^2) {{< /katex >}}.

## Power Iteration

Now a different thread. Suppose {{< katex >}} v^{(0)} {{< /katex >}} is a vector with {{< katex >}} \|v^{(0)}\| = 1 {{< /katex >}}. *Power iteration*, mentioned in Lecture 25 as a not especially good idea, can be expected to produce a sequence {{< katex >}} v^{(i)} {{< /katex >}} that converges to an eigenvector corresponding to the largest eigenvalue of {{< katex >}} A {{< /katex >}}.

```pseudocode
\begin{algorithm}
\caption{Algorithm 27.1: Power Iteration}
\begin{algorithmic}
\State $v^{(0)} =$ some vector with $\| v^{(0)} \| = 1$
\For{$k = 1, 2, \ldots$}
    \State $w = A v^{(k-1)}$ \Comment{apply $A$}
    \State $v^{(k)} = w / \| w \|$ \Comment{normalize}
    \State $\lambda^{(k)} = (v^{(k)})^T A v^{(k)}$ \Comment{Rayleigh quotient}
\EndFor
\end{algorithmic}
\end{algorithm}
```

In this algorithm and the ones below we ignore termination conditions and just write "for {{< katex >}} k = 1, 2, \ldots {{< /katex >}}". In practice termination conditions matter a great deal, and this is one of the places where high-quality software such as LAPACK or MATLAB is likely to beat a program written by an individual.

**Analysis.** Write {{< katex >}} v^{(0)} {{< /katex >}} as a linear combination of the orthonormal eigenvectors {{< katex >}} q_i {{< /katex >}}:

{{< katex display >}}
v^{(0)} = a_1 q_1 + a_2 q_2 + \cdots + a_m q_m.
{{< /katex >}}

Since {{< katex >}} v^{(k)} {{< /katex >}} is a multiple of {{< katex >}} A^k v^{(0)} {{< /katex >}}, we have for some constants {{< katex >}} c_k {{< /katex >}}

{{< katex display >}}
\begin{aligned}
v^{(k)} &= c_k A^k v^{(0)} \\
&= c_k \bigl( a_1 \lambda_1^k q_1 + a_2 \lambda_2^k q_2 + \cdots + a_m \lambda_m^k q_m \bigr) \\
&= c_k \lambda_1^k \bigl( a_1 q_1 + a_2 (\lambda_2/\lambda_1)^k q_2 + \cdots + a_m (\lambda_m/\lambda_1)^k q_m \bigr).
\end{aligned} \tag{27.4}
{{< /katex >}}

If {{< katex >}} \lambda_1 {{< /katex >}} dominates, every term in the parentheses but the first decays geometrically.

> **Theorem 27.1**
>
> Suppose {{< katex >}} \lvert \lambda_1 \rvert > \lvert \lambda_2 \rvert \ge \cdots \ge \lvert \lambda_m \rvert \ge 0 {{< /katex >}} and {{< katex >}} q_1^T v^{(0)} \ne 0 {{< /katex >}}. Then the iterates of Algorithm 27.1 satisfy
>
> {{< katex display >}}
\| v^{(k)} - (\pm q_1) \| = O\!\left( \left\lvert \frac{\lambda_2}{\lambda_1} \right\rvert^{k} \right), \qquad
\lvert \lambda^{(k)} - \lambda_1 \rvert = O\!\left( \left\lvert \frac{\lambda_2}{\lambda_1} \right\rvert^{2k} \right) \tag{27.5}
{{< /katex >}}
>
> as {{< katex >}} k \to \infty {{< /katex >}}. The {{< katex >}} \pm {{< /katex >}} sign means that at each step {{< katex >}} k {{< /katex >}}, one or the other choice of sign is to be taken, and then the indicated bound holds.

> **Proof**
>
> The first equation follows from (27.4), since {{< katex >}} a_1 = q_1^T v^{(0)} \ne 0 {{< /katex >}} by assumption. The second follows from the first together with the quadratic accuracy (27.3) of the Rayleigh quotient. If {{< katex >}} \lambda_1 > 0 {{< /katex >}}, the {{< katex >}} \pm {{< /katex >}} signs are all {{< katex >}} + {{< /katex >}} or all {{< katex >}} - {{< /katex >}}, whereas if {{< katex >}} \lambda_1 < 0 {{< /katex >}}, they alternate.

The {{< katex >}} \pm {{< /katex >}} signs in (27.5) and in the similar equations below are unappealing. They could be avoided by speaking of convergence of subspaces instead of vectors, saying that {{< katex >}} \langle v^{(k)} \rangle {{< /katex >}} converges to {{< katex >}} \langle q_1 \rangle {{< /katex >}}, but we do not do this, to avoid having to make precise what convergence of subspaces means.

**Limitations.** On its own, power iteration is of limited use.

1. It finds only the eigenvector corresponding to the largest eigenvalue.
2. Convergence is linear: the error shrinks by only a constant factor {{< katex >}} \approx \lvert \lambda_2 / \lambda_1 \rvert {{< /katex >}} per iteration.
3. That factor is only good if the largest eigenvalue is significantly larger than the others. If the two largest eigenvalues are close in magnitude, convergence is very slow.

Fortunately there is a way to amplify the differences between eigenvalues.

## Inverse Iteration

For any {{< katex >}} \mu \in \mathbb{R} {{< /katex >}} that is not an eigenvalue of {{< katex >}} A {{< /katex >}}, the eigenvectors of {{< katex >}} (A - \mu I)^{-1} {{< /katex >}} are the same as the eigenvectors of {{< katex >}} A {{< /katex >}}, and the corresponding eigenvalues are {{< katex >}} \{ (\lambda_j - \mu)^{-1} \} {{< /katex >}}, where {{< katex >}} \{\lambda_j\} {{< /katex >}} are the eigenvalues of {{< katex >}} A {{< /katex >}}. Now suppose {{< katex >}} \mu {{< /katex >}} is close to an eigenvalue {{< katex >}} \lambda_J {{< /katex >}} of {{< katex >}} A {{< /katex >}}. Then {{< katex >}} (\lambda_J - \mu)^{-1} {{< /katex >}} may be much larger than {{< katex >}} (\lambda_j - \mu)^{-1} {{< /katex >}} for all {{< katex >}} j \ne J {{< /katex >}}. So power iteration applied to {{< katex >}} (A - \mu I)^{-1} {{< /katex >}} converges rapidly to {{< katex >}} q_J {{< /katex >}}. This is *inverse iteration*.

```pseudocode
\begin{algorithm}
\caption{Algorithm 27.2: Inverse Iteration}
\begin{algorithmic}
\State $v^{(0)} =$ some vector with $\| v^{(0)} \| = 1$
\For{$k = 1, 2, \ldots$}
    \State Solve $(A - \mu I) w = v^{(k-1)}$ for $w$ \Comment{apply $(A - \mu I)^{-1}$}
    \State $v^{(k)} = w / \| w \|$ \Comment{normalize}
    \State $\lambda^{(k)} = (v^{(k)})^T A v^{(k)}$ \Comment{Rayleigh quotient}
\EndFor
\end{algorithmic}
\end{algorithm}
```

What if {{< katex >}} \mu {{< /katex >}} is an eigenvalue of {{< katex >}} A {{< /katex >}}, so that {{< katex >}} A - \mu I {{< /katex >}} is singular? Or nearly an eigenvalue, so that {{< katex >}} A - \mu I {{< /katex >}} is so ill-conditioned that we cannot expect to solve {{< katex >}} (A - \mu I) w = v^{(k-1)} {{< /katex >}} accurately? These apparent pitfalls cause no trouble at all. The book leaves the argument to Exercise 27.5: if the system is solved by a backward stable method, the computed {{< katex >}} \tilde{w} {{< /katex >}} may be far from {{< katex >}} w {{< /katex >}}, but the normalized vector {{< katex >}} \tilde{w} / \|\tilde{w}\| {{< /katex >}} is not far from {{< katex >}} w / \|w\| {{< /katex >}}.

Like power iteration, inverse iteration converges only linearly. But there are two improvements. We can choose which eigenvector is found, by supplying an estimate {{< katex >}} \mu {{< /katex >}} of its eigenvalue. And we can control the rate of linear convergence, since it depends on the quality of {{< katex >}} \mu {{< /katex >}}: if {{< katex >}} \mu {{< /katex >}} is much closer to one eigenvalue of {{< katex >}} A {{< /katex >}} than to the others, the largest eigenvalue of {{< katex >}} (A - \mu I)^{-1} {{< /katex >}} is much larger than the rest. The same reasoning as for power iteration gives the following.

> **Theorem 27.2**
>
> Suppose {{< katex >}} \lambda_J {{< /katex >}} is the closest eigenvalue to {{< katex >}} \mu {{< /katex >}} and {{< katex >}} \lambda_K {{< /katex >}} is the second closest, that is, {{< katex >}} \lvert \mu - \lambda_J \rvert < \lvert \mu - \lambda_K \rvert \le \lvert \mu - \lambda_j \rvert {{< /katex >}} for each {{< katex >}} j \ne J {{< /katex >}}. Furthermore, suppose {{< katex >}} q_J^T v^{(0)} \ne 0 {{< /katex >}}. Then the iterates of Algorithm 27.2 satisfy
>
> {{< katex display >}}
\| v^{(k)} - (\pm q_J) \| = O\!\left( \left\lvert \frac{\mu - \lambda_J}{\mu - \lambda_K} \right\rvert^{k} \right), \qquad
\lvert \lambda^{(k)} - \lambda_J \rvert = O\!\left( \left\lvert \frac{\mu - \lambda_J}{\mu - \lambda_K} \right\rvert^{2k} \right)
{{< /katex >}}
>
> as {{< katex >}} k \to \infty {{< /katex >}}, where the {{< katex >}} \pm {{< /katex >}} sign has the same meaning as in Theorem 27.1.

> **Proof**
>
> The book gives no separate proof, only the remark that the reasoning is the same as for power iteration. Spelled out: apply Theorem 27.1 to the matrix {{< katex >}} (A - \mu I)^{-1} {{< /katex >}}, whose eigenvectors are the {{< katex >}} q_j {{< /katex >}} and whose two largest eigenvalues in absolute value are {{< katex >}} (\lambda_J - \mu)^{-1} {{< /katex >}} and {{< katex >}} (\lambda_K - \mu)^{-1} {{< /katex >}}. The ratio of the second to the first is {{< katex >}} \lvert (\mu - \lambda_J)/(\mu - \lambda_K) \rvert {{< /katex >}}, which gives the eigenvector estimate. The eigenvalue estimate then follows from (27.3).

Inverse iteration is one of the most valuable tools in numerical linear algebra: it is the standard method for computing one or more eigenvectors of a matrix when the eigenvalues are already known. In that use, Algorithm 27.2 is applied as written, except that the Rayleigh quotient computation is dropped.

## Rayleigh Quotient Iteration

We now have a way to get an eigenvalue estimate from an eigenvector estimate (the Rayleigh quotient) and a way to get an eigenvector estimate from an eigenvalue estimate (inverse iteration). The obvious move is to alternate them: one step of inverse iteration takes an approximate {{< katex >}} \lambda_J {{< /katex >}} to an approximate {{< katex >}} q_J {{< /katex >}}, and the Rayleigh quotient takes the approximate {{< katex >}} q_J {{< /katex >}} back to a better approximate {{< katex >}} \lambda_J {{< /katex >}}.

<p align="center"> <img alt="Diagram: inverse iteration maps an approximate eigenvalue to an approximate eigenvector, and the Rayleigh quotient maps it back" src="/r/img/amath584/lec27-rqi-loop.svg" width="75%" /> </p>

<p align="center"><em>Alternating the two estimates.</em></p>

(The picture is slightly oversimplified: a step of inverse iteration needs a preliminary approximation to {{< katex >}} q_J {{< /katex >}} as well as the approximate {{< katex >}} \lambda_J {{< /katex >}}.) Using continually improving eigenvalue estimates as the shift increases the rate of convergence of inverse iteration at every step. The resulting algorithm is *Rayleigh quotient iteration*.

```pseudocode
\begin{algorithm}
\caption{Algorithm 27.3: Rayleigh Quotient Iteration}
\begin{algorithmic}
\State $v^{(0)} =$ some vector with $\| v^{(0)} \| = 1$
\State $\lambda^{(0)} = (v^{(0)})^T A v^{(0)} =$ corresponding Rayleigh quotient
\For{$k = 1, 2, \ldots$}
    \State Solve $(A - \lambda^{(k-1)} I) w = v^{(k-1)}$ for $w$ \Comment{apply $(A - \lambda^{(k-1)} I)^{-1}$}
    \State $v^{(k)} = w / \| w \|$ \Comment{normalize}
    \State $\lambda^{(k)} = (v^{(k)})^T A v^{(k)}$ \Comment{Rayleigh quotient}
\EndFor
\end{algorithmic}
\end{algorithm}
```

The convergence is spectacular: each iteration triples the number of digits of accuracy.

> **Theorem 27.3**
>
> Rayleigh quotient iteration converges to an eigenvalue/eigenvector pair for all except a set of measure zero of starting vectors {{< katex >}} v^{(0)} {{< /katex >}}. When it converges, the convergence is ultimately cubic in the sense that if {{< katex >}} \lambda_J {{< /katex >}} is an eigenvalue of {{< katex >}} A {{< /katex >}} and {{< katex >}} v^{(0)} {{< /katex >}} is sufficiently close to the eigenvector {{< katex >}} q_J {{< /katex >}}, then
>
> {{< katex display >}}
\| v^{(k+1)} - (\pm q_J) \| = O( \| v^{(k)} - (\pm q_J) \|^3 ) \tag{27.6}
{{< /katex >}}
>
> and
>
> {{< katex display >}}
\lvert \lambda^{(k+1)} - \lambda_J \rvert = O( \lvert \lambda^{(k)} - \lambda_J \rvert^3 ) \tag{27.7}
{{< /katex >}}
>
> as {{< katex >}} k \to \infty {{< /katex >}}. The {{< katex >}} \pm {{< /katex >}} signs are not necessarily the same on the two sides of (27.6).

> **Proof**
>
> The book does not prove convergence for almost all starting vectors. What it shows is that if convergence occurs, it is ultimately cubic. For simplicity, assume the eigenvalue {{< katex >}} \lambda_J {{< /katex >}} is simple.
>
> By (27.3), if {{< katex >}} \| v^{(k)} - q_J \| \le \epsilon {{< /katex >}} for sufficiently small {{< katex >}} \epsilon {{< /katex >}}, then the Rayleigh quotient gives an eigenvalue estimate {{< katex >}} \lambda^{(k)} {{< /katex >}} with {{< katex >}} \lvert \lambda^{(k)} - \lambda_J \rvert = O(\epsilon^2) {{< /katex >}}. By the argument used for Theorem 27.2, if we now take one step of inverse iteration to obtain a new {{< katex >}} v^{(k+1)} {{< /katex >}} from {{< katex >}} v^{(k)} {{< /katex >}} and {{< katex >}} \lambda^{(k)} {{< /katex >}}, then
>
> {{< katex display >}}
\| v^{(k+1)} - q_J \| = O( \lvert \lambda^{(k)} - \lambda_J \rvert \, \| v^{(k)} - q_J \| ) = O(\epsilon^3).
{{< /katex >}}
>
> Moreover, the constants implicit in the {{< katex >}} O {{< /katex >}} symbols are uniform throughout sufficiently small neighborhoods of {{< katex >}} \lambda_J {{< /katex >}} and {{< katex >}} q_J {{< /katex >}}. So the errors converge in the following pattern, where each vector error gives the eigenvalue error on its right, and the two together give the vector error on the next row:
>
> {{< katex display >}}
\begin{array}{rcl}
\| v^{(k)} - (\pm q_J) \| & & \lvert \lambda^{(k)} - \lambda_J \rvert \\[4pt]
\epsilon & \to & O(\epsilon^2) \\
\downarrow & \swarrow & \\
O(\epsilon^3) & \to & O(\epsilon^6) \\
\downarrow & \swarrow & \\
O(\epsilon^9) & \to & O(\epsilon^{18}) \\
\vdots & & \vdots
\end{array}
{{< /katex >}}
>
> The estimates (27.6)–(27.7) follow from the uniformity just mentioned.

### Example 27.1

Consider the symmetric matrix

{{< katex display >}}
A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 3 & 1 \\ 1 & 1 & 4 \end{bmatrix},
{{< /katex >}}

and let {{< katex >}} v^{(0)} = (1, 1, 1)^T / \sqrt{3} {{< /katex >}} be the initial eigenvector estimate. Rayleigh quotient iteration produces

{{< katex display >}}
\lambda^{(0)} = 5, \qquad \lambda^{(1)} = 5.2131\ldots, \qquad \lambda^{(2)} = 5.214319743184\ldots
{{< /katex >}}

The actual eigenvalue corresponding to the eigenvector closest to {{< katex >}} v^{(0)} {{< /katex >}} is {{< katex >}} \lambda = 5.214319743377 {{< /katex >}}. After only three iterations, the result is accurate to ten digits. Three more iterations would increase this to about 270 digits, if the machine precision were high enough.

## Operation Counts

Finally, the work per step of each of the three iterations.

**Full matrix.** Suppose {{< katex >}} A \in \mathbb{R}^{m \times m} {{< /katex >}} is full.

- Power iteration: each step is a matrix-vector multiplication, {{< katex >}} O(m^2) {{< /katex >}} flops.
- Inverse iteration: each step solves a linear system, which looks like {{< katex >}} O(m^3) {{< /katex >}} flops, but drops to {{< katex >}} O(m^2) {{< /katex >}} if the matrix is processed in advance by LU or QR factorization or another method. (The matrix {{< katex >}} A - \mu I {{< /katex >}} is the same at every step.)
- Rayleigh quotient iteration: the matrix to be inverted changes at each step, so beating {{< katex >}} O(m^3) {{< /katex >}} flops per step is not so straightforward.

**Tridiagonal matrix.** These figures improve greatly if {{< katex >}} A {{< /katex >}} is tridiagonal: all three iterations then require just {{< katex >}} O(m) {{< /katex >}} flops per step. For the analogous iterations with nonsymmetric matrices, we have Hessenberg instead of tridiagonal structure, and the figure is {{< katex >}} O(m^2) {{< /katex >}}.

| Iteration | Full {{< katex >}} A {{< /katex >}} | Tridiagonal {{< katex >}} A {{< /katex >}} |
| --- | --- | --- |
| Power iteration | {{< katex >}} O(m^2) {{< /katex >}} | {{< katex >}} O(m) {{< /katex >}} |
| Inverse iteration | {{< katex >}} O(m^2) {{< /katex >}} after a one-time factorization | {{< katex >}} O(m) {{< /katex >}} |
| Rayleigh quotient iteration | {{< katex >}} O(m^3) {{< /katex >}} | {{< katex >}} O(m) {{< /katex >}} |
