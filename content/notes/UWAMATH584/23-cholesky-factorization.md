---
title: "Cholesky Factorization"
weight: 230
---

# Cholesky Factorization

Hermitian positive definite matrices can be decomposed into triangular factors twice as fast as general matrices. The standard algorithm, Cholesky factorization, is a variant of Gaussian elimination that works on the left and the right of the matrix at once, which preserves and exploits the symmetry.

## Hermitian Positive Definite Matrices

A real matrix {{< katex >}} A \in \mathbb{R}^{m \times m} {{< /katex >}} is **symmetric** if its entries below the diagonal match those above: {{< katex >}} a_{ij} = a_{ji} {{< /katex >}} for all \\( i, j \\), i.e. {{< katex >}} A = A^T {{< /katex >}}. Such a matrix satisfies {{< katex >}} x^T A y = y^T A x {{< /katex >}} for all vectors {{< katex >}} x, y \in \mathbb{R}^m {{< /katex >}}.

For a complex matrix {{< katex >}} A \in \mathbb{C}^{m \times m} {{< /katex >}} the analogous property is that \\( A \\) is **hermitian**: the entries below the diagonal are the complex conjugates of those above, {{< katex >}} a_{ij} = \overline{a_{ji}} {{< /katex >}}, i.e. {{< katex >}} A = A^* {{< /katex >}} (see Lecture 2). In particular the diagonal entries of a hermitian matrix are real.

A hermitian matrix satisfies {{< katex >}} x^* A y = \overline{y^* A x} {{< /katex >}} for all {{< katex >}} x, y \in \mathbb{C}^m {{< /katex >}}. Taking \\( y = x \\), this means {{< katex >}} x^* A x {{< /katex >}} is real for every {{< katex >}} x \in \mathbb{C}^m {{< /katex >}}. If in addition {{< katex >}} x^* A x > 0 {{< /katex >}} for all \\( x \ne 0 \\), then \\( A \\) is **hermitian positive definite** (or just *positive definite*). Many matrices from physical systems are hermitian positive definite because of fundamental physical laws.

Some basic properties:

**Congruence preserves positive definiteness.** If \\( A \\) is \\( m \times m \\) hermitian positive definite and \\( X \\) is \\( m \times n \\) of full rank with \\( m \ge n \\), then {{< katex >}} X^* A X {{< /katex >}} is also hermitian positive definite. It is hermitian because {{< katex >}} (X^* A X)^* = X^* A^* X = X^* A X {{< /katex >}}. It is positive definite because for any \\( x \ne 0 \\) we have \\( Xx \ne 0 \\) (full rank), and so {{< katex >}} x^* (X^* A X) x = (Xx)^* A (Xx) > 0 {{< /katex >}}.

**Principal submatrices are positive definite.** Choosing \\( X \\) to be an \\( m \times n \\) matrix with a single 1 in each column and zeros elsewhere, any \\( n \times n \\) principal submatrix of \\( A \\) can be written as {{< katex >}} X^* A X {{< /katex >}}. So every principal submatrix of \\( A \\) is positive definite. In particular, every diagonal entry of \\( A \\) is a positive real number.

**Eigenvalues are positive.** If {{< katex >}} Ax = \lambda x {{< /katex >}} for \\( x \ne 0 \\), then {{< katex >}} x^* A x = \lambda x^* x > 0 {{< /katex >}}, so \\( \lambda > 0 \\). Conversely, it can be shown that a hermitian matrix whose eigenvalues are all positive is positive definite.

**Eigenvectors for distinct eigenvalues are orthogonal.** This holds for any hermitian matrix (hermitian matrices are *normal*, as discussed in Lecture 24). Suppose {{< katex >}} A x_1 = \lambda_1 x_1 {{< /katex >}} and {{< katex >}} A x_2 = \lambda_2 x_2 {{< /katex >}} with {{< katex >}} \lambda_1 \ne \lambda_2 {{< /katex >}}. Then, using that the eigenvalues are real,

{{< katex display >}}
\lambda_2 x_1^* x_2 = x_1^* A x_2 = \overline{x_2^* A x_1} = \overline{\lambda_1 x_2^* x_1} = \lambda_1 x_1^* x_2,
{{< /katex >}}

so {{< katex >}} (\lambda_1 - \lambda_2) x_1^* x_2 = 0 {{< /katex >}}, and since {{< katex >}} \lambda_1 \ne \lambda_2 {{< /katex >}} we get {{< katex >}} x_1^* x_2 = 0 {{< /katex >}}.

