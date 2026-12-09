---
title: "Stability of Householder Triangularization"
weight: 160
---

# Stability of Householder Triangularization

Here we watch backward error analysis at work. A MATLAB experiment shows that Householder triangularization is backward stable even though the factors it produces are individually inaccurate. We then show how this backward stable factorization combines with two other backward stable steps to give a backward stable algorithm for solving \\( Ax = b \\).

## Experiment

Householder triangularization is a backward stable algorithm for computing QR factorizations. To see what that means in practice, we build a matrix whose QR factorization we already know, in IEEE double precision ({{< katex >}} \epsilon_{\text{machine}} \approx 1.11 \times 10^{-16} {{< /katex >}}):

```matlab
R = triu(randn(50));     % R: 50 x 50 upper-triangular, normal random entries
[Q,X] = qr(randn(50));   % Q: random orthogonal matrix (orthogonalize a random matrix)
A = Q*R;                 % A = QR, up to rounding errors
[Q2,R2] = qr(A);         % computed QR factorization A ~ Q2*R2 by Householder
```

Because of rounding in the product `Q*R`, the exact QR factors of the stored \\( A \\) are not precisely \\( Q \\) and \\( R \\), but they are close enough for our purposes; the results below would look essentially the same if \\( A \\) were formed in higher precision.

Now compare the computed factors {{< katex >}} Q_2, R_2 {{< /katex >}} with the known ones:

```matlab
norm(Q2-Q)               % ans = 0.00889
norm(R2-R)/norm(R)       % ans = 0.00071
```

These errors are enormous. We computed with sixteen digits and got factors correct to only two or three: individual rounding errors have been amplified by a factor of order {{< katex >}} 10^{13} {{< /katex >}}. (The computed {{< katex >}} Q_2 {{< /katex >}} is close enough to \\( Q \\) that sign differences in the columns are not the cause. If a repeat of the experiment gives wildly different numbers, the columns of \\( Q \\) and rows of \\( R \\) may need to be multiplied by appropriate factors \\( \pm 1 \\).)

So about twelve digits seem to be lost. But look at the product of these two inaccurate matrices:

```matlab
norm(A-Q2*R2)/norm(A)    % ans = 1.432e-15
```

