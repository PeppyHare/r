---
title: "Reduction to Hessenberg or Tridiagonal Form"
weight: 260
---

# Reduction to Hessenberg or Tridiagonal Form

This is Phase 1 of the two-phase scheme from Lecture 25: a full matrix is reduced to Hessenberg form by a finite sequence of unitary similarity transformations. If the matrix is hermitian, the result is tridiagonal.

## A Bad Idea

To compute the Schur factorization {{< katex >}} A = Q T Q^* {{< /katex >}} we want unitary similarity transformations that introduce zeros below the diagonal. The natural first attempt is to triangularize directly with Householder reflectors, one column at a time.

The first Householder reflector {{< katex >}} Q_1^* {{< /katex >}}, applied on the left, introduces zeros below the diagonal in the first column, and in doing so changes every row of {{< katex >}} A {{< /katex >}}. (Here and below, entries that change at a step are shown in bold.)

{{< katex display >}}
\underset{\textstyle A}{\begin{bmatrix}
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times
\end{bmatrix}}
\;\xrightarrow{\;Q_1^* \cdot\;}\;
\underset{\textstyle Q_1^* A}{\begin{bmatrix}
\boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
\mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
\mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
\mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
\mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times}
\end{bmatrix}}
{{< /katex >}}

But a similarity transformation also needs {{< katex >}} Q_1 {{< /katex >}} on the right:

{{< katex display >}}
\underset{\textstyle Q_1^* A}{\begin{bmatrix}
\times & \times & \times & \times & \times \\
 & \times & \times & \times & \times \\
 & \times & \times & \times & \times \\
 & \times & \times & \times & \times \\
 & \times & \times & \times & \times
\end{bmatrix}}
\;\xrightarrow{\;\cdot\, Q_1\;}\;
\underset{\textstyle Q_1^* A Q_1}{\begin{bmatrix}
\boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
\boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
\boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
\boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
\boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times}
\end{bmatrix}}
{{< /katex >}}

Right-multiplication replaces each column by a linear combination of all the columns, which destroys the zeros we just created. We are no better off than when we started.

In hindsight this had to fail, because of the fundamental difficulty of Lecture 25: no finite process can reveal the eigenvalues of {{< katex >}} A {{< /katex >}} exactly.

Curiously, this too-simple strategy does typically *reduce the size* of the entries below the diagonal, even though it does not make them zero. We come back to this "bad idea" with the QR algorithm.

## A Good Idea

The right strategy for Phase 1 is to be less ambitious and operate on fewer entries, so that zeros, once introduced, are never destroyed.

At the first step, we pick a Householder reflector {{< katex >}} Q_1^* {{< /katex >}} that leaves the first row unchanged. Applied on the left, it forms linear combinations of rows {{< katex >}} 2, \ldots, m {{< /katex >}} only, and introduces zeros into rows {{< katex >}} 3, \ldots, m {{< /katex >}} of the first column. Then {{< katex >}} Q_1 {{< /katex >}} applied on the right of {{< katex >}} Q_1^* A {{< /katex >}} leaves the first column unchanged. It forms linear combinations of columns {{< katex >}} 2, \ldots, m {{< /katex >}} and so does not touch the new zeros:

{{< katex display >}}
\underset{\textstyle A}{\begin{bmatrix}
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times
\end{bmatrix}}
\;\xrightarrow{\;Q_1^* \cdot\;}\;
\underset{\textstyle Q_1^* A}{\begin{bmatrix}
\times & \times & \times & \times & \times \\
\boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
\mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
\mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
\mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times}
\end{bmatrix}}
\;\xrightarrow{\;\cdot\, Q_1\;}\;
\underset{\textstyle Q_1^* A Q_1}{\begin{bmatrix}
\times & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
\times & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
 & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
 & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
 & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times}
\end{bmatrix}}
{{< /katex >}}

The same idea is repeated for the later columns. The second reflector {{< katex >}} Q_2 {{< /katex >}} leaves the first and second rows and columns unchanged:

{{< katex display >}}
\underset{\textstyle Q_1^* A Q_1}{\begin{bmatrix}
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times \\
 & \times & \times & \times & \times \\
 & \times & \times & \times & \times \\
 & \times & \times & \times & \times
\end{bmatrix}}
\;\xrightarrow{\;Q_2^* \cdot\;}\;
\underset{\textstyle Q_2^* Q_1^* A Q_1}{\begin{bmatrix}
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times \\
 & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
 & \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
 & \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times}