## Symmetric Gaussian Elimination

Now to the problem of decomposing a hermitian positive definite matrix into triangular factors. Start with a single step of Gaussian elimination applied to a hermitian matrix \\( A \\) with a 1 in the upper-left position:

{{< katex display >}}
A = \begin{bmatrix} 1 & w^* \\ w & K \end{bmatrix}
= \begin{bmatrix} 1 & 0 \\ w & I \end{bmatrix}
\begin{bmatrix} 1 & w^* \\ 0 & K - w w^* \end{bmatrix}.
{{< /katex >}}

As in Lecture 20, an elementary lower-triangular operation on the left has subtracted multiples of the first row from the later rows, putting zeros in the first column.

Ordinary Gaussian elimination would now move on to the second column. To keep the symmetry, Cholesky factorization first introduces zeros in the first *row* to match the zeros just created in the first column. This is done by an upper-triangular operation on the right that subtracts multiples of the first column from the later ones:

{{< katex display >}}
\begin{bmatrix} 1 & w^* \\ 0 & K - w w^* \end{bmatrix}
= \begin{bmatrix} 1 & 0 \\ 0 & K - w w^* \end{bmatrix}
\begin{bmatrix} 1 & w^* \\ 0 & I \end{bmatrix}.
{{< /katex >}}

This upper-triangular operation is exactly the adjoint of the lower-triangular one used on the left. Combining the two, \\( A \\) has been factored into three terms:

{{< katex display >}}
A = \begin{bmatrix} 1 & w^* \\ w & K \end{bmatrix}
= \begin{bmatrix} 1 & 0 \\ w & I \end{bmatrix}
\begin{bmatrix} 1 & 0 \\ 0 & K - w w^* \end{bmatrix}
\begin{bmatrix} 1 & w^* \\ 0 & I \end{bmatrix}. \tag{23.1}
{{< /katex >}}

The idea of Cholesky factorization is to keep going like this, zeroing one column and one row of \\( A \\) symmetrically at a time until it is reduced to the identity.

## Cholesky Factorization

For the symmetric reduction to work in general we need a version of (23.1) that handles any {{< katex >}} a_{11} > 0 {{< /katex >}}, not just {{< katex >}} a_{11} = 1 {{< /katex >}}. This is done by scaling some entries of the triangular factor by {{< katex >}} \sqrt{a_{11}} {{< /katex >}}. Let {{< katex >}} \alpha = \sqrt{a_{11}} {{< /katex >}}. Then

{{< katex display >}}
\begin{aligned}
A &= \begin{bmatrix} a_{11} & w^* \\ w & K \end{bmatrix} \\[1ex]
&= \begin{bmatrix} \alpha & 0 \\ w/\alpha & I \end{bmatrix}
\begin{bmatrix} 1 & 0 \\ 0 & K - w w^* / a_{11} \end{bmatrix}
\begin{bmatrix} \alpha & w^*/\alpha \\ 0 & I \end{bmatrix}
= R_1^* A_1 R_1.
\end{aligned}
{{< /katex >}}

This is the basic step, applied over and over. If the upper-left entry of the submatrix {{< katex >}} K - w w^*/a_{11} {{< /katex >}} is positive, the same formula factors it, giving {{< katex >}} A_1 = R_2^* A_2 R_2 {{< /katex >}} and hence {{< katex >}} A = R_1^* R_2^* A_2 R_2 R_1 {{< /katex >}}. Continuing to the bottom-right corner, we end up with

{{< katex display >}}
A = \underbrace{R_1^* R_2^* \cdots R_m^*}_{R^*} \; \underbrace{R_m \cdots R_2 R_1}_{R}. \tag{23.2}
{{< /katex >}}

This has the form

{{< katex display >}}
A = R^* R, \qquad r_{jj} > 0, \tag{23.3}
{{< /katex >}}

where \\( R \\) is upper-triangular. A reduction of this kind of a hermitian positive definite matrix is a **Cholesky factorization**.