The product {{< katex >}} Q_2 R_2 {{< /katex >}} is accurate to a full fifteen digits. The errors in {{< katex >}} Q_2 {{< /katex >}} and {{< katex >}} R_2 {{< /katex >}} must be "diabolically correlated" (Wilkinson's phrase): to one part in {{< katex >}} 10^{12} {{< /katex >}}, they cancel in the product.

To see how special this is, build another pair {{< katex >}} Q_3, R_3 {{< /katex >}} that approximates \\( Q \\) and \\( R \\) at least as well as {{< katex >}} Q_2, R_2 {{< /katex >}} do, but with random errors:

```matlab
Q3 = Q+1e-4*randn(50);   % random perturbation of Q, closer to Q than Q2 is
R3 = R+1e-4*randn(50);   % random perturbation of R, closer to R than R2 is
norm(A-Q3*R3)/norm(A)    % ans = 0.00088
```

This time the product has a huge error. {{< katex >}} Q_2 {{< /katex >}} is no better than {{< katex >}} Q_3 {{< /katex >}} and {{< katex >}} R_2 {{< /katex >}} is no better than {{< katex >}} R_3 {{< /katex >}}, yet {{< katex >}} Q_2 R_2 {{< /katex >}} is twelve orders of magnitude better than {{< katex >}} Q_3 R_3 {{< /katex >}}. (We did not bother making {{< katex >}} R_3 {{< /katex >}} upper-triangular or {{< katex >}} Q_3 {{< /katex >}} orthogonal; doing so would change little.)

How to read this:

- The errors in {{< katex >}} Q_2 {{< /katex >}} and {{< katex >}} R_2 {{< /katex >}} are *forward errors*. A large forward error can come from an ill-conditioned problem or from an unstable algorithm (Theorem 15.1). Here it is the former: as a rule, the sequence of column spaces of a random triangular matrix is exceedingly ill-conditioned as a function of the matrix entries.
- The error in {{< katex >}} Q_2 R_2 {{< /katex >}} is the *backward error* or *residual*. Its smallness suggests that Householder triangularization is backward stable.

## Theorem

Householder triangularization is in fact backward stable for all matrices \\( A \\) and all computers satisfying the floating point axioms (13.5) and (13.7). As with most stability results in the book, we state this without proof.

The result has the form

{{< katex display >}}
\tilde{Q} \tilde{R} = A + \delta A, \tag{16.1}
{{< /katex >}}

with \\( \delta A \\) small: the computed \\( Q \\) times the computed \\( R \\) equals a slightly perturbed \\( A \\). The meaning of the two symbols needs some care.

- {{< katex >}} \tilde{R} {{< /katex >}} is what we expect: the upper-triangular matrix actually produced by Householder triangularization in floating point arithmetic.
- {{< katex >}} \tilde{Q} {{< /katex >}} is a certain *exactly unitary* matrix. Recall that {{< katex >}} Q = Q_1 Q_2 \cdots Q_n {{< /katex >}} (10.7), where {{< katex >}} Q_k {{< /katex >}} is the Householder reflector defined by the vector {{< katex >}} v_k {{< /katex >}} (10.4) found at step \\( k \\) of Algorithm 10.1. In floating point we get vectors {{< katex >}} \tilde{v}_k {{< /katex >}} instead. Let {{< katex >}} \tilde{Q}_k {{< /katex >}} be the exactly unitary reflector defined mathematically (not on the computer) by the floating point vector {{< katex >}} \tilde{v}_k {{< /katex >}}, and set

{{< katex display >}}
\tilde{Q} = \tilde{Q}_1 \tilde{Q}_2 \cdots \tilde{Q}_n. \tag{16.2}
{{< /katex >}}

This exactly unitary {{< katex >}} \tilde{Q} {{< /katex >}} plays the role of the "computed \\( Q \\)." The definition is the natural one: in applications \\( Q \\) is usually never formed explicitly (Lecture 10), so a more literal notion of "computed \\( Q \\)" would not be useful. What the computer actually holds are the vectors {{< katex >}} \tilde{v}_k {{< /katex >}}, and those are what enter (16.2).

> **Theorem 16.1**
>
> Let the QR factorization \\( A = QR \\) of a matrix {{< katex >}} A \in \mathbb{C}^{m \times n} {{< /katex >}} be computed by Householder triangularization (Algorithm 10.1) on a computer satisfying the axioms (13.5) and (13.7), and let the computed factors {{< katex >}} \tilde{Q} {{< /katex >}} and {{< katex >}} \tilde{R} {{< /katex >}} be defined as indicated above. Then we have
>
> {{< katex display >}}
\tilde{Q} \tilde{R} = A + \delta A, \qquad \frac{\|\delta A\|}{\|A\|} = O(\epsilon_{\text{machine}}) \tag{16.3}
{{< /katex >}}
>
> for some {{< katex >}} \delta A \in \mathbb{C}^{m \times n} {{< /katex >}}.

The {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}} has the precise meaning from Lecture 14: the bound holds as {{< katex >}} \epsilon_{\text{machine}} \to 0 {{< /katex >}}, uniformly over all matrices \\( A \\) of any fixed dimensions \\( m \\) and \\( n \\), but not uniformly with respect to \\( m \\) and \\( n \\). Since all norms on a finite-dimensional space are equivalent, the norm need not be specified (Theorem 14.1).

## Analyzing an Algorithm to Solve Ax = b

Householder triangularization is backward stable but not always accurate in the forward sense, and the same is true of most matrix factorizations in numerical linear algebra. But a QR factorization is rarely the goal; it is a step toward solving a linear system, a least squares problem, or an eigenvalue problem. Is backward stability of the factorization enough to make it a good building block? Is accuracy of the product \\( QR \\) sufficient, or do we need \\( Q \\) and \\( R \\) to be accurate individually?

