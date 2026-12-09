---
title: "QR Factorization"
weight: 70
---

# QR Factorization

The book's claim: one algorithmic idea in numerical linear algebra is more important than all the others, and it is QR factorization.

## Reduced QR Factorization

In many applications we care about the column spaces of a matrix \\( A \\), plural: the *successive* spaces spanned by the columns {{< katex >}} a_1, a_2, \ldots {{< /katex >}} of \\( A \\):

{{< katex display >}}
\langle a_1 \rangle \subseteq \langle a_1, a_2 \rangle \subseteq \langle a_1, a_2, a_3 \rangle \subseteq \cdots.
{{< /katex >}}

Here {{< katex >}} \langle \cdots \rangle {{< /katex >}} denotes the subspace spanned by the vectors inside the brackets, so {{< katex >}} \langle a_1 \rangle {{< /katex >}} is the one-dimensional space spanned by {{< katex >}} a_1 {{< /katex >}}, {{< katex >}} \langle a_1, a_2 \rangle {{< /katex >}} is the two-dimensional space spanned by {{< katex >}} a_1 {{< /katex >}} and {{< katex >}} a_2 {{< /katex >}}, and so on. The idea of QR factorization is to construct a sequence of orthonormal vectors {{< katex >}} q_1, q_2, \ldots {{< /katex >}} that span these successive spaces.

Assume for now that {{< katex >}} A \in \mathbb{C}^{m \times n} {{< /katex >}} ({{< katex >}} m \ge n {{< /katex >}}) has full rank \\( n \\). We want

{{< katex display >}}
\langle q_1, q_2, \ldots, q_j \rangle = \langle a_1, a_2, \ldots, a_j \rangle, \qquad j = 1, \ldots, n. \tag{7.1}
{{< /katex >}}

This amounts to the condition

{{< katex display >}}
\left[ \begin{array}{c|c|c|c} & & & \\ a_1 & a_2 & \cdots & a_n \\ & & & \end{array} \right]
=
\left[ \begin{array}{c|c|c|c} & & & \\ q_1 & q_2 & \cdots & q_n \\ & & & \end{array} \right]
\begin{bmatrix} r_{11} & r_{12} & \cdots & r_{1n} \\ & r_{22} & & \vdots \\ & & \ddots & \\ & & & r_{nn} \end{bmatrix}, \tag{7.2}
{{< /katex >}}

where the diagonal entries {{< katex >}} r_{kk} {{< /katex >}} are nonzero. The reason: if (7.2) holds, then {{< katex >}} a_1, \ldots, a_k {{< /katex >}} are linear combinations of {{< katex >}} q_1, \ldots, q_k {{< /katex >}}, and since the upper-left \\( k \times k \\) block of the triangular matrix is invertible, {{< katex >}} q_1, \ldots, q_k {{< /katex >}} are conversely linear combinations of {{< katex >}} a_1, \ldots, a_k {{< /katex >}}. Written out,

{{< katex display >}}
\begin{aligned}
a_1 &= r_{11} q_1, \\
a_2 &= r_{12} q_1 + r_{22} q_2, \\
a_3 &= r_{13} q_1 + r_{23} q_2 + r_{33} q_3, \\
&\;\;\vdots \\
a_n &= r_{1n} q_1 + r_{2n} q_2 + \cdots + r_{nn} q_n.
\end{aligned} \tag{7.3}
{{< /katex >}}

As a matrix formula,

{{< katex display >}}
A = \hat{Q} \hat{R}, \tag{7.4}
{{< /katex >}}

where {{< katex >}} \hat{Q} {{< /katex >}} is \\( m \times n \\) with orthonormal columns and {{< katex >}} \hat{R} {{< /katex >}} is \\( n \times n \\) and upper-triangular. This is a *reduced QR factorization* of \\( A \\).

## Full QR Factorization

A *full QR factorization* of {{< katex >}} A \in \mathbb{C}^{m \times n} {{< /katex >}} ({{< katex >}} m \ge n {{< /katex >}}) goes further. We append \\( m - n \\) more orthonormal columns to {{< katex >}} \hat{Q} {{< /katex >}} so that it becomes an \\( m \times m \\) unitary matrix \\( Q \\), just as in the passage from the reduced to the full SVD in Lecture 4. At the same time, rows of zeros are appended to {{< katex >}} \hat{R} {{< /katex >}} so that it becomes an \\( m \times n \\) matrix \\( R \\), still upper-triangular.

| | \\( Q \\) factor | \\( R \\) factor |
|---|---|---|
| Full: \\( A = QR \\) | \\( m \times m \\), unitary | \\( m \times n \\), upper-triangular, last \\( m - n \\) rows zero |
| Reduced: {{< katex >}} A = \hat{Q}\hat{R} {{< /katex >}} | \\( m \times n \\), orthonormal columns | \\( n \times n \\), upper-triangular |

