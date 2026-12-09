---
title: "Matrix-Vector Multiplication"
weight: 10
---

# Matrix-Vector Multiplication

The formula for a matrix-vector product is familiar. The point here is a particular way of reading it: if {{< katex >}} b = Ax {{< /katex >}}, then \\( b \\) is a linear combination of the columns of \\( A \\). Almost everything else in these notes leans on that interpretation.

## Familiar Definitions

Let \\( x \\) be an \\( n \\)-dimensional column vector and \\( A \\) an \\( m \times n \\) matrix (\\( m \\) rows, \\( n \\) columns). The product {{< katex >}} b = Ax {{< /katex >}} is the \\( m \\)-dimensional column vector with entries

{{< katex display >}}
b_i = \sum_{j=1}^{n} a_{ij} x_j, \qquad i = 1, \dots, m. \tag{1.1}
{{< /katex >}}

Here {{< katex >}} b_i {{< /katex >}} is the \\( i \\)th entry of \\( b \\), {{< katex >}} a_{ij} {{< /katex >}} is the \\( i, j \\) entry of \\( A \\) (row \\( i \\), column \\( j \\)), and {{< katex >}} x_j {{< /katex >}} is the \\( j \\)th entry of \\( x \\). Unless stated otherwise, all quantities are complex: the space of \\( m \\)-vectors is {{< katex >}} \mathbb{C}^m {{< /katex >}} and the space of \\( m \times n \\) matrices is {{< katex >}} \mathbb{C}^{m \times n} {{< /katex >}}.

The map {{< katex >}} x \mapsto Ax {{< /katex >}} is *linear*: for any {{< katex >}} x, y \in \mathbb{C}^n {{< /katex >}} and any {{< katex >}} \alpha \in \mathbb{C} {{< /katex >}},

{{< katex display >}}
\begin{aligned}
A(x + y) &= Ax + Ay, \\
A(\alpha x) &= \alpha A x.
\end{aligned}
{{< /katex >}}

Conversely, every linear map from {{< katex >}} \mathbb{C}^n {{< /katex >}} to {{< katex >}} \mathbb{C}^m {{< /katex >}} can be written as multiplication by an \\( m \times n \\) matrix.

## A Matrix Times a Vector

Let {{< katex >}} a_j {{< /katex >}} denote the \\( j \\)th column of \\( A \\), an \\( m \\)-vector. Then (1.1) can be rewritten as

{{< katex display >}}
b = Ax = \sum_{j=1}^{n} x_j a_j. \tag{1.2}
{{< /katex >}}

Schematically,

