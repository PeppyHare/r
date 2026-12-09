---
title: "Gaussian Elimination"
weight: 200
---

# Gaussian Elimination

Gaussian elimination is the simplest way to solve a linear system by hand and the standard way to solve one on a computer. Here we look at it in its pure form, without row interchanges. The pivoting that makes it stable is added in Lecture 21.

## LU Factorization

Gaussian elimination turns a full linear system into an upper-triangular one by applying simple linear transformations on the left. That is the same strategy as Householder triangularization for QR. The difference is that the transformations used here are not unitary.

Let {{< katex >}} A \in \mathbb{C}^{m \times m} {{< /katex >}} be square. (The algorithm works for rectangular matrices too, but that is rare in practice, so we stick to the square case.) We want to reduce \\( A \\) to an \\( m \times m \\) upper-triangular matrix \\( U \\) by introducing zeros below the diagonal, first in column 1, then in column 2, and so on. The zeros are created by subtracting multiples of each row from the rows below it. Each such elimination step is a left-multiplication by a lower-triangular matrix {{< katex >}} L_k {{< /katex >}}:

{{< katex display >}}
\underbrace{L_{m-1} \cdots L_2 L_1}_{L^{-1}} A = U. \tag{20.1}
{{< /katex >}}

Setting {{< katex >}} L = L_1^{-1} L_2^{-1} \cdots L_{m-1}^{-1} {{< /katex >}} gives an **LU factorization** of \\( A \\),

{{< katex display >}}
A = LU, \tag{20.2}
{{< /katex >}}

where \\( U \\) is upper-triangular and \\( L \\) is lower-triangular. In fact \\( L \\) turns out to be **unit lower-triangular**: all of its diagonal entries are 1.

For a \\( 4 \times 4 \\) matrix the process takes three steps (compare (10.1)). Bold entries have just been changed and blanks are zero:

{{< katex display >}}
\underset{\displaystyle A}{\begin{bmatrix} \times & \times & \times & \times \\ \times & \times & \times & \times \\ \times & \times & \times & \times \\ \times & \times & \times & \times \end{bmatrix}}
\xrightarrow{\;L_1\;}
\underset{\displaystyle L_1 A}{\begin{bmatrix} \times & \times & \times & \times \\ \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\ \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\ \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \end{bmatrix}}
\xrightarrow{\;L_2\;}
\underset{\displaystyle L_2 L_1 A}{\begin{bmatrix} \times & \times & \times & \times \\ & \times & \times & \times \\ & \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} \\ & \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} \end{bmatrix}}
\xrightarrow{\;L_3\;}
\underset{\displaystyle L_3 L_2 L_1 A}{\begin{bmatrix} \times & \times & \times & \times \\ & \times & \times & \times \\ & & \times & \times \\ & & \mathbf{0} & \boldsymbol{\times} \end{bmatrix}}
{{< /katex >}}

The \\( k \\)th transformation {{< katex >}} L_k {{< /katex >}} zeros out column \\( k \\) below the diagonal by subtracting multiples of row \\( k \\) from rows {{< katex >}} k+1, \dots, m {{< /katex >}}. Because the first \\( k-1 \\) entries of row \\( k \\) are already zero, this does not disturb any of the zeros created in earlier steps.

This gives us a third entry in our list of factorization algorithms:

| Algorithm | Factorization | Description |
|---|---|---|
| Gram-Schmidt | \\( A = QR \\) | triangular orthogonalization |
| Householder | \\( A = QR \\) | orthogonal triangularization |
| Gaussian elimination | \\( A = LU \\) | triangular triangularization |

## Example

A concrete example makes the details easier to follow. Take the \\( 4 \times 4 \\) matrix

{{< katex display >}}
A = \begin{bmatrix} 2 & 1 & 1 & 0 \\ 4 & 3 & 3 & 1 \\ 8 & 7 & 9 & 5 \\ 6 & 7 & 9 & 8 \end{bmatrix}. \tag{20.3}
{{< /katex >}}