One point is still open: how do we know the upper-left entry of {{< katex >}} K - w w^*/a_{11} {{< /katex >}} is positive? Because {{< katex >}} K - w w^*/a_{11} {{< /katex >}} is positive definite: it is the {{< katex >}} (m-1) \times (m-1) {{< /katex >}} lower-right principal submatrix of {{< katex >}} A_1 = R_1^{-*} A R_1^{-1} {{< /katex >}}, which is positive definite by the congruence property above, and principal submatrices of positive definite matrices are positive definite with positive diagonal entries. By induction, every submatrix {{< katex >}} A_j {{< /katex >}} that appears during the factorization is positive definite, so the process cannot break down.

> **Theorem 23.1**
>
> Every hermitian positive definite matrix {{< katex >}} A \in \mathbb{C}^{m \times m} {{< /katex >}} has a unique Cholesky factorization (23.3).

> **Proof**
>
> Existence is the argument just given: the algorithm cannot break down, so it produces a factorization. The algorithm also gives uniqueness. At each step (23.2), the value {{< katex >}} \alpha = \sqrt{a_{11}} {{< /katex >}} is forced by the form of the {{< katex >}} R^* R {{< /katex >}} factorization (the diagonal entry must be positive and its square must equal {{< katex >}} a_{11} {{< /katex >}}), and once \\( \alpha \\) is fixed, the first row of {{< katex >}} R_1^* {{< /katex >}} is determined as well. Since the corresponding quantities are determined at every step of the reduction, the whole factorization is unique.

## The Algorithm

In an implementation, only half of the matrix being operated on needs to be represented explicitly, which lets us skip half of the arithmetic. One of many possible formulations is given below. The input \\( A \\) represents the superdiagonal half (the upper triangle, diagonal included) of the \\( m \times m \\) hermitian positive definite matrix to be factored. (Practical software may use a compressed storage scheme so that half of a square array is not wasted.) The output \\( R \\) is the upper-triangular factor with {{< katex >}} A = R^* R {{< /katex >}}. Each outer iteration is one elementary factorization: at step \\( k \\), the upper-triangular part of the submatrix {{< katex >}} R_{k:m,k:m} {{< /katex >}} holds the superdiagonal part of the hermitian matrix being factored at that step.

```pseudocode
\begin{algorithm}
\caption{Algorithm 23.1: Cholesky Factorization}
\begin{algorithmic}
\State $R = A$
\For{$k = 1$ \To $m$}
    \For{$j = k+1$ \To $m$}
        \State $R_{j,j:m} = R_{j,j:m} - R_{k,j:m} \overline{R}_{kj} / R_{kk}$
    \EndFor
    \State $R_{k,k:m} = R_{k,k:m} / \sqrt{R_{kk}}$
\EndFor
\end{algorithmic}
\end{algorithm}
```

The inner loop forms the upper triangle of {{< katex >}} K - w w^*/a_{11} {{< /katex >}}, and the last line scales row \\( k \\) by {{< katex >}} 1/\alpha {{< /katex >}} to produce the \\( k \\)th row of \\( R \\).

## Operation Count

The arithmetic is dominated by the inner loop. One execution of

{{< katex display >}}
R_{j,j:m} = R_{j,j:m} - R_{k,j:m} \overline{R}_{kj} / R_{kk}
{{< /katex >}}

takes one division, \\( m - j + 1 \\) multiplications, and \\( m - j + 1 \\) subtractions, for a total of \\( \sim 2(m - j) \\) flops. This is repeated for each \\( j \\) from \\( k + 1 \\) to \\( m \\), and that loop is repeated for each \\( k \\) from 1 to \\( m \\):

{{< katex display >}}
\sum_{k=1}^{m} \sum_{j=k+1}^{m} 2(m - j) \;\sim\; 2 \sum_{k=1}^{m} \sum_{j=1}^{k} j \;\sim\; \sum_{k=1}^{m} k^2 \;\sim\; \frac{1}{3} m^3 \text{ flops}.
{{< /katex >}}

So Cholesky factorization takes half as many operations as Gaussian elimination, which would need {{< katex >}} \sim \tfrac{2}{3} m^3 {{< /katex >}} flops to factor the same matrix.

The count can also be found geometrically. For each \\( k \\), two flops (one multiplication, one subtraction) are done at each position of a triangular layer. The whole algorithm corresponds to stacking \\( m \\) such triangular layers of shrinking size. As \\( m \to \infty \\) the solid converges to a tetrahedron of volume {{< katex >}} \tfrac{1}{6} m^3 {{< /katex >}}. At two flops per unit cube we again get