\end{bmatrix}}
\;\xrightarrow{\;\cdot\, Q_2\;}\;
\underset{\textstyle Q_2^* Q_1^* A Q_1 Q_2}{\begin{bmatrix}
\times & \times & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
\times & \times & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
 & \times & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
 & & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\
 & & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times}
\end{bmatrix}}
{{< /katex >}}

After {{< katex >}} m - 2 {{< /katex >}} such steps, we have a product in Hessenberg form:

{{< katex display >}}
\underbrace{Q_{m-2}^* \cdots Q_2^* Q_1^*}_{Q^*} \, A \, \underbrace{Q_1 Q_2 \cdots Q_{m-2}}_{Q} = H =
\begin{bmatrix}
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times \\
 & \times & \times & \times & \times \\
 & & \times & \times & \times \\
 & & & \times & \times
\end{bmatrix}.
{{< /katex >}}

The algorithm is below. Compare it with Algorithm 10.1 (Householder QR factorization): the reflector at step {{< katex >}} k {{< /katex >}} is built from the entries of column {{< katex >}} k {{< /katex >}} below the diagonal (rows {{< katex >}} k+1 {{< /katex >}} to {{< katex >}} m {{< /katex >}}) instead of from the diagonal down, and there is a second update for the multiplication on the right.

```pseudocode
\begin{algorithm}
\caption{Algorithm 26.1: Householder Reduction to Hessenberg Form}
\begin{algorithmic}
\For{$k = 1$ \To $m-2$}
    \State $x = A_{k+1:m,k}$
    \State $v_k = \text{sign}(x_1) \| x \|_2 e_1 + x$
    \State $v_k = v_k / \| v_k \|_2$
    \State $A_{k+1:m,k:m} = A_{k+1:m,k:m} - 2 v_k (v_k^* A_{k+1:m,k:m})$
    \State $A_{1:m,k+1:m} = A_{1:m,k+1:m} - 2 (A_{1:m,k+1:m} v_k) v_k^*$
\EndFor
\end{algorithmic}
\end{algorithm}
```

As in Algorithm 10.1, the matrix {{< katex >}} Q = \prod_{k=1}^{m-2} Q_k {{< /katex >}} is never formed explicitly. We save the reflection vectors {{< katex >}} v_k {{< /katex >}}, and use them to multiply by {{< katex >}} Q {{< /katex >}} or to reconstruct {{< katex >}} Q {{< /katex >}} later if needed (see Lecture 10).

## Operation Count

We count the work in Algorithm 26.1 with the same geometric reasoning as before. The rule of thumb is that unitary operations cost four flops for each element operated on. The work is dominated by the two updates of submatrices of {{< katex >}} A {{< /katex >}}.

**Left update.** The {{< katex >}} k {{< /katex >}}th reflector applied on the left operates on the last {{< katex >}} m - k {{< /katex >}} rows. At that point these rows already have zeros in their first {{< katex >}} k - 1 {{< /katex >}} columns, so arithmetic is needed only on the last {{< katex >}} m - k + 1 {{< /katex >}} entries of each row. Stacking these shrinking rectangles as layers gives a pyramid-like solid (both dimensions of each layer shrink as {{< katex >}} k {{< /katex >}} grows) whose volume converges to {{< katex >}} \tfrac{1}{3} m^3 {{< /katex >}} as {{< katex >}} m \to \infty {{< /katex >}}. At four flops per element, this loop costs {{< katex >}} \sim \tfrac{4}{3} m^3 {{< /katex >}} flops.

**Right update.** The {{< katex >}} k {{< /katex >}}th reflector applied on the right forms linear combinations of the last {{< katex >}} m - k {{< /katex >}} columns. This is more work than the left update because there are no zeros to skip: all {{< katex >}} m {{< /katex >}} entries of each of these columns are involved, for a total of {{< katex >}} m(m-k) {{< /katex >}} entries at step {{< katex >}} k {{< /katex >}}. The layers now have one fixed dimension {{< katex >}} m {{< /katex >}} and one shrinking dimension, giving a prism-like solid whose volume converges to {{< katex >}} \tfrac{1}{2} m^3 {{< /katex >}}. At four flops per element, this loop costs {{< katex >}} \sim 2 m^3 {{< /katex >}} flops.