(The entries were picked to give a clean LU factorization.) In the first step we subtract 2 times row 1 from row 2, 4 times row 1 from row 3, and 3 times row 1 from row 4:

{{< katex display >}}
L_1 A = \begin{bmatrix} 1 & & & \\ -2 & 1 & & \\ -4 & & 1 & \\ -3 & & & 1 \end{bmatrix}
\begin{bmatrix} 2 & 1 & 1 & 0 \\ 4 & 3 & 3 & 1 \\ 8 & 7 & 9 & 5 \\ 6 & 7 & 9 & 8 \end{bmatrix}
= \begin{bmatrix} 2 & 1 & 1 & 0 \\ & 1 & 1 & 1 \\ & 3 & 5 & 5 \\ & 4 & 6 & 8 \end{bmatrix}.
{{< /katex >}}

In the second step we subtract 3 times row 2 from row 3 and 4 times row 2 from row 4:

{{< katex display >}}
L_2 L_1 A = \begin{bmatrix} 1 & & & \\ & 1 & & \\ & -3 & 1 & \\ & -4 & & 1 \end{bmatrix}
\begin{bmatrix} 2 & 1 & 1 & 0 \\ & 1 & 1 & 1 \\ & 3 & 5 & 5 \\ & 4 & 6 & 8 \end{bmatrix}
= \begin{bmatrix} 2 & 1 & 1 & 0 \\ & 1 & 1 & 1 \\ & & 2 & 2 \\ & & 2 & 4 \end{bmatrix}.
{{< /katex >}}

In the third step we subtract row 3 from row 4:

{{< katex display >}}
L_3 L_2 L_1 A = \begin{bmatrix} 1 & & & \\ & 1 & & \\ & & 1 & \\ & & -1 & 1 \end{bmatrix}
\begin{bmatrix} 2 & 1 & 1 & 0 \\ & 1 & 1 & 1 \\ & & 2 & 2 \\ & & 2 & 4 \end{bmatrix}
= \begin{bmatrix} 2 & 1 & 1 & 0 \\ & 1 & 1 & 1 \\ & & 2 & 2 \\ & & & 2 \end{bmatrix} = U.
{{< /katex >}}

To write down \\( A = LU \\) we need {{< katex >}} L = L_1^{-1} L_2^{-1} L_3^{-1} {{< /katex >}}. This looks like work, but it is trivial. The inverse of {{< katex >}} L_1 {{< /katex >}} is {{< katex >}} L_1 {{< /katex >}} with its subdiagonal entries negated:

{{< katex display >}}
\begin{bmatrix} 1 & & & \\ -2 & 1 & & \\ -4 & & 1 & \\ -3 & & & 1 \end{bmatrix}^{-1}
= \begin{bmatrix} 1 & & & \\ 2 & 1 & & \\ 4 & & 1 & \\ 3 & & & 1 \end{bmatrix}. \tag{20.4}
{{< /katex >}}

The same holds for {{< katex >}} L_2 {{< /katex >}} and {{< katex >}} L_3 {{< /katex >}}. And the product {{< katex >}} L_1^{-1} L_2^{-1} L_3^{-1} {{< /katex >}} is just the unit lower-triangular matrix with the subdiagonal entries of the three inverses dropped into their places. Altogether,

{{< katex display >}}
\underset{\displaystyle A}{\begin{bmatrix} 2 & 1 & 1 & 0 \\ 4 & 3 & 3 & 1 \\ 8 & 7 & 9 & 5 \\ 6 & 7 & 9 & 8 \end{bmatrix}}
=
\underset{\displaystyle L}{\begin{bmatrix} 1 & & & \\ 2 & 1 & & \\ 4 & 3 & 1 & \\ 3 & 4 & 1 & 1 \end{bmatrix}}
\underset{\displaystyle U}{\begin{bmatrix} 2 & 1 & 1 & 0 \\ & 1 & 1 & 1 \\ & & 2 & 2 \\ & & & 2 \end{bmatrix}}. \tag{20.5}
{{< /katex >}}

