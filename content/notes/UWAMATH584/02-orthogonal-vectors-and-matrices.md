---
title: "Orthogonal Vectors and Matrices"
weight: 20
---

# Orthogonal Vectors and Matrices

Since the 1960s, many of the best algorithms of numerical linear algebra have been built on orthogonality. Here we set up the ingredients: orthogonal vectors and orthogonal (unitary) matrices.

## Adjoint

The *complex conjugate* of a scalar \\( z \\), written {{< katex >}} \bar{z} {{< /katex >}} or {{< katex >}} z^* {{< /katex >}}, is obtained by negating its imaginary part. For real \\( z \\), {{< katex >}} \bar{z} = z {{< /katex >}}.

The *hermitian conjugate* or *adjoint* of an \\( m \times n \\) matrix \\( A \\), written {{< katex >}} A^* {{< /katex >}}, is the \\( n \times m \\) matrix whose \\( i, j \\) entry is the complex conjugate of the \\( j, i \\) entry of \\( A \\). For example,

{{< katex display >}}
A = \begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \\ a_{31} & a_{32} \end{bmatrix}
\quad \Longrightarrow \quad
A^* = \begin{bmatrix} \bar{a}_{11} & \bar{a}_{21} & \bar{a}_{31} \\ \bar{a}_{12} & \bar{a}_{22} & \bar{a}_{32} \end{bmatrix}.
{{< /katex >}}

If {{< katex >}} A = A^* {{< /katex >}}, then \\( A \\) is *hermitian*. A hermitian matrix is necessarily square. For real \\( A \\), the adjoint just swaps rows and columns; it is then called the *transpose* and written {{< katex >}} A^T {{< /katex >}}. A real hermitian matrix, {{< katex >}} A = A^T {{< /katex >}}, is also called *symmetric*.

Most numerical linear algebra texts assume real matrices and use {{< katex >}} {}^T {{< /katex >}}. The ideas are mostly not specific to the reals, so this book uses {{< katex >}} {}^* {{< /katex >}} throughout; for instance a row vector is written {{< katex >}} a^* {{< /katex >}} rather than {{< katex >}} a^T {{< /katex >}}. Reading everything as real and {{< katex >}} {}^* {{< /katex >}} as a synonym for {{< katex >}} {}^T {{< /katex >}} will rarely cause trouble.

## Inner Product

The *inner product* of two column vectors {{< katex >}} x, y \in \mathbb{C}^m {{< /katex >}} is the product of the adjoint of \\( x \\) by \\( y \\):

{{< katex display >}}
x^* y = \sum_{i=1}^{m} \bar{x}_i y_i. \tag{2.1}
{{< /katex >}}

The Euclidean length of \\( x \\), written {{< katex >}} \|x\| {{< /katex >}} (norms are treated systematically in Lecture 3), is the square root of the inner product of \\( x \\) with itself:

{{< katex display >}}
\|x\| = \sqrt{x^* x} = \left( \sum_{i=1}^{m} |x_i|^2 \right)^{1/2}. \tag{2.2}
{{< /katex >}}

The cosine of the angle \\( \alpha \\) between \\( x \\) and \\( y \\) can also be written with the inner product:

{{< katex display >}}
\cos \alpha = \frac{x^* y}{\|x\| \, \|y\|}. \tag{2.3}
{{< /katex >}}

For geometric interpretations like this one, think of the vectors as real. The interpretations usually carry over to the complex case in some form.

The inner product is *bilinear*, meaning linear in each vector separately:

{{< katex display >}}
\begin{aligned}
(x_1 + x_2)^* y &= x_1^* y + x_2^* y, \\
x^* (y_1 + y_2) &= x^* y_1 + x^* y_2, \\
(\alpha x)^* (\beta y) &= \bar{\alpha} \beta \, x^* y.
\end{aligned}
{{< /katex >}}

We will also use constantly the fact that for any matrices or vectors \\( A \\) and \\( B \\) of compatible dimensions,

{{< katex display >}}
(AB)^* = B^* A^*. \tag{2.4}
{{< /katex >}}

This parallels the formula for products of invertible square matrices,

{{< katex display >}}
(AB)^{-1} = B^{-1} A^{-1}. \tag{2.5}
{{< /katex >}}

The notation {{< katex >}} A^{-*} {{< /katex >}} is shorthand for {{< katex >}} (A^*)^{-1} {{< /katex >}} or {{< katex >}} (A^{-1})^* {{< /katex >}}. These are equal, as we can check by applying (2.4) with {{< katex >}} B = A^{-1} {{< /katex >}}.

