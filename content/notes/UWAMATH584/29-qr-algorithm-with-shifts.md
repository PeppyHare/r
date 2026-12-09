---
title: "QR Algorithm with Shifts"
weight: 290
---

# QR Algorithm with Shifts

What makes the QR iteration fast is the shift {{< katex >}} A \to A - \mu I {{< /katex >}} at each step. The shifted algorithm turns out to contain Rayleigh quotient iteration implicitly, and that is where its cubic convergence comes from.

## Connection with Inverse Iteration

We continue to assume {{< katex >}} A \in \mathbb{R}^{m \times m} {{< /katex >}} is real and symmetric, with real eigenvalues {{< katex >}} \{\lambda_j\} {{< /katex >}} and orthonormal eigenvectors {{< katex >}} \{q_j\} {{< /katex >}}.

Lecture 28 showed that the pure QR algorithm (Algorithm 28.1) is equivalent to simultaneous iteration applied to the identity; in particular, the first column of the result evolves by power iteration applied to {{< katex >}} e_1 {{< /katex >}}. There is a dual statement: Algorithm 28.1 is also equivalent to *simultaneous inverse iteration* applied to a "flipped" identity matrix \\( P \\), and in particular the \\( m \\)th column of the result evolves by inverse iteration applied to {{< katex >}} e_m {{< /katex >}}.

To see this, let {{< katex >}} Q^{(k)} {{< /katex >}} be the orthogonal factor at step \\( k \\) of the QR algorithm. The accumulated product (28.14),

{{< katex display >}}
\underline{Q}^{(k)} = \prod_{j=1}^{k} Q^{(j)} = \left[ \begin{array}{c|c|c|c} & & & \\ q_1^{(k)} & q_2^{(k)} & \cdots & q_m^{(k)} \\ & & & \end{array} \right],
{{< /katex >}}

is the same orthogonal matrix that appears at step \\( k \\) (28.9) of simultaneous iteration. Equivalently, {{< katex >}} \underline{Q}^{(k)} {{< /katex >}} is the orthogonal factor in the QR factorization (28.16),

{{< katex display >}}
A^k = \underline{Q}^{(k)} \underline{R}^{(k)} .
{{< /katex >}}

Now invert this formula:

{{< katex display >}}
A^{-k} = (\underline{R}^{(k)})^{-1} \underline{Q}^{(k)T} = \underline{Q}^{(k)} (\underline{R}^{(k)})^{-T} ; \tag{29.1}
{{< /katex >}}

the second equality holds because {{< katex >}} A^{-1} {{< /katex >}} is symmetric (take the transpose). Let \\( P \\) be the \\( m \times m \\) permutation matrix that reverses row or column order:

{{< katex display >}}
P = \begin{bmatrix} & & & 1 \\ & & 1 & \\ & \cdots & & \\ 1 & & & \end{bmatrix} .
{{< /katex >}}

Since {{< katex >}} P^2 = I {{< /katex >}}, (29.1) can be rewritten as

{{< katex display >}}
A^{-k} P = [\underline{Q}^{(k)} P] [P (\underline{R}^{(k)})^{-T} P] . \tag{29.2}
{{< /katex >}}

The first factor, {{< katex >}} \underline{Q}^{(k)} P {{< /katex >}}, is orthogonal. The second, {{< katex >}} P (\underline{R}^{(k)})^{-T} P {{< /katex >}}, is upper-triangular: {{< katex >}} (\underline{R}^{(k)})^{-T} {{< /katex >}} is lower-triangular, and flipping it top-to-bottom and then left-to-right makes it upper-triangular. So (29.2) is a QR factorization of {{< katex >}} A^{-k} P {{< /katex >}}. We are effectively doing simultaneous iteration on {{< katex >}} A^{-1} {{< /katex >}} with initial matrix \\( P \\), i.e. simultaneous inverse iteration on \\( A \\). In particular, the first column of {{< katex >}} \underline{Q}^{(k)} P {{< /katex >}}, which is the *last* column of {{< katex >}} \underline{Q}^{(k)} {{< /katex >}}, is the result of applying \\( k \\) steps of inverse iteration to {{< katex >}} e_m {{< /katex >}}.

## Connection with Shifted Inverse Iteration

So the QR algorithm is simultaneous iteration and simultaneous inverse iteration at once. But as we saw in Lecture 27, the two are very different in one respect: inverse iteration can be accelerated arbitrarily by shifts. The better the estimate {{< katex >}} \mu \approx \lambda_J {{< /katex >}}, the more a step of inverse iteration with {{< katex >}} A - \mu I {{< /katex >}} accomplishes. Algorithm 28.2 showed how shifts enter a step of the QR algorithm. Doing so corresponds exactly to shifts in the associated simultaneous iteration and inverse iteration processes, with the same benefit.