{{< katex display >}}
\begin{bmatrix} \\ b \\ \\ \end{bmatrix}
=
\left[ \begin{array}{c|c|c|c} & & & \\ a_1 & a_2 & \cdots & a_n \\ & & & \end{array} \right]
\begin{bmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{bmatrix}
=
x_1 \begin{bmatrix} \\ a_1 \\ \\ \end{bmatrix}
+ x_2 \begin{bmatrix} \\ a_2 \\ \\ \end{bmatrix}
+ \cdots
+ x_n \begin{bmatrix} \\ a_n \\ \\ \end{bmatrix}.
{{< /katex >}}

Going from (1.1) to (1.2) is only a change of notation, but (1.2) is the form to keep in mind: \\( b \\) is a linear combination of the columns {{< katex >}} a_j {{< /katex >}}, with the entries of \\( x \\) as coefficients.

One way to summarize the two views: we usually read {{< katex >}} Ax = b {{< /katex >}} as "\\( A \\) acts on \\( x \\) to produce \\( b \\)". Formula (1.2) suggests instead that \\( x \\) acts on \\( A \\) to produce \\( b \\).

### Example 1.1: Vandermonde Matrix

Fix a sequence of numbers {{< katex >}} \{x_1, x_2, \dots, x_m\} {{< /katex >}}. If \\( p \\) and \\( q \\) are polynomials of degree \\( < n \\) and \\( \alpha \\) is a scalar, then \\( p + q \\) and \\( \alpha p \\) are also polynomials of degree \\( < n \\), and their values at the points {{< katex >}} x_i {{< /katex >}} satisfy

{{< katex display >}}
\begin{aligned}
(p + q)(x_i) &= p(x_i) + q(x_i), \\
(\alpha p)(x_i) &= \alpha (p(x_i)).
\end{aligned}
{{< /katex >}}

So the map from the vector of coefficients of a polynomial \\( p \\) of degree \\( < n \\) to the vector {{< katex >}} (p(x_1), p(x_2), \dots, p(x_m)) {{< /katex >}} of sampled values is linear, and therefore is multiplication by some matrix. That matrix is the \\( m \times n \\) *Vandermonde matrix*

{{< katex display >}}
A = \begin{bmatrix}
1 & x_1 & x_1^2 & \cdots & x_1^{n-1} \\
1 & x_2 & x_2^2 & \cdots & x_2^{n-1} \\
\vdots & \vdots & \vdots & & \vdots \\
1 & x_m & x_m^2 & \cdots & x_m^{n-1}
\end{bmatrix}.
{{< /katex >}}

If \\( c \\) is the column vector of coefficients of \\( p \\),

{{< katex display >}}
c = \begin{bmatrix} c_0 \\ c_1 \\ c_2 \\ \vdots \\ c_{n-1} \end{bmatrix},
\qquad
p(x) = c_0 + c_1 x + c_2 x^2 + \cdots + c_{n-1} x^{n-1},
{{< /katex >}}

then \\( Ac \\) gives the sampled values: for each \\( i \\) from 1 to \\( m \\),

{{< katex display >}}
(Ac)_i = c_0 + c_1 x_i + c_2 x_i^2 + \cdots + c_{n-1} x_i^{n-1} = p(x_i). \tag{1.3}
{{< /katex >}}

We do not have to think of \\( Ac \\) as \\( m \\) separate scalar sums as in (1.1). Each column of \\( A \\) is a sampled monomial,

{{< katex display >}}
A = \left[ \begin{array}{c|c|c|c|c} & & & & \\ 1 & x & x^2 & \cdots & x^{n-1} \\ & & & & \end{array} \right], \tag{1.4}
{{< /katex >}}

and \\( Ac \\) is a single vector sum of the form (1.2) that gives a linear combination of these monomials all at once:

{{< katex display >}}
Ac = c_0 + c_1 x + c_2 x^2 + \cdots + c_{n-1} x^{n-1} = p(x).
{{< /katex >}}

The rest of this lecture reviews basic linear algebra from the point of view of (1.2).

## A Matrix Times a Matrix

For a matrix-matrix product \\( B = AC \\), each column of \\( B \\) is a linear combination of the columns of \\( A \\). To see this, start from the usual formula. If \\( A \\) is \\( \ell \times m \\) and \\( C \\) is \\( m \times n \\), then \\( B \\) is \\( \ell \times n \\) with entries

{{< katex display >}}
b_{ij} = \sum_{k=1}^{m} a_{ik} c_{kj}. \tag{1.5}
{{< /katex >}}

In terms of columns the product is

{{< katex display >}}
\left[ \begin{array}{c|c|c|c} & & & \\ b_1 & b_2 & \cdots & b_n \\ & & & \end{array} \right]
=
\left[ \begin{array}{c|c|c|c} & & & \\ a_1 & a_2 & \cdots & a_m \\ & & & \end{array} \right]
\left[ \begin{array}{c|c|c|c} c_1 & c_2 & \cdots & c_n \end{array} \right],
{{< /katex >}}

and (1.5) becomes

{{< katex display >}}
b_j = A c_j = \sum_{k=1}^{m} c_{kj} a_k. \tag{1.6}
{{< /katex >}}

So {{< katex >}} b_j {{< /katex >}} is a linear combination of the columns {{< katex >}} a_k {{< /katex >}} with coefficients {{< katex >}} c_{kj} {{< /katex >}}.

### Example 1.2: Outer Product

The *outer product* is the product of an \\( m \\)-dimensional column vector \\( u \\) with an \\( n \\)-dimensional row vector \\( v \\). The result is an \\( m \times n \\) matrix of rank 1:

{{< katex display >}}
\begin{bmatrix} \\ u \\ \\ \end{bmatrix}
\begin{bmatrix} v_1 & v_2 & \cdots & v_n \end{bmatrix}
=
\left[ \begin{array}{c|c|c|c} & & & \\ v_1 u & v_2 u & \cdots & v_n u \\ & & & \end{array} \right]
=
\begin{bmatrix}
v_1 u_1 & \cdots & v_n u_1 \\
\vdots & & \vdots \\
v_1 u_m & \cdots & v_n u_m
\end{bmatrix}.
{{< /katex >}}

Every column is a multiple of the same vector \\( u \\), and every row is a multiple of the same vector \\( v \\).

### Example 1.3

Consider \\( B = AR \\), where \\( R \\) is the upper-triangular \\( n \times n \\) matrix with entries {{< katex >}} r_{ij} = 1 {{< /katex >}} for \\( i \le j \\) and {{< katex >}} r_{ij} = 0 {{< /katex >}} for \\( i > j \\):

{{< katex display >}}
\left[ \begin{array}{c|c|c} & & \\ b_1 & \cdots & b_n \\ & & \end{array} \right]
=
\left[ \begin{array}{c|c|c} & & \\ a_1 & \cdots & a_n \\ & & \end{array} \right]
\begin{bmatrix} 1 & \cdots & 1 \\ & \ddots & \vdots \\ & & 1 \end{bmatrix}.
{{< /katex >}}

The column formula (1.6) gives

{{< katex display >}}
b_j = A r_j = \sum_{k=1}^{j} a_k. \tag{1.7}
{{< /katex >}}

The \\( j \\)th column of \\( B \\) is the sum of the first \\( j \\) columns of \\( A \\). The matrix \\( R \\) is a discrete analogue of an indefinite integral operator.

## Range and Nullspace

The *range* of a matrix \\( A \\), written {{< katex >}} \operatorname{range}(A) {{< /katex >}}, is the set of vectors that can be expressed as \\( Ax \\) for some \\( x \\). Formula (1.2) gives an immediate characterization.

> **Theorem 1.1**
>
> {{< katex >}} \operatorname{range}(A) {{< /katex >}} is the space spanned by the columns of \\( A \\).

> **Proof**
>
> By (1.2), any \\( Ax \\) is a linear combination of the columns of \\( A \\). Conversely, any vector \\( y \\) in the span of the columns can be written {{< katex >}} y = \sum_{j=1}^{n} x_j a_j {{< /katex >}}. Collecting the coefficients {{< katex >}} x_j {{< /katex >}} into a vector \\( x \\) gives \\( y = Ax \\), so \\( y \\) is in the range of \\( A \\).

Because of Theorem 1.1, the range of \\( A \\) is also called the *column space* of \\( A \\).

The *nullspace* of {{< katex >}} A \in \mathbb{C}^{m \times n} {{< /katex >}}, written {{< katex >}} \operatorname{null}(A) {{< /katex >}}, is the set of vectors \\( x \\) that satisfy \\( Ax = 0 \\), where \\( 0 \\) is the zero vector in {{< katex >}} \mathbb{C}^m {{< /katex >}}. The entries of each {{< katex >}} x \in \operatorname{null}(A) {{< /katex >}} are the coefficients of an expansion of zero as a linear combination of the columns of \\( A \\): {{< katex >}} 0 = x_1 a_1 + x_2 a_2 + \cdots + x_n a_n {{< /katex >}}.

## Rank

The *column rank* of a matrix is the dimension of its column space. The *row rank* is the dimension of the space spanned by its rows. Row rank always equals column rank (one proof is as a corollary of the SVD, Lectures 4 and 5), so we just call this number the *rank*.

An \\( m \times n \\) matrix of *full rank* is one with the largest possible rank, the lesser of \\( m \\) and \\( n \\). So a full-rank matrix with \\( m \ge n \\) has \\( n \\) linearly independent columns. Equivalently, the map it defines is one-to-one.

> **Theorem 1.2**
>
> A matrix {{< katex >}} A \in \mathbb{C}^{m \times n} {{< /katex >}} with \\( m \ge n \\) has full rank if and only if it maps no two distinct vectors to the same vector.

> **Proof**
>
> {{< katex >}} (\Longrightarrow) {{< /katex >}} If \\( A \\) has full rank, its columns are linearly independent, so they form a basis for {{< katex >}} \operatorname{range}(A) {{< /katex >}}. Every {{< katex >}} b \in \operatorname{range}(A) {{< /katex >}} then has a unique linear expansion in the columns of \\( A \\), and so by (1.2) a unique \\( x \\) with \\( b = Ax \\).
>
> {{< katex >}} (\Longleftarrow) {{< /katex >}} If \\( A \\) is not of full rank, its columns {{< katex >}} a_j {{< /katex >}} are dependent, so there is a nontrivial combination with {{< katex >}} \sum_{j=1}^{n} c_j a_j = 0 {{< /katex >}}. The nonzero vector \\( c \\) of coefficients satisfies \\( Ac = 0 \\). Then \\( A \\) maps distinct vectors to the same vector, since for any \\( x \\), {{< katex >}} Ax = A(x + c) {{< /katex >}}.

## Inverse

A *nonsingular* or *invertible* matrix is a square matrix of full rank. The \\( m \\) columns of a nonsingular \\( m \times m \\) matrix \\( A \\) form a basis for all of {{< katex >}} \mathbb{C}^m {{< /katex >}}, so any vector has a unique expansion in them. In particular the canonical unit vector {{< katex >}} e_j {{< /katex >}} (1 in the \\( j \\)th entry, zeros elsewhere) can be expanded:

{{< katex display >}}
e_j = \sum_{i=1}^{m} z_{ij} a_i. \tag{1.8}
{{< /katex >}}

Let \\( Z \\) be the matrix with entries {{< katex >}} z_{ij} {{< /katex >}}, and {{< katex >}} z_j {{< /katex >}} its \\( j \\)th column. Then (1.8) says {{< katex >}} e_j = A z_j {{< /katex >}}, which has the form (1.6). All \\( m \\) of these together read

{{< katex display >}}
\left[ \begin{array}{c|c|c} & & \\ e_1 & \cdots & e_m \\ & & \end{array} \right] = I = AZ,
{{< /katex >}}

where \\( I \\) is the \\( m \times m \\) *identity*. The matrix \\( Z \\) is the *inverse* of \\( A \\). Any square nonsingular matrix \\( A \\) has a unique inverse, written {{< katex >}} A^{-1} {{< /katex >}}, satisfying {{< katex >}} A A^{-1} = A^{-1} A = I {{< /katex >}}.

The following equivalent conditions for nonsingularity are standard; the book states them without proof. Condition (f) is taken up in Lecture 5.

> **Theorem 1.3**
>
> For {{< katex >}} A \in \mathbb{C}^{m \times m} {{< /katex >}}, the following conditions are equivalent:
>
> - (a) \\( A \\) has an inverse {{< katex >}} A^{-1} {{< /katex >}},
> - (b) {{< katex >}} \operatorname{rank}(A) = m {{< /katex >}},
> - (c) {{< katex >}} \operatorname{range}(A) = \mathbb{C}^m {{< /katex >}},
> - (d) {{< katex >}} \operatorname{null}(A) = \{0\} {{< /katex >}},
> - (e) 0 is not an eigenvalue of \\( A \\),
> - (f) 0 is not a singular value of \\( A \\),
> - (g) {{< katex >}} \det(A) \ne 0 {{< /katex >}}.

On (g): the determinant is convenient in theory but rarely plays a useful role in numerical algorithms.

## A Matrix Inverse Times a Vector

When we write {{< katex >}} x = A^{-1} b {{< /katex >}}, we should not think of \\( x \\) as the result of applying a matrix {{< katex >}} A^{-1} {{< /katex >}} to \\( b \\). It is the unique vector that satisfies \\( Ax = b \\). By (1.2), that means \\( x \\) holds the coefficients of the unique expansion of \\( b \\) in the basis of columns of \\( A \\):

> {{< katex >}} A^{-1} b {{< /katex >}} is the vector of coefficients of the expansion of \\( b \\) in the basis of columns of \\( A \\).

Multiplication by {{< katex >}} A^{-1} {{< /katex >}} is a *change of basis* operation:

<p align="center"> <img alt="Change of basis: multiplication by the inverse of A and by A" src="/r/img/amath584/lec01-change-of-basis.svg" width="75%" /> </p>

<p align="center"><em>Two descriptions of the same vector {{< katex >}} b {{< /katex >}}, and the multiplications that convert between them.</em></p>

The entries of \\( b \\) itself are its coefficients in {{< katex >}} \{e_1, \dots, e_m\} {{< /katex >}}, and the entries of {{< katex >}} A^{-1} b {{< /katex >}} are its coefficients in {{< katex >}} \{a_1, \dots, a_m\} {{< /katex >}}. Multiplying by {{< katex >}} A^{-1} {{< /katex >}} takes the first to the second, and multiplying by \\( A \\) takes the second back to the first.

There is some looseness in this language: "\\( b \\)" is used both for an \\( m \\)-tuple of numbers and for a point in an abstract vector space. The distinction is worth thinking through until it is comfortable.

## A Note on m and n

A rectangular matrix has dimensions \\( m \times n \\) by convention. For a square matrix the usual convention elsewhere is \\( n \times n \\), but this book generally uses \\( m \times m \\). The reason is that many algorithms look at rectangular submatrices formed from a subset of the columns of a square matrix. If the submatrix is to be \\( m \times n \\), the original has to be \\( m \times m \\).