<p align="center"> <img alt="Shapes of the factors in the full and reduced QR factorizations" src="/r/img/amath584/lec07-full-reduced-qr.svg" /> </p>

<p align="center"><em>Full and reduced QR factorizations for {{< katex >}} m \ge n {{< /katex >}}. The dashed outlines in the full factorization mark the columns of {{< katex >}} Q {{< /katex >}} and the zero rows of {{< katex >}} R {{< /katex >}} that the reduced factorization drops.</em></p>

In the full factorization the last \\( m - n \\) columns of \\( Q \\) are multiplied by zeros in \\( R \\); they are "silent". The reduced factorization removes the silent columns and rows, and none of the rows of {{< katex >}} \hat{R} {{< /katex >}} are necessarily zero.

In the full QR factorization, the columns {{< katex >}} q_j {{< /katex >}} for \\( j > n \\) are orthogonal to {{< katex >}} \operatorname{range}(A) {{< /katex >}}. If \\( A \\) has full rank \\( n \\), they form an orthonormal basis for {{< katex >}} \operatorname{range}(A)^\perp {{< /katex >}} (the space orthogonal to {{< katex >}} \operatorname{range}(A) {{< /katex >}}), or equivalently for {{< katex >}} \operatorname{null}(A^*) {{< /katex >}}.

## Gram-Schmidt Orthogonalization

Equations (7.3) suggest a way to compute reduced QR factorizations: given {{< katex >}} a_1, a_2, \ldots {{< /katex >}}, build the vectors {{< katex >}} q_1, q_2, \ldots {{< /katex >}} and the entries {{< katex >}} r_{ij} {{< /katex >}} by successive orthogonalization. This old idea is *Gram-Schmidt orthogonalization*.

At the \\( j \\)th step we want a unit vector {{< katex >}} q_j \in \langle a_1, \ldots, a_j \rangle {{< /katex >}} that is orthogonal to {{< katex >}} q_1, \ldots, q_{j-1} {{< /katex >}}. The orthogonalization technique of (2.6) does exactly this:

{{< katex display >}}
v_j = a_j - (q_1^* a_j) q_1 - (q_2^* a_j) q_2 - \cdots - (q_{j-1}^* a_j) q_{j-1} \tag{7.5}
{{< /katex >}}

is a vector of the required kind, except that it is not normalized. Dividing by {{< katex >}} \|v_j\|_2 {{< /katex >}} gives a suitable {{< katex >}} q_j {{< /katex >}}.

With that in mind, rewrite (7.3) as

{{< katex display >}}
\begin{aligned}
q_1 &= \frac{a_1}{r_{11}}, \\[4pt]
q_2 &= \frac{a_2 - r_{12} q_1}{r_{22}}, \\[4pt]
q_3 &= \frac{a_3 - r_{13} q_1 - r_{23} q_2}{r_{33}}, \\
&\;\;\vdots \\
q_n &= \frac{a_n - \sum_{i=1}^{n-1} r_{in} q_i}{r_{nn}}.
\end{aligned} \tag{7.6}
{{< /katex >}}

Comparing with (7.5), the right coefficients in the numerators are

{{< katex display >}}
r_{ij} = q_i^* a_j \qquad (i \ne j). \tag{7.7}
{{< /katex >}}

The coefficients {{< katex >}} r_{jj} {{< /katex >}} in the denominators are chosen for normalization:

{{< katex display >}}
|r_{jj}| = \Bigl\| a_j - \sum_{i=1}^{j-1} r_{ij} q_i \Bigr\|_2. \tag{7.8}
{{< /katex >}}

The sign of {{< katex >}} r_{jj} {{< /katex >}} is not determined. We may arbitrarily choose {{< katex >}} r_{jj} > 0 {{< /katex >}}, and then we end up with a factorization {{< katex >}} A = \hat{Q}\hat{R} {{< /katex >}} in which {{< katex >}} \hat{R} {{< /katex >}} has positive diagonal entries.

The algorithm in (7.6)-(7.8) is the Gram-Schmidt iteration. Mathematically it is a simple way to understand and prove properties of QR factorizations. Numerically it is unstable because of rounding errors. To emphasize this, it is called the *classical Gram-Schmidt iteration*, in contrast to the *modified Gram-Schmidt iteration* of Lecture 8.

```pseudocode
\begin{algorithm}
\caption{Algorithm 7.1: Classical Gram-Schmidt (unstable)}
\begin{algorithmic}
\For{$j = 1$ \To $n$}
    \State $v_j = a_j$
    \For{$i = 1$ \To $j - 1$}
        \State $r_{ij} = q_i^* a_j$
        \State $v_j = v_j - r_{ij} q_i$
    \EndFor
    \State $r_{jj} = \| v_j \|_2$
    \State $q_j = v_j / r_{jj}$
\EndFor
\end{algorithmic}
\end{algorithm}
```