Accuracy of \\( QR \\) is enough for most purposes, and the argument is surprisingly simple. Our example is the solution of a nonsingular \\( m \times m \\) system \\( Ax = b \\) by Householder triangularization, the idea from the end of Lecture 7, now stated in full.

```pseudocode
\begin{algorithm}
\caption{Algorithm 16.1: Solving $Ax = b$ by QR Factorization}
\begin{algorithmic}
\State $QR = A$ \Comment{Factor $A$ into $QR$ by Algorithm 10.1, with $Q$ represented as the product of reflectors}
\State $y = Q^* b$ \Comment{Construct $Q^* b$ by Algorithm 10.2}
\State $x = R^{-1} y$ \Comment{Solve the triangular system $Rx = y$ by back substitution (Algorithm 17.1)}
\end{algorithmic}
\end{algorithm}
```

This algorithm is backward stable, and proving it is straightforward once we know that each of the three steps is backward stable. We state the three results without proof and then combine them.

**Step 1: QR factorization.** This produces {{< katex >}} \tilde{Q} {{< /katex >}} and {{< katex >}} \tilde{R} {{< /katex >}}, and its backward stability is exactly (16.3).

**Step 2: computing {{< katex >}} \tilde{Q}^* b {{< /katex >}} by Algorithm 10.2.** We write {{< katex >}} \tilde{Q}^* b {{< /katex >}} and not {{< katex >}} Q^* b {{< /katex >}}: by this point the first step is finished and the matrix it produced is {{< katex >}} \tilde{Q} {{< /katex >}}, not \\( Q \\). Rounding errors occur here too, so the result is not exactly {{< katex >}} \tilde{Q}^* b {{< /katex >}} but some vector {{< katex >}} \tilde{y} {{< /katex >}}. It can be shown that

{{< katex display >}}
(\tilde{Q} + \delta Q) \tilde{y} = b, \qquad \|\delta Q\| = O(\epsilon_{\text{machine}}). \tag{16.4}
{{< /katex >}}

Like (16.3), the equality is exact. Applying the Householder reflectors in floating point is exactly equivalent to multiplying \\( b \\) by a slightly perturbed matrix, {{< katex >}} (\tilde{Q} + \delta Q)^{-1} {{< /katex >}}.

**Step 3: back substitution to compute {{< katex >}} \tilde{R}^{-1} \tilde{y} {{< /katex >}}.** Again, what is available at this stage is {{< katex >}} \tilde{R} {{< /katex >}} and {{< katex >}} \tilde{y} {{< /katex >}}; \\( R \\) and \\( y \\) play no part. New rounding errors appear, but the step is backward stable:

{{< katex display >}}
(\tilde{R} + \delta R) \tilde{x} = \tilde{y}, \qquad \frac{\|\delta R\|}{\|\tilde{R}\|} = O(\epsilon_{\text{machine}}). \tag{16.5}
{{< /katex >}}

The equality on the left is exact: the floating point result {{< katex >}} \tilde{x} {{< /katex >}} is the exact solution of a slight perturbation of the system {{< katex >}} \tilde{R} x = \tilde{y} {{< /katex >}}. Lecture 17 derives (16.5) in full detail (Theorem 17.1).

Taking (16.3)-(16.5) as given, we get the following result, which is typical of the backward stability theorems that can be proved for many algorithms of numerical linear algebra.

> **Theorem 16.2**
>
> Algorithm 16.1 is backward stable, satisfying
>
> {{< katex display >}}
(A + \Delta A) \tilde{x} = b, \qquad \frac{\|\Delta A\|}{\|A\|} = O(\epsilon_{\text{machine}}) \tag{16.6}
{{< /katex >}}
>
> for some {{< katex >}} \Delta A \in \mathbb{C}^{m \times m} {{< /katex >}}.