Adding the two:

{{< katex display >}}
\text{Work for Hessenberg reduction:} \quad \sim \frac{10}{3} m^3 \text{ flops}. \tag{26.1}
{{< /katex >}}

## The Hermitian Case: Reduction to Tridiagonal Form

If {{< katex >}} A {{< /katex >}} is hermitian, the same algorithm reduces {{< katex >}} A {{< /katex >}} to tridiagonal form (at least in the absence of rounding errors). The reason is simple: since {{< katex >}} A {{< /katex >}} is hermitian, {{< katex >}} Q^* A Q {{< /katex >}} is also hermitian, and a hermitian Hessenberg matrix is tridiagonal.

Two separate savings are available.

**Sparsity.** Zeros now appear in the rows as well as the columns, and we can skip arithmetic on them. With this optimization, applying a reflector on the right costs the same as applying it on the left, so the cost of the right updates drops from {{< katex >}} 2m^3 {{< /katex >}} to {{< katex >}} \tfrac{4}{3} m^3 {{< /katex >}} flops. In the geometric picture we add two pyramids instead of a pyramid and a prism, for a total of {{< katex >}} \tfrac{8}{3} m^3 {{< /katex >}} flops.

**Symmetry.** That saving used only sparsity. The matrix being operated on is also hermitian at every stage of the computation, which gives another factor of two:

{{< katex display >}}
\text{Work for tridiagonal reduction:} \quad \sim \frac{4}{3} m^3 \text{ flops}. \tag{26.2}
{{< /katex >}}

The book does not give the implementation details.

## Stability

Like Householder QR factorization, Algorithm 26.1 is backward stable. Recall Theorem 16.1: for any {{< katex >}} A \in \mathbb{C}^{m \times n} {{< /katex >}}, the Householder algorithm for QR factorization computes reflection vectors that are equivalent to an implicit, exactly unitary factor {{< katex >}} \tilde{Q} {{< /katex >}} (16.2), together with an explicit upper-triangular factor {{< katex >}} \tilde{R} {{< /katex >}}, such that

{{< katex display >}}
\tilde{Q} \tilde{R} = A + \delta A, \qquad \frac{\|\delta A\|}{\|A\|} = O(\epsilon_{\text{machine}}).
{{< /katex >}}

The same kind of estimate holds here. Let {{< katex >}} \tilde{H} {{< /katex >}} be the Hessenberg matrix actually computed in floating point arithmetic, and let {{< katex >}} \tilde{Q} {{< /katex >}}, as before, be the exactly unitary matrix (16.2) corresponding to the reflection vectors {{< katex >}} \tilde{v}_k {{< /katex >}} computed in floating point arithmetic. The following can be proved (the book states it without proof).

> **Theorem 26.1**
>
> Let the Hessenberg reduction {{< katex >}} A = Q H Q^* {{< /katex >}} of a matrix {{< katex >}} A \in \mathbb{C}^{m \times m} {{< /katex >}} be computed by Algorithm 26.1 on a computer satisfying the axioms (13.5) and (13.7), and let the computed factors {{< katex >}} \tilde{Q} {{< /katex >}} and {{< katex >}} \tilde{H} {{< /katex >}} be defined as indicated above. Then we have
>
> {{< katex display >}}
\tilde{Q} \tilde{H} \tilde{Q}^* = A + \delta A, \qquad \frac{\|\delta A\|}{\|A\|} = O(\epsilon_{\text{machine}}) \tag{26.3}
{{< /katex >}}
>
> for some {{< katex >}} \delta A \in \mathbb{C}^{m \times m} {{< /katex >}}.

In words: the computed {{< katex >}} \tilde{H} {{< /katex >}} is exactly unitarily similar to a matrix close to {{< katex >}} A {{< /katex >}}, so it has exactly the eigenvalues of a slightly perturbed {{< katex >}} A {{< /katex >}}. Whether those are close to the eigenvalues of {{< katex >}} A {{< /katex >}} itself is a separate question of eigenvalue perturbation theory, which the book raises in the exercises.