## Existence and Uniqueness

Every matrix has a QR factorization, and under suitable restrictions it is unique.

> **Theorem 7.1**
>
> Every {{< katex >}} A \in \mathbb{C}^{m \times n} {{< /katex >}} ({{< katex >}} m \ge n {{< /katex >}}) has a full QR factorization, hence also a reduced QR factorization.

> **Proof**
>
> *Full rank, reduced factorization.* The Gram-Schmidt algorithm itself is the proof. By construction it produces orthonormal columns of {{< katex >}} \hat{Q} {{< /katex >}} and entries of {{< katex >}} \hat{R} {{< /katex >}} such that (7.4) holds. It can only fail if at some step {{< katex >}} v_j {{< /katex >}} is zero and cannot be normalized. But that would imply {{< katex >}} a_j \in \langle q_1, \ldots, q_{j-1} \rangle = \langle a_1, \ldots, a_{j-1} \rangle {{< /katex >}}, contradicting the assumption that \\( A \\) has full rank.
>
> *Rank-deficient.* If \\( A \\) does not have full rank, then at one or more steps \\( j \\), (7.5) gives {{< katex >}} v_j = 0 {{< /katex >}}. When that happens we pick {{< katex >}} q_j {{< /katex >}} arbitrarily to be any normalized vector orthogonal to {{< katex >}} \langle q_1, \ldots, q_{j-1} \rangle {{< /katex >}}, and continue the Gram-Schmidt process.
>
> *Full factorization.* For an \\( m \times n \\) matrix with \\( m > n \\), follow the Gram-Schmidt process through step \\( n \\), then continue for another \\( m - n \\) steps, introducing an arbitrary orthonormal vector {{< katex >}} q_j {{< /katex >}} at each step in the same fashion.
>
> (The same issues of arbitrary choices came up for the SVD in Lecture 4.)

On to uniqueness. Suppose {{< katex >}} A = \hat{Q}\hat{R} {{< /katex >}} is a reduced QR factorization. If we multiply the \\( i \\)th column of {{< katex >}} \hat{Q} {{< /katex >}} by \\( z \\) and the \\( i \\)th row of {{< katex >}} \hat{R} {{< /katex >}} by {{< katex >}} z^{-1} {{< /katex >}}, for a scalar \\( z \\) with {{< katex >}} |z| = 1 {{< /katex >}}, we get another QR factorization of \\( A \\). If \\( A \\) has full rank, this is the only freedom there is.

> **Theorem 7.2**
>
> Each {{< katex >}} A \in \mathbb{C}^{m \times n} {{< /katex >}} ({{< katex >}} m \ge n {{< /katex >}}) of full rank has a unique reduced QR factorization {{< katex >}} A = \hat{Q}\hat{R} {{< /katex >}} with {{< katex >}} r_{jj} > 0 {{< /katex >}}.

> **Proof**
>
> Again the Gram-Schmidt iteration is the proof. From (7.4), the orthonormality of the columns of {{< katex >}} \hat{Q} {{< /katex >}}, and the upper-triangularity of {{< katex >}} \hat{R} {{< /katex >}}, any reduced QR factorization of \\( A \\) must satisfy (7.6)-(7.8). Since \\( A \\) has full rank, the denominators (7.8) of (7.6) are nonzero, so at each successive step \\( j \\) these formulas determine {{< katex >}} r_{ij} {{< /katex >}} and {{< katex >}} q_j {{< /katex >}} completely, except for the sign of {{< katex >}} r_{jj} {{< /katex >}}, which (7.8) leaves open. Once that is fixed by the condition {{< katex >}} r_{jj} > 0 {{< /katex >}}, as in Algorithm 7.1, the factorization is completely determined.

## When Vectors Become Continuous Functions

The QR factorization has an analogue for orthonormal expansions of functions in place of vectors.

Replace {{< katex >}} \mathbb{C}^m {{< /katex >}} by {{< katex >}} L^2[-1, 1] {{< /katex >}}, a vector space of complex-valued functions on \\( [-1, 1] \\). Without going into the formal properties of this space, the inner product of \\( f \\) and \\( g \\) is now

{{< katex display >}}
(f, g) = \int_{-1}^{1} \overline{f(x)} \, g(x) \, dx. \tag{7.9}
{{< /katex >}}

Consider the "matrix" whose "columns" are the monomials {{< katex >}} x^j {{< /katex >}}:

{{< katex display >}}
A = \left[ \begin{array}{c|c|c|c|c} & & & & \\ 1 & x & x^2 & \cdots & x^{n-1} \\ & & & & \end{array} \right]. \tag{7.10}
{{< /katex >}}