## General Formulas and Two Strokes of Luck

Now the general \\( m \times m \\) case. Let {{< katex >}} x_k {{< /katex >}} be the \\( k \\)th column of the matrix at the start of step \\( k \\). The transformation {{< katex >}} L_k {{< /katex >}} has to do this:

{{< katex display >}}
x_k = \begin{bmatrix} x_{1k} \\ \vdots \\ x_{kk} \\ x_{k+1,k} \\ \vdots \\ x_{mk} \end{bmatrix}
\quad \xrightarrow{\;L_k\;} \quad
L_k x_k = \begin{bmatrix} x_{1k} \\ \vdots \\ x_{kk} \\ 0 \\ \vdots \\ 0 \end{bmatrix}.
{{< /katex >}}

So we subtract {{< katex >}} \ell_{jk} {{< /katex >}} times row \\( k \\) from row \\( j \\), where {{< katex >}} \ell_{jk} {{< /katex >}} is the **multiplier**

{{< katex display >}}
\ell_{jk} = \frac{x_{jk}}{x_{kk}} \qquad (k < j \le m). \tag{20.6}
{{< /katex >}}

The matrix {{< katex >}} L_k {{< /katex >}} is the identity with the negated multipliers placed below the diagonal in column \\( k \\):

{{< katex display >}}
L_k = \begin{bmatrix} 1 & & & & & \\ & \ddots & & & & \\ & & 1 & & & \\ & & -\ell_{k+1,k} & 1 & & \\ & & \vdots & & \ddots & \\ & & -\ell_{mk} & & & 1 \end{bmatrix}.
{{< /katex >}}

This is the analogue of (10.2) for Householder triangularization.

The example showed two pieces of luck: {{< katex >}} L_k {{< /katex >}} is inverted by negating its subdiagonal entries (20.4), and \\( L \\) is formed by collecting the multipliers {{< katex >}} \ell_{jk} {{< /katex >}} in the appropriate places (20.5). Both have a short explanation. Define

{{< katex display >}}
\ell_k = \begin{bmatrix} 0 \\ \vdots \\ 0 \\ \ell_{k+1,k} \\ \vdots \\ \ell_{m,k} \end{bmatrix}.
{{< /katex >}}

Then {{< katex >}} L_k = I - \ell_k e_k^* {{< /katex >}}, where {{< katex >}} e_k {{< /katex >}} is the column vector with 1 in position \\( k \\) and 0 elsewhere.

**First stroke of luck.** The first \\( k \\) entries of {{< katex >}} \ell_k {{< /katex >}} are zero, so {{< katex >}} e_k^* \ell_k = 0 {{< /katex >}}. Therefore

{{< katex display >}}
(I - \ell_k e_k^*)(I + \ell_k e_k^*) = I - \ell_k e_k^* \ell_k e_k^* = I,
{{< /katex >}}

which says {{< katex >}} L_k^{-1} = I + \ell_k e_k^* {{< /katex >}}, as in (20.4).

**Second stroke of luck.** Consider the product {{< katex >}} L_k^{-1} L_{k+1}^{-1} {{< /katex >}}. The sparsity pattern of {{< katex >}} \ell_{k+1} {{< /katex >}} gives {{< katex >}} e_k^* \ell_{k+1} = 0 {{< /katex >}}, so the cross term vanishes:

{{< katex display >}}
L_k^{-1} L_{k+1}^{-1} = (I + \ell_k e_k^*)(I + \ell_{k+1} e_{k+1}^*) = I + \ell_k e_k^* + \ell_{k+1} e_{k+1}^*.
{{< /katex >}}

So {{< katex >}} L_k^{-1} L_{k+1}^{-1} {{< /katex >}} is the unit lower-triangular matrix holding the subdiagonal entries of both factors in their usual positions. Multiplying all of the inverses together, the same thing happens everywhere below the diagonal:

{{< katex display >}}
L = L_1^{-1} L_2^{-1} \cdots L_{m-1}^{-1} =
\begin{bmatrix} 1 & & & & \\ \ell_{21} & 1 & & & \\ \ell_{31} & \ell_{32} & 1 & & \\ \vdots & \vdots & \ddots & \ddots & \\ \ell_{m1} & \ell_{m2} & \cdots & \ell_{m,m-1} & 1 \end{bmatrix}. \tag{20.7}
{{< /katex >}}

Note that the order of the product matters here: the argument relies on the earlier-indexed inverse standing on the left. The same sparsity considerations were quietly at work in Lecture 8, in the interpretation (8.10) of modified Gram-Schmidt as a sequence of right-multiplications by triangular matrices {{< katex >}} R_k {{< /katex >}}.

In practice the matrices {{< katex >}} L_k {{< /katex >}} are never formed or multiplied. We compute the multipliers {{< katex >}} \ell_{jk} {{< /katex >}}, store them directly into \\( L \\), and apply the transformations implicitly.

```pseudocode
\begin{algorithm}
\caption{Algorithm 20.1: Gaussian Elimination without Pivoting}
\begin{algorithmic}
\State $U = A$, $L = I$
\For{$k = 1$ \To $m-1$}
    \For{$j = k+1$ \To $m$}
        \State $\ell_{jk} = u_{jk} / u_{kk}$
        \State $u_{j,k:m} = u_{j,k:m} - \ell_{jk} u_{k,k:m}$
    \EndFor
\EndFor
\end{algorithmic}
\end{algorithm}
```

Three separate arrays are not really needed. To save memory, both \\( L \\) and \\( U \\) can be written over \\( A \\) in the same array (the unit diagonal of \\( L \\) need not be stored). The algorithm can also be reorganized in an "outer product" form with a single explicit loop instead of two (Exercise 20.4).

## Operation Count

The work is dominated by the vector operation in the inner loop,

{{< katex display >}}
u_{j,k:m} = u_{j,k:m} - \ell_{jk} u_{k,k:m},
{{< /katex >}}

which is one scalar-vector multiplication and one vector subtraction. If \\( l = m - k + 1 \\) is the length of the row vectors involved, this costs \\( 2l \\) flops: two per entry.

For each \\( k \\), the inner loop runs over rows {{< katex >}} k+1, \dots, m {{< /katex >}}, so the entries touched at step \\( k \\) form an (approximately) \\( (m-k) \times (m-k+1) \\) square layer. Stacking these layers for {{< katex >}} k = 1, \dots, m-1 {{< /katex >}} gives the same solid we drew in Lecture 10 for Householder triangularization with \\( m = n \\): a stack of shrinking square slabs. There each unit cube stood for four flops; here it stands for two. As \\( m \to \infty \\) the solid converges to a pyramid of volume {{< katex >}} \tfrac{1}{3} m^3 {{< /katex >}}, and at two flops per unit volume we get

{{< katex display >}}
\text{Work for Gaussian elimination:} \quad \sim \frac{2}{3} m^3 \text{ flops}. \tag{20.8}
{{< /katex >}}

## Solution of \\( Ax = b \\) by LU Factorization

Once \\( A = LU \\) is known, the system \\( Ax = b \\) becomes \\( LUx = b \\), and we solve it as two triangular systems:

1. Factor \\( A = LU \\): {{< katex >}} \sim \tfrac{2}{3} m^3 {{< /katex >}} flops.
2. Solve \\( Ly = b \\) for \\( y \\) (forward substitution): \\( \sim m^2 \\) flops.
3. Solve \\( Ux = y \\) for \\( x \\) (back substitution): \\( \sim m^2 \\) flops.

The total is {{< katex >}} \sim \tfrac{2}{3} m^3 {{< /katex >}} flops, half of the {{< katex >}} \sim \tfrac{4}{3} m^3 {{< /katex >}} flops (10.9) needed for a solution by Householder triangularization (Algorithm 16.1).