Let {{< katex >}} \mu^{(k)} {{< /katex >}} be the eigenvalue estimate chosen at step \\( k \\). From Algorithm 28.2, steps \\( k - 1 \\) and \\( k \\) of the shifted QR algorithm are related by

{{< katex display >}}
\begin{aligned}
A^{(k-1)} - \mu^{(k)} I &= Q^{(k)} R^{(k)}, \\
A^{(k)} &= R^{(k)} Q^{(k)} + \mu^{(k)} I .
\end{aligned}
{{< /katex >}}

This implies

{{< katex display >}}
A^{(k)} = (Q^{(k)})^T A^{(k-1)} Q^{(k)}, \tag{29.3}
{{< /katex >}}

and by induction,

{{< katex display >}}
A^{(k)} = (\underline{Q}^{(k)})^T A \underline{Q}^{(k)},
{{< /katex >}}

which is unchanged from (28.17). However, (28.16) no longer holds. In its place we have the factorization

{{< katex display >}}
(A - \mu^{(k)} I)(A - \mu^{(k-1)} I) \cdots (A - \mu^{(1)} I) = \underline{Q}^{(k)} \underline{R}^{(k)}, \tag{29.4}
{{< /katex >}}

a shifted variant of simultaneous iteration (the proof is omitted). In words, {{< katex >}} \underline{Q}^{(k)} = \prod_{j=1}^{k} Q^{(j)} {{< /katex >}} is an orthogonalization of {{< katex >}} \prod_{j=k}^{1} (A - \mu^{(j)} I) {{< /katex >}}. Its first column is the result of shifted power iteration applied to {{< katex >}} e_1 {{< /katex >}} with the shifts {{< katex >}} \mu^{(j)} {{< /katex >}}, and its last column is the result of \\( k \\) steps of shifted *inverse* iteration applied to {{< katex >}} e_m {{< /katex >}} with the same shifts. If the shifts are good eigenvalue estimates, this last column converges quickly to an eigenvector.

## Connection with Rayleigh Quotient Iteration

The shifted QR algorithm contains shifted inverse iteration. What remains is to choose the shifts so that the last column of {{< katex >}} \underline{Q}^{(k)} {{< /katex >}} converges fast.

The natural choice is the Rayleigh quotient of that last column, which estimates the eigenvalue belonging to the eigenvector it approximates:

{{< katex display >}}
\mu^{(k)} = \frac{(q_m^{(k)})^T A \, q_m^{(k)}}{(q_m^{(k)})^T q_m^{(k)}} = (q_m^{(k)})^T A \, q_m^{(k)} . \tag{29.5}
{{< /katex >}}

With this shift at every step, the estimates {{< katex >}} \mu^{(k)} {{< /katex >}} and {{< katex >}} q_m^{(k)} {{< /katex >}} are identical to those computed by Rayleigh quotient iteration started from {{< katex >}} e_m {{< /katex >}}. Therefore the QR algorithm converges cubically, in the sense that {{< katex >}} q_m^{(k)} {{< /katex >}} converges cubically to an eigenvector.

Moreover, the Rayleigh quotient {{< katex >}} r(q_m^{(k)}) {{< /katex >}} costs nothing to compute: it is the \\( m, m \\) entry of {{< katex >}} A^{(k)} {{< /katex >}}. Starting from the projection formula {{< katex >}} A^{(k)} = (\underline{Q}^{(k)})^T A \underline{Q}^{(k)} {{< /katex >}} that follows (29.3),

{{< katex display >}}
A^{(k)}_{mm} = e_m^T A^{(k)} e_m = e_m^T \underline{Q}^{(k)T} A \underline{Q}^{(k)} e_m = q_m^{(k)T} A q_m^{(k)} . \tag{29.6}
{{< /katex >}}

So (29.5) is the same as setting {{< katex >}} \mu^{(k)} = A^{(k)}_{mm} {{< /katex >}}. This is the *Rayleigh quotient shift*.

## Wilkinson Shift

The Rayleigh quotient shift gives cubic convergence generically, but convergence is not guaranteed for every initial condition. A simple example:

{{< katex display >}}
A = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} . \tag{29.7}
{{< /katex >}}

The unshifted QR algorithm does not converge at all:

{{< katex display >}}
\begin{aligned}
A &= Q^{(1)} R^{(1)} = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}, \\
A^{(1)} &= R^{(1)} Q^{(1)} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} = A .
\end{aligned}
{{< /katex >}}