Each column is a function in {{< katex >}} L^2[-1, 1] {{< /katex >}}, so \\( A \\) is discrete in the horizontal direction as usual but continuous in the vertical direction. It is a continuous analogue of the Vandermonde matrix (1.4) of Example 1.1.

The "continuous QR factorization" of \\( A \\) is

{{< katex display >}}
A = QR = \left[ \begin{array}{c|c|c|c} & & & \\ q_0(x) & q_1(x) & \cdots & q_{n-1}(x) \\ & & & \end{array} \right]
\begin{bmatrix} r_{11} & r_{12} & \cdots & r_{1n} \\ & r_{22} & & \vdots \\ & & \ddots & \\ & & & r_{nn} \end{bmatrix},
{{< /katex >}}

where the columns of \\( Q \\) are functions of \\( x \\), orthonormal with respect to the inner product (7.9):

{{< katex display >}}
\int_{-1}^{1} \overline{q_i(x)} \, q_j(x) \, dx = \delta_{ij} = \begin{cases} 1 & \text{if } i = j, \\ 0 & \text{if } i \ne j. \end{cases}
{{< /katex >}}

From the Gram-Schmidt construction, {{< katex >}} q_j {{< /katex >}} is a polynomial of degree \\( j \\). These polynomials are scalar multiples of the *Legendre polynomials* {{< katex >}} P_j {{< /katex >}}, which are conventionally normalized so that {{< katex >}} P_j(1) = 1 {{< /katex >}}. The first few are

{{< katex display >}}
P_0(x) = 1, \qquad P_1(x) = x, \qquad P_2(x) = \tfrac{3}{2} x^2 - \tfrac{1}{2}, \qquad P_3(x) = \tfrac{5}{2} x^3 - \tfrac{3}{2} x. \tag{7.11}
{{< /katex >}}

<p align="center"> <img alt="Figure 7.1: the Legendre polynomials P0 to P3 on the interval from -1 to 1" src="/r/img/amath584/fig07-1-legendre.svg" width="70%" /> </p>

<p align="center"><em>Figure 7.1. The first four Legendre polynomials on {{< katex >}} [-1, 1] {{< /katex >}}, computed by Gram-Schmidt orthogonalization of {{< katex >}} 1, x, x^2, x^3 {{< /katex >}} and rescaled so that {{< katex >}} P_j(1) = 1 {{< /katex >}}.</em></p>

Apart from scale factors, these four are the columns of {{< katex >}} \hat{Q} {{< /katex >}} in a reduced QR factorization of the "{{< katex >}} [-1,1] \times 4 {{< /katex >}} matrix" {{< katex >}} [1, x, x^2, x^3] {{< /katex >}}.

Like the monomials {{< katex >}} 1, x, x^2, \ldots {{< /katex >}}, this sequence spans the spaces of polynomials of successively higher degree. The difference is that {{< katex >}} P_0(x), P_1(x), P_2(x), \ldots {{< /katex >}} are orthogonal, which makes them far better suited to certain computations. Computations with such polynomials are the basis of *spectral methods*, one of the most powerful techniques for the numerical solution of partial differential equations.

The "projection matrix" {{< katex >}} \hat{Q}\hat{Q}^* {{< /katex >}} of (6.6) associated with {{< katex >}} \hat{Q} {{< /katex >}} is a "{{< katex >}} [-1,1] \times [-1,1] {{< /katex >}} matrix", that is, an integral operator

{{< katex display >}}
f(\cdot) \mapsto \sum_{j=0}^{n-1} q_j(\cdot) \int_{-1}^{1} \overline{q_j(x)} \, f(x) \, dx \tag{7.12}
{{< /katex >}}

mapping functions in {{< katex >}} L^2[-1, 1] {{< /katex >}} to functions in {{< katex >}} L^2[-1, 1] {{< /katex >}}.

## Solution of Ax = b by QR Factorization

Back to finite matrices. Suppose we want to solve \\( Ax = b \\) for \\( x \\), where {{< katex >}} A \in \mathbb{C}^{m \times m} {{< /katex >}} is nonsingular. If \\( A = QR \\) is a QR factorization, then \\( QRx = b \\), or

{{< katex display >}}
Rx = Q^* b. \tag{7.13}
{{< /katex >}}

The right-hand side is easy to compute if \\( Q \\) is known, and the system on the left is easy to solve because it is triangular. This gives a method for solving \\( Ax = b \\):

1. Compute a QR factorization \\( A = QR \\).
2. Compute {{< katex >}} y = Q^* b {{< /katex >}}.
3. Solve \\( Rx = y \\) for \\( x \\).

Algorithms for each step come in later lectures.

This is an excellent method for solving linear systems (proved in Lecture 16), but it is not the standard one. Gaussian elimination is what is generally used in practice, because it needs only half as many numerical operations.