## Orthogonal Vectors

Two vectors \\( x \\) and \\( y \\) are *orthogonal* if {{< katex >}} x^* y = 0 {{< /katex >}}. For real vectors this means they lie at right angles in {{< katex >}} \mathbb{R}^m {{< /katex >}}. Two sets of vectors \\( X \\) and \\( Y \\) are orthogonal ("\\( X \\) is orthogonal to \\( Y \\)") if every \\( x \in X \\) is orthogonal to every \\( y \in Y \\).

A set of nonzero vectors \\( S \\) is *orthogonal* if its elements are pairwise orthogonal: for \\( x, y \in S \\), {{< katex >}} x \ne y \Rightarrow x^* y = 0 {{< /katex >}}. A set \\( S \\) is *orthonormal* if it is orthogonal and in addition every \\( x \in S \\) has {{< katex >}} \|x\| = 1 {{< /katex >}}.

> **Theorem 2.1**
>
> The vectors in an orthogonal set \\( S \\) are linearly independent.

> **Proof**
>
> If the vectors in \\( S \\) are not independent, then some {{< katex >}} v_k \in S {{< /katex >}} can be written as a linear combination of other members {{< katex >}} v_1, \dots, v_n \in S {{< /katex >}},
>
> {{< katex display >}} v_k = \sum_{\substack{i=1 \\ i \ne k}}^{n} c_i v_i. {{< /katex >}}
>
> Since {{< katex >}} v_k \ne 0 {{< /katex >}}, we have {{< katex >}} v_k^* v_k = \|v_k\|^2 > 0 {{< /katex >}}. But bilinearity of the inner product and orthogonality of \\( S \\) give
>
> {{< katex display >}} v_k^* v_k = \sum_{\substack{i=1 \\ i \ne k}}^{n} c_i v_k^* v_i = 0, {{< /katex >}}
>
> which contradicts the assumption that the vectors in \\( S \\) are nonzero.

As a corollary, if an orthogonal set {{< katex >}} S \subseteq \mathbb{C}^m {{< /katex >}} contains \\( m \\) vectors, then it is a basis for {{< katex >}} \mathbb{C}^m {{< /katex >}}.

## Components of a Vector

The most important thing inner products and orthogonality give us is a way to decompose arbitrary vectors into orthogonal components.

Suppose {{< katex >}} \{q_1, q_2, \dots, q_n\} {{< /katex >}} is an orthonormal set and \\( v \\) is an arbitrary vector. Each {{< katex >}} q_j^* v {{< /katex >}} is a scalar. Using these scalars as coordinates in an expansion, the vector

{{< katex display >}}
r = v - (q_1^* v) q_1 - (q_2^* v) q_2 - \cdots - (q_n^* v) q_n \tag{2.6}
{{< /katex >}}

is orthogonal to {{< katex >}} \{q_1, q_2, \dots, q_n\} {{< /katex >}}. To verify, compute {{< katex >}} q_i^* r {{< /katex >}}:

{{< katex display >}}
q_i^* r = q_i^* v - (q_1^* v)(q_i^* q_1) - \cdots - (q_n^* v)(q_i^* q_n).
{{< /katex >}}

Since {{< katex >}} q_i^* q_j = 0 {{< /katex >}} for \\( i \ne j \\), the sum collapses to

{{< katex display >}}
q_i^* r = q_i^* v - (q_i^* v)(q_i^* q_i) = 0.
{{< /katex >}}

So \\( v \\) splits into \\( n + 1 \\) orthogonal components:

{{< katex display >}}
v = r + \sum_{i=1}^{n} (q_i^* v) q_i = r + \sum_{i=1}^{n} (q_i q_i^*) v. \tag{2.7}
{{< /katex >}}

Here \\( r \\) is the part of \\( v \\) orthogonal to the set {{< katex >}} \{q_1, q_2, \dots, q_n\} {{< /katex >}}, equivalently to the subspace it spans, and {{< katex >}} (q_i^* v) q_i {{< /katex >}} is the part of \\( v \\) in the direction of {{< katex >}} q_i {{< /katex >}}.

If {{< katex >}} \{q_i\} {{< /katex >}} is a basis for {{< katex >}} \mathbb{C}^m {{< /katex >}}, then \\( n = m \\) and \\( r \\) must be zero, so \\( v \\) is completely decomposed into \\( m \\) orthogonal components along the {{< katex >}} q_i {{< /katex >}}:

{{< katex display >}}
v = \sum_{i=1}^{m} (q_i^* v) q_i = \sum_{i=1}^{m} (q_i q_i^*) v. \tag{2.8}
{{< /katex >}}

Both (2.7) and (2.8) are written two ways, and the two forms read differently even though they are equal. With {{< katex >}} (q_i^* v) q_i {{< /katex >}}, we see \\( v \\) as a sum of coefficients {{< katex >}} q_i^* v {{< /katex >}} times vectors {{< katex >}} q_i {{< /katex >}}. With {{< katex >}} (q_i q_i^*) v {{< /katex >}}, we see \\( v \\) as a sum of orthogonal projections of \\( v \\) onto the directions {{< katex >}} q_i {{< /katex >}}. The \\( i \\)th projection is carried out by the rank-one matrix {{< katex >}} q_i q_i^* {{< /katex >}}. Projections are the subject of Lecture 6.

## Unitary Matrices

A square matrix {{< katex >}} Q \in \mathbb{C}^{m \times m} {{< /katex >}} is *unitary* (in the real case, also *orthogonal*) if {{< katex >}} Q^* = Q^{-1} {{< /katex >}}, i.e., if {{< katex >}} Q^* Q = I {{< /katex >}}. In terms of the columns of \\( Q \\), this product is

{{< katex display >}}
\left[ \begin{array}{c} q_1^* \\ \hline q_2^* \\ \hline \vdots \\ \hline q_m^* \end{array} \right]
\left[ \begin{array}{c|c|c|c} & & & \\ q_1 & q_2 & \cdots & q_m \\ & & & \end{array} \right]
=
\begin{bmatrix} 1 & & & \\ & 1 & & \\ & & \ddots & \\ & & & 1 \end{bmatrix}.
{{< /katex >}}

In other words {{< katex >}} q_i^* q_j = \delta_{ij} {{< /katex >}}, and the columns of a unitary matrix \\( Q \\) form an orthonormal basis of {{< katex >}} \mathbb{C}^m {{< /katex >}}. The symbol {{< katex >}} \delta_{ij} {{< /katex >}} is the *Kronecker delta*, equal to 1 if \\( i = j \\) and 0 if \\( i \ne j \\).

## Multiplication by a Unitary Matrix

Lecture 1 gave interpretations of \\( Ax \\) and {{< katex >}} A^{-1} b {{< /katex >}}. When \\( A \\) is a unitary matrix \\( Q \\), these become \\( Qx \\) and {{< katex >}} Q^* b {{< /katex >}}, and the same interpretations hold. \\( Qx \\) is the linear combination of the columns of \\( Q \\) with coefficients \\( x \\). Conversely,

> {{< katex >}} Q^* b {{< /katex >}} is the vector of coefficients of the expansion of \\( b \\) in the basis of columns of \\( Q \\).

The picture is the one from Lecture 1 with {{< katex >}} Q^* {{< /katex >}} in place of {{< katex >}} A^{-1} {{< /katex >}}:

<p align="center"> <img alt="Change of basis: multiplication by the adjoint of Q and by Q" src="/r/img/amath584/lec02-change-of-basis-unitary.svg" width="75%" /> </p>

<p align="center"><em>Multiplication by {{< katex >}} Q^* {{< /katex >}} converts the coefficients of {{< katex >}} b {{< /katex >}} in {{< katex >}} \{e_1, \dots, e_m\} {{< /katex >}} to its coefficients in {{< katex >}} \{q_1, \dots, q_m\} {{< /katex >}}, and multiplication by {{< katex >}} Q {{< /katex >}} converts back.</em></p>

Multiplication by a unitary matrix or its adjoint preserves geometric structure in the Euclidean sense, because inner products are preserved. For unitary \\( Q \\),

{{< katex display >}}
(Qx)^* (Qy) = x^* y, \tag{2.9}
{{< /katex >}}

which follows from (2.4). Invariance of inner products means angles between vectors are preserved, and so are lengths:

{{< katex display >}}
\|Qx\| = \|x\|. \tag{2.10}
{{< /katex >}}

In the real case, multiplication by an orthogonal matrix \\( Q \\) is a rigid rotation (if {{< katex >}} \det Q = 1 {{< /katex >}}) or a reflection (if {{< katex >}} \det Q = -1 {{< /katex >}}) of the vector space.