The Rayleigh quotient shift {{< katex >}} \mu = A_{mm} {{< /katex >}} does not help, because {{< katex >}} A_{mm} = 0 {{< /katex >}}. So in the worst case the QR algorithm with the Rayleigh quotient shift can fail.

The trouble is the symmetry of the eigenvalues. They are \\( +1 \\) and \\( -1 \\), so the estimate \\( 0 \\) is pulled equally toward each and does not improve. We need an estimate that breaks the symmetry. Let \\( B \\) be the lower-rightmost \\( 2 \times 2 \\) submatrix of {{< katex >}} A^{(k)} {{< /katex >}}:

{{< katex display >}}
B = \begin{bmatrix} a_{m-1} & b_{m-1} \\ b_{m-1} & a_m \end{bmatrix} .
{{< /katex >}}

The *Wilkinson shift* is the eigenvalue of \\( B \\) closer to {{< katex >}} a_m {{< /katex >}}; in case of a tie, either eigenvalue of \\( B \\) is chosen arbitrarily. A numerically stable formula for it is

{{< katex display >}}
\mu = a_m - \operatorname{sign}(\delta) \, b_{m-1}^2 \Big/ \left( |\delta| + \sqrt{\delta^2 + b_{m-1}^2} \right), \tag{29.8}
{{< /katex >}}

where {{< katex >}} \delta = (a_{m-1} - a_m)/2 {{< /katex >}}. If {{< katex >}} \delta = 0 {{< /katex >}}, {{< katex >}} \operatorname{sign}(\delta) {{< /katex >}} can be set arbitrarily to \\( 1 \\) or \\( -1 \\).

Like the Rayleigh quotient shift, the Wilkinson shift gives cubic convergence in the generic case. In addition it can be shown to give at least quadratic convergence in the worst case. In particular, the QR algorithm with the Wilkinson shift always converges (in exact arithmetic).

For the example (29.7), the Wilkinson shift is either \\( +1 \\) or \\( -1 \\). The symmetry is broken and convergence takes place in one step.

## Stability and Accuracy

That is the whole mechanism of the QR algorithm, though practical details such as conditions for deflation and "implicit" shifting strategies have been left out. It remains to address stability and accuracy.

Because it is built from orthogonal matrices, the QR algorithm is backward stable. To state this, let {{< katex >}} \tilde{\Lambda} {{< /katex >}} be the diagonalization of \\( A \\) as computed in floating point arithmetic, and let {{< katex >}} \tilde{Q} {{< /katex >}} be the exactly orthogonal matrix associated with the product of all the numerically computed Householder reflections (or Givens rotations) used along the way.

> **Theorem 29.1**
>
> Let a real, symmetric, tridiagonal matrix {{< katex >}} A \in \mathbb{R}^{m \times m} {{< /katex >}} be diagonalized by the QR algorithm (Algorithm 28.2) on a computer satisfying (13.5) and (13.7), and let {{< katex >}} \tilde{\Lambda} {{< /katex >}} and {{< katex >}} \tilde{Q} {{< /katex >}} be defined as indicated above. Then we have
>
> {{< katex display >}} \tilde{Q} \tilde{\Lambda} \tilde{Q}^* = A + \delta A, \qquad \frac{\| \delta A \|}{\| A \|} = O(\epsilon_{\text{machine}}) \tag{29.9} {{< /katex >}}
>
> for some {{< katex >}} \delta A \in \mathbb{C}^{m \times m} {{< /katex >}}.

The book states this without proof. Like most algorithms in the book, the QR algorithm produces the exact solution of a slightly perturbed problem. Combining Theorems 26.1 and 29.1, tridiagonal reduction followed by the QR algorithm is a backward stable algorithm for computing eigenvalues of matrices.

For accuracy, combine this with the perturbation result (26.4) for eigenvalues of real symmetric matrices (a special case of normal matrices), which says eigenvalues move by no more than the norm of the perturbation. The computed eigenvalues {{< katex >}} \tilde{\lambda}_j {{< /katex >}} satisfy

{{< katex display >}}
\frac{|\tilde{\lambda}_j - \lambda_j|}{\| A \|} = O(\epsilon_{\text{machine}}) . \tag{29.10}
{{< /katex >}}

Note the error is relative to {{< katex >}} \| A \| {{< /katex >}}, not to {{< katex >}} |\lambda_j| {{< /katex >}}. This is a good result for an algorithm that requires only {{< katex >}} \sim \frac{4}{3} m^3 {{< /katex >}} flops, two-thirds the cost of multiplying a pair of \\( m \times m \\) matrices.