> **Proof**
>
> Composing (16.4) and (16.5),
>
> {{< katex display >}}
b = (\tilde{Q} + \delta Q)(\tilde{R} + \delta R) \tilde{x} = \left[ \tilde{Q} \tilde{R} + (\delta Q) \tilde{R} + \tilde{Q} (\delta R) + (\delta Q)(\delta R) \right] \tilde{x}.
{{< /katex >}}
>
> Therefore, by (16.3),
>
> {{< katex display >}}
b = \left[ A + \delta A + (\delta Q) \tilde{R} + \tilde{Q} (\delta R) + (\delta Q)(\delta R) \right] \tilde{x}.
{{< /katex >}}
>
> This has the form {{< katex >}} b = (A + \Delta A) \tilde{x} {{< /katex >}}, where \\( \Delta A \\) is a sum of four terms. We must show each term is small relative to \\( A \\).
>
> Since {{< katex >}} \tilde{Q} \tilde{R} = A + \delta A {{< /katex >}} and {{< katex >}} \tilde{Q} {{< /katex >}} is unitary,
>
> {{< katex display >}}
\frac{\|\tilde{R}\|}{\|A\|} \le \|\tilde{Q}^*\| \frac{\|A + \delta A\|}{\|A\|} = O(1)
{{< /katex >}}
>
> as {{< katex >}} \epsilon_{\text{machine}} \to 0 {{< /katex >}}, by (16.3). (It is {{< katex >}} 1 + O(\epsilon_{\text{machine}}) {{< /katex >}} in the 2-norm, but we have assumed nothing about the norm.) This gives
>
> {{< katex display >}}
\frac{\|(\delta Q) \tilde{R}\|}{\|A\|} \le \|\delta Q\| \frac{\|\tilde{R}\|}{\|A\|} = O(\epsilon_{\text{machine}})
{{< /katex >}}
>
> by (16.4). Similarly,
>
> {{< katex display >}}
\frac{\|\tilde{Q} (\delta R)\|}{\|A\|} \le \|\tilde{Q}\| \frac{\|\delta R\|}{\|\tilde{R}\|} \frac{\|\tilde{R}\|}{\|A\|} = O(\epsilon_{\text{machine}})
{{< /katex >}}
>
> by (16.5). Finally,
>
> {{< katex display >}}
\frac{\|(\delta Q)(\delta R)\|}{\|A\|} \le \|\delta Q\| \frac{\|\delta R\|}{\|A\|} = O(\epsilon_{\text{machine}}^2).
{{< /katex >}}
>
> The total perturbation \\( \Delta A \\) thus satisfies
>
> {{< katex display >}}
\frac{\|\Delta A\|}{\|A\|} \le \frac{\|\delta A\|}{\|A\|} + \frac{\|(\delta Q) \tilde{R}\|}{\|A\|} + \frac{\|\tilde{Q} (\delta R)\|}{\|A\|} + \frac{\|(\delta Q)(\delta R)\|}{\|A\|} = O(\epsilon_{\text{machine}}),
{{< /katex >}}
>
> as claimed.

The pattern of the proof is worth remembering: each stage contributes an exact equation with a perturbed operator, the equations are multiplied together, and the cross terms are bounded one at a time, with the product of two perturbations dropping to second order.

Combining Theorem 12.2 (the condition number of solving \\( Ax = b \\) with respect to perturbations of \\( A \\) is \\( \kappa(A) \\)), Theorem 15.1 (a backward stable algorithm has relative error of order condition number times {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}}), and Theorem 16.2 gives the accuracy of the computed solution.

> **Theorem 16.3**
>
> The solution {{< katex >}} \tilde{x} {{< /katex >}} computed by Algorithm 16.1 satisfies
>
> {{< katex display >}}
\frac{\|\tilde{x} - x\|}{\|x\|} = O(\kappa(A) \epsilon_{\text{machine}}). \tag{16.7}
{{< /katex >}}