Why is Gaussian elimination the usual choice for square systems rather than QR? The factor of 2 is one reason. Another is probably historical: elimination has been known for centuries, while QR factorization only appeared after the invention of computers. To displace the established method, QR would have needed a compelling advantage.

## Instability of Gaussian Elimination without Pivoting

As presented so far, Gaussian elimination is unusable for general linear systems, because it is not backward stable. The instability is related to a more obvious problem: for some matrices the algorithm fails outright by attempting to divide by zero.

Consider

{{< katex display >}}
A = \begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}.
{{< /katex >}}

This matrix has full rank and is well-conditioned, with {{< katex >}} \kappa(A) = (3 + \sqrt{5})/2 \approx 2.618 {{< /katex >}} in the 2-norm. Yet Gaussian elimination fails at the very first step, since the first multiplier is \\( 1/0 \\).

A small perturbation exposes the more general problem. Apply Gaussian elimination to

{{< katex display >}}
A = \begin{bmatrix} 10^{-20} & 1 \\ 1 & 1 \end{bmatrix}. \tag{20.9}
{{< /katex >}}

Now the process does not fail. It subtracts {{< katex >}} 10^{20} {{< /katex >}} times the first row from the second and produces

{{< katex display >}}
L = \begin{bmatrix} 1 & 0 \\ 10^{20} & 1 \end{bmatrix}, \qquad
U = \begin{bmatrix} 10^{-20} & 1 \\ 0 & 1 - 10^{20} \end{bmatrix}.
{{< /katex >}}

Suppose we do this in floating point arithmetic with {{< katex >}} \epsilon_{\text{machine}} \approx 10^{-16} {{< /katex >}}. The number {{< katex >}} 1 - 10^{20} {{< /katex >}} is not representable exactly and gets rounded to the nearest floating point number. For simplicity, say that is exactly {{< katex >}} -10^{20} {{< /katex >}}. The computed factors are then

{{< katex display >}}
\tilde{L} = \begin{bmatrix} 1 & 0 \\ 10^{20} & 1 \end{bmatrix}, \qquad
\tilde{U} = \begin{bmatrix} 10^{-20} & 1 \\ 0 & -10^{20} \end{bmatrix}.
{{< /katex >}}

This rounding looks harmless: {{< katex >}} \tilde{U} {{< /katex >}} is close to \\( U \\) relative to {{< katex >}} \|U\| {{< /katex >}}. The trouble shows up when we multiply the computed factors back together:

{{< katex display >}}
\tilde{L}\tilde{U} = \begin{bmatrix} 10^{-20} & 1 \\ 1 & 0 \end{bmatrix}.
{{< /katex >}}

This is not close to \\( A \\) at all: the 1 in the \\( (2,2) \\) position has become 0. Solving {{< katex >}} \tilde{L}\tilde{U} x = b {{< /katex >}} gives something entirely different from the solution of \\( Ax = b \\). For example, with {{< katex >}} b = (1, 0)^* {{< /katex >}} we get {{< katex >}} \tilde{x} = (0, 1)^* {{< /katex >}}, while the correct solution is {{< katex >}} x \approx (-1, 1)^* {{< /katex >}}.

What exactly went wrong? Gaussian elimination computed the LU factorization *stably*: {{< katex >}} \tilde{L} {{< /katex >}} and {{< katex >}} \tilde{U} {{< /katex >}} are close to the exact factors of a matrix close to \\( A \\) (in fact, of \\( A \\) itself). But it did not solve \\( Ax = b \\) stably. The explanation is that the LU factorization, though stable, was not *backward stable*. The general rule: if one step of an algorithm is a stable but not backward stable algorithm for a subproblem, the stability of the overall calculation may be in jeopardy.

For general \\( m \times m \\) matrices the situation is worse still. Gaussian elimination without pivoting is neither backward stable nor stable as a general algorithm for LU factorization. On top of that, the triangular factors it generates can have condition numbers arbitrarily larger than that of \\( A \\) itself, which introduces further instability in the forward and back substitution phases of solving \\( Ax = b \\).