{{< katex display >}}
\text{Work for Cholesky factorization:} \quad \sim \frac{1}{3} m^3 \text{ flops}. \tag{23.4}
{{< /katex >}}

## Stability

All the subtleties in the stability analysis of Gaussian elimination disappear for Cholesky factorization. The algorithm is always stable. Intuitively, this is because the factors \\( R \\) can never grow large. In the 2-norm, for example, {{< katex >}} \|R\| = \|R^*\| = \|A\|^{1/2} {{< /katex >}} (proof: SVD), and in the other \\( p \\)-norms with {{< katex >}} 1 \le p \le \infty {{< /katex >}}, {{< katex >}} \|R\| {{< /katex >}} cannot differ from {{< katex >}} \|A\|^{1/2} {{< /katex >}} by more than a factor of {{< katex >}} \sqrt{m} {{< /katex >}}. Numbers much larger than the entries of \\( A \\) can never arise.

This stability is achieved with no pivoting at all. Intuitively this is tied to the fact that most of the weight of a hermitian positive definite matrix sits on the diagonal. For instance, it is not hard to show that the largest entry must appear on the diagonal, and this property is inherited by the positive definite submatrices built in the inductive process (23.2).

An analysis of the Cholesky process gives the following backward stability result (stated in the book without proof).

> **Theorem 23.2**
>
> Let {{< katex >}} A \in \mathbb{C}^{m \times m} {{< /katex >}} be hermitian positive definite, and let a Cholesky factorization of \\( A \\) be computed by Algorithm 23.1 on a computer satisfying (13.5) and (13.7). For all sufficiently small {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}}, this process is guaranteed to run to completion (i.e., no zero or negative corner entries {{< katex >}} r_{kk} {{< /katex >}} will arise), generating a computed factor {{< katex >}} \tilde{R} {{< /katex >}} that satisfies
>
> {{< katex display >}} \tilde{R}^* \tilde{R} = A + \delta A, \qquad \frac{\Vert \delta A \Vert}{\Vert A \Vert} = O(\epsilon_{\text{machine}}) \tag{23.5} {{< /katex >}}
>
> for some {{< katex >}} \delta A \in \mathbb{C}^{m \times m} {{< /katex >}}.

As with so many algorithms in numerical linear algebra, a forward error analysis would make this one look much worse than the backward analysis does. If \\( A \\) is ill-conditioned, {{< katex >}} \tilde{R} {{< /katex >}} will not generally be close to \\( R \\). The best we can say is

{{< katex display >}}
\frac{\|\tilde{R} - R\|}{\|R\|} = O(\kappa(A) \, \epsilon_{\text{machine}}).
{{< /katex >}}

In other words, Cholesky factorization is in general an ill-conditioned *problem*. Only the product {{< katex >}} \tilde{R}^* \tilde{R} {{< /katex >}} satisfies the much better bound (23.5). The rounding errors in {{< katex >}} \tilde{R} {{< /katex >}} are large but "diabolically correlated," just as we saw for QR factorization in Lecture 16.

## Solution of \\( Ax = b \\)

For hermitian positive definite \\( A \\), the standard way to solve \\( Ax = b \\) is by Cholesky factorization. Algorithm 23.1 reduces the system to {{< katex >}} R^* R x = b {{< /katex >}}, and we then solve two triangular systems in succession: first {{< katex >}} R^* y = b {{< /katex >}} for \\( y \\), then \\( Rx = y \\) for \\( x \\). Each triangular solve takes only \\( \sim m^2 \\) flops, so the total work is again {{< katex >}} \sim \tfrac{1}{3} m^3 {{< /katex >}} flops.

By reasoning like that of Lecture 16 (combine the backward stability of the factorization, Theorem 23.2, with the backward stability of triangular solves, Theorem 17.1), this process can be shown to be backward stable.

> **Theorem 23.3**
>
> The solution of hermitian positive definite systems \\( Ax = b \\) via Cholesky factorization (Algorithm 23.1) is backward stable, generating a computed solution {{< katex >}} \tilde{x} {{< /katex >}} that satisfies
>
> {{< katex display >}} (A + \Delta A) \tilde{x} = b, \qquad \frac{\Vert \Delta A \Vert}{\Vert A \Vert} = O(\epsilon_{\text{machine}}) \tag{23.6} {{< /katex >}}
>
> for some {{< katex >}} \Delta A \in \mathbb{C}^{m \times m} {{< /katex >}}.
