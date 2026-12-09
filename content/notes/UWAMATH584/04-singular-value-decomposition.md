---
title: "The Singular Value Decomposition"
weight: 40
---

# The Singular Value Decomposition

The singular value decomposition (SVD) is a matrix factorization that appears as a step in many algorithms. It is just as important as a conceptual tool: many problems of linear algebra become clearer once we ask what happens if we take the SVD.

## A Geometric Observation

The SVD is motivated by a geometric fact:

> The image of the unit sphere under any \\( m \times n \\) matrix is a hyperellipse.

The SVD applies to real and complex matrices alike, but for the geometric picture we assume the matrix is real.

A *hyperellipse* is the \\( m \\)-dimensional generalization of an ellipse. We can define a hyperellipse in {{< katex >}} \mathbb{R}^m {{< /katex >}} as the surface obtained by stretching the unit sphere in {{< katex >}} \mathbb{R}^m {{< /katex >}} by some factors {{< katex >}} \sigma_1, \dots, \sigma_m {{< /katex >}} (possibly zero) in some orthogonal directions {{< katex >}} u_1, \dots, u_m \in \mathbb{R}^m {{< /katex >}}. We take the {{< katex >}} u_i {{< /katex >}} to be unit vectors, {{< katex >}} \|u_i\|_2 = 1 {{< /katex >}}. The vectors {{< katex >}} \{\sigma_i u_i\} {{< /katex >}} are the *principal semiaxes* of the hyperellipse, with lengths {{< katex >}} \sigma_1, \dots, \sigma_m {{< /katex >}}. If \\( A \\) has rank \\( r \\), exactly \\( r \\) of the lengths {{< katex >}} \sigma_i {{< /katex >}} turn out to be nonzero; in particular, if \\( m \ge n \\), at most \\( n \\) of them are nonzero.

By "unit sphere" we mean the usual Euclidean sphere in \\( n \\)-space, i.e., the unit sphere in the 2-norm, which we call \\( S \\). The claim is that \\( AS \\), the image of \\( S \\) under \\( A \\), is a hyperellipse in the sense above. This is not obvious. We assume it for now and prove it later, once it has been restated in the language of linear algebra.

<p align="center"> <img alt="Figure 4.1: the unit circle S and its image AS, an ellipse, for a 2 by 2 matrix" src="/r/img/amath584/fig04-1-svd-2x2.svg" /> </p>

<p align="center"><em>Figure 4.1. The {{< katex >}} 2 \times 2 {{< /katex >}} case. The unit circle {{< katex >}} S {{< /katex >}} is mapped to the ellipse {{< katex >}} AS {{< /katex >}}; the orthogonal unit vectors {{< katex >}} v_1, v_2 {{< /katex >}} are mapped to its principal semiaxes {{< katex >}} \sigma_1 u_1 {{< /katex >}} and {{< katex >}} \sigma_2 u_2 {{< /katex >}}.</em></p>

Let \\( S \\) be the unit sphere in {{< katex >}} \mathbb{R}^n {{< /katex >}} and take any {{< katex >}} A \in \mathbb{R}^{m \times n} {{< /katex >}} with \\( m \ge n \\). For now suppose \\( A \\) has full rank \\( n \\). The image \\( AS \\) is a hyperellipse in {{< katex >}} \mathbb{R}^m {{< /katex >}}, and we define three things from its shape.

- The \\( n \\) *singular values* of \\( A \\) are the lengths of the \\( n \\) principal semiaxes of \\( AS \\), written {{< katex >}} \sigma_1, \sigma_2, \dots, \sigma_n {{< /katex >}}. By convention they are numbered in descending order, {{< katex >}} \sigma_1 \ge \sigma_2 \ge \cdots \ge \sigma_n > 0 {{< /katex >}}.
- The \\( n \\) *left singular vectors* of \\( A \\) are the unit vectors {{< katex >}} \{u_1, u_2, \dots, u_n\} {{< /katex >}} in the directions of the principal semiaxes of \\( AS \\), numbered to match the singular values. So {{< katex >}} \sigma_i u_i {{< /katex >}} is the \\( i \\)th largest principal semiaxis of \\( AS \\).
- The \\( n \\) *right singular vectors* of \\( A \\) are the unit vectors {{< katex >}} \{v_1, v_2, \dots, v_n\} \in S {{< /katex >}} that are the preimages of the principal semiaxes of \\( AS \\), numbered so that {{< katex >}} A v_j = \sigma_j u_j {{< /katex >}}.

The names "left" and "right" come from the positions of the factors \\( U \\) and \\( V \\) in (4.2) and (4.3) below. They are awkward, because in a sketch like Figure 4.1 the left singular vectors live in the space drawn on the right, and the right singular vectors in the space drawn on the left.

## Reduced SVD

The equations relating right singular vectors {{< katex >}} \{v_j\} {{< /katex >}} and left singular vectors {{< katex >}} \{u_j\} {{< /katex >}} are

{{< katex display >}}
A v_j = \sigma_j u_j, \qquad 1 \le j \le n. \tag{4.1}
{{< /katex >}}

Stacked as columns, this collection of vector equations is a matrix equation,

{{< katex display >}}
\begin{bmatrix} \\ \\ \quad A \quad \\ \\ \\ \end{bmatrix}
\left[ \begin{array}{c|c|c|c} & & & \\ v_1 & v_2 & \cdots & v_n \\ & & & \end{array} \right]
=
\left[ \begin{array}{c|c|c|c} & & & \\ & & & \\ u_1 & u_2 & \cdots & u_n \\ & & & \\ & & & \end{array} \right]
\begin{bmatrix} \sigma_1 & & & \\ & \sigma_2 & & \\ & & \ddots & \\ & & & \sigma_n \end{bmatrix},
{{< /katex >}}

or more compactly {{< katex >}} AV = \hat{U} \hat{\Sigma} {{< /katex >}}. Here

- {{< katex >}} \hat{\Sigma} {{< /katex >}} is an \\( n \times n \\) diagonal matrix with positive real entries (since \\( A \\) was assumed to have full rank \\( n \\)),
- {{< katex >}} \hat{U} {{< /katex >}} is an \\( m \times n \\) matrix with orthonormal columns,
- \\( V \\) is an \\( n \times n \\) matrix with orthonormal columns.

So \\( V \\) is unitary, and multiplying on the right by its inverse {{< katex >}} V^* {{< /katex >}} gives

{{< katex display >}}
A = \hat{U} \hat{\Sigma} V^*. \tag{4.2}
{{< /katex >}}

This factorization is a *reduced singular value decomposition*, or *reduced SVD*, of \\( A \\). For \\( m \ge n \\) the shapes of the factors are:

<p align="center"> <img alt="Shapes of the factors in the reduced SVD" src="/r/img/amath584/lec04-reduced-svd.svg" width="55%" /> </p>

<p align="center"><em>Reduced SVD ({{< katex >}} m \ge n {{< /katex >}}): {{< katex >}} A {{< /katex >}} and {{< katex >}} \hat{U} {{< /katex >}} are {{< katex >}} m \times n {{< /katex >}}; {{< katex >}} \hat{\Sigma} {{< /katex >}} (diagonal) and {{< katex >}} V^* {{< /katex >}} are {{< katex >}} n \times n {{< /katex >}}.</em></p>

## Full SVD

In most applications the SVD is used in the reduced form (4.2), but textbooks usually formulate it differently. The word "reduced" and the hats on \\( U \\) and \\( \Sigma \\) distinguish (4.2) from the more standard "full" SVD. The book keeps this reduced-versus-full terminology and the hat notation throughout, and makes the same distinction for QR factorizations.

The idea: the columns of {{< katex >}} \hat{U} {{< /katex >}} are \\( n \\) orthonormal vectors in the \\( m \\)-dimensional space {{< katex >}} \mathbb{C}^m {{< /katex >}}. Unless \\( m = n \\), they do not form a basis of {{< katex >}} \mathbb{C}^m {{< /katex >}} and {{< katex >}} \hat{U} {{< /katex >}} is not unitary. By adjoining \\( m - n \\) additional orthonormal columns, chosen arbitrarily, we extend {{< katex >}} \hat{U} {{< /katex >}} to a unitary matrix \\( U \\).

If {{< katex >}} \hat{U} {{< /katex >}} is replaced by \\( U \\) in (4.2), then {{< katex >}} \hat{\Sigma} {{< /katex >}} has to change too. For the product to stay the same, the last \\( m - n \\) columns of \\( U \\) must be multiplied by zero. So let \\( \Sigma \\) be the \\( m \times n \\) matrix with {{< katex >}} \hat{\Sigma} {{< /katex >}} in the upper \\( n \times n \\) block and \\( m - n \\) rows of zeros below. This gives the *full SVD* of \\( A \\):

{{< katex display >}}
A = U \Sigma V^*. \tag{4.3}
{{< /katex >}}

Here \\( U \\) is \\( m \times m \\) and unitary, \\( V \\) is \\( n \times n \\) and unitary, and \\( \Sigma \\) is \\( m \times n \\) and diagonal with positive real entries.

<p align="center"> <img alt="Shapes of the factors in the full SVD, with the silent columns and rows outlined" src="/r/img/amath584/lec04-full-svd.svg" width="60%" /> </p>

<p align="center"><em>Full SVD ({{< katex >}} m \ge n {{< /katex >}}): {{< katex >}} U {{< /katex >}} is {{< katex >}} m \times m {{< /katex >}} and {{< katex >}} \Sigma {{< /katex >}} is {{< katex >}} m \times n {{< /katex >}}. The dashed outlines mark the "silent" columns of {{< katex >}} U {{< /katex >}} and rows of {{< katex >}} \Sigma {{< /katex >}} that are discarded in passing from (4.3) to (4.2).</em></p>

### Rank-deficient matrices

With the full SVD in hand we can drop the assumption that \\( A \\) has full rank. If \\( A \\) is rank-deficient, (4.3) is still the right factorization. What changes is that only \\( r \\), not \\( n \\), of the left singular vectors are determined by the geometry of the hyperellipse. To build the unitary \\( U \\) we add \\( m - r \\) arbitrary orthonormal columns instead of \\( m - n \\). The matrix \\( V \\) also needs \\( n - r \\) arbitrary orthonormal columns to extend the \\( r \\) columns determined by the geometry. And \\( \Sigma \\) now has \\( r \\) positive diagonal entries, with the remaining \\( n - r \\) equal to zero.

The reduced SVD (4.2) also makes sense for matrices of less than full rank. We can take {{< katex >}} \hat{U} {{< /katex >}} to be \\( m \times n \\) with {{< katex >}} \hat{\Sigma} {{< /katex >}} of dimensions \\( n \times n \\) with some zeros on the diagonal, or compress further so that {{< katex >}} \hat{U} {{< /katex >}} is \\( m \times r \\) and {{< katex >}} \hat{\Sigma} {{< /katex >}} is \\( r \times r \\) and strictly positive on the diagonal.

## Formal Definition

Let \\( m \\) and \\( n \\) be arbitrary; we do not require \\( m \ge n \\). Given {{< katex >}} A \in \mathbb{C}^{m \times n} {{< /katex >}}, not necessarily of full rank, a *singular value decomposition* (SVD) of \\( A \\) is a factorization

{{< katex display >}}
A = U \Sigma V^* \tag{4.4}
{{< /katex >}}

where

{{< katex display >}}
\begin{aligned}
U \in \mathbb{C}^{m \times m} \quad &\text{is unitary,} \\
V \in \mathbb{C}^{n \times n} \quad &\text{is unitary,} \\
\Sigma \in \mathbb{R}^{m \times n} \quad &\text{is diagonal.}
\end{aligned}
{{< /katex >}}

In addition, the diagonal entries {{< katex >}} \sigma_j {{< /katex >}} of \\( \Sigma \\) are assumed nonnegative and in nonincreasing order: {{< katex >}} \sigma_1 \ge \sigma_2 \ge \cdots \ge \sigma_p \ge 0 {{< /katex >}}, where {{< katex >}} p = \min(m, n) {{< /katex >}}.

The diagonal matrix \\( \Sigma \\) has the same shape as \\( A \\) even when \\( A \\) is not square, while \\( U \\) and \\( V \\) are always square unitary matrices.

It is clear that the image of the unit sphere in {{< katex >}} \mathbb{R}^n {{< /katex >}} under a map {{< katex >}} A = U \Sigma V^* {{< /katex >}} must be a hyperellipse in {{< katex >}} \mathbb{R}^m {{< /katex >}}, by taking the three factors one at a time:

1. the unitary map {{< katex >}} V^* {{< /katex >}} preserves the sphere,
2. the diagonal matrix \\( \Sigma \\) stretches the sphere into a hyperellipse aligned with the canonical basis,
3. the unitary map \\( U \\) rotates or reflects the hyperellipse without changing its shape.

So if we can prove every matrix has an SVD, we will have proved the geometric claim that opened the lecture.

## Existence and Uniqueness

> **Theorem 4.1**
>
> Every matrix {{< katex >}} A \in \mathbb{C}^{m \times n} {{< /katex >}} has a singular value decomposition (4.4). Furthermore, the singular values {{< katex >}} \{\sigma_j\} {{< /katex >}} are uniquely determined, and, if \\( A \\) is square and the {{< katex >}} \sigma_j {{< /katex >}} are distinct, the left and right singular vectors {{< katex >}} \{u_j\} {{< /katex >}} and {{< katex >}} \{v_j\} {{< /katex >}} are uniquely determined up to complex signs (i.e., complex scalar factors of absolute value 1).

> **Proof (existence)**
>
> We isolate the direction of the largest action of \\( A \\), then use induction on the dimension of \\( A \\).
>
> Set {{< katex >}} \sigma_1 = \|A\|_2 {{< /katex >}}. By a compactness argument, there are vectors {{< katex >}} v_1 \in \mathbb{C}^n {{< /katex >}} and {{< katex >}} u_1 \in \mathbb{C}^m {{< /katex >}} with {{< katex >}} \|v_1\|_2 = \|u_1\|_2 = 1 {{< /katex >}} and {{< katex >}} A v_1 = \sigma_1 u_1 {{< /katex >}}. Extend {{< katex >}} v_1 {{< /katex >}} to an orthonormal basis {{< katex >}} \{v_j\} {{< /katex >}} of {{< katex >}} \mathbb{C}^n {{< /katex >}} and {{< katex >}} u_1 {{< /katex >}} to an orthonormal basis {{< katex >}} \{u_j\} {{< /katex >}} of {{< katex >}} \mathbb{C}^m {{< /katex >}}, in any way, and let {{< katex >}} U_1 {{< /katex >}} and {{< katex >}} V_1 {{< /katex >}} be the unitary matrices with columns {{< katex >}} u_j {{< /katex >}} and {{< katex >}} v_j {{< /katex >}}. Then
>
> {{< katex display >}} U_1^* A V_1 = S = \begin{bmatrix} \sigma_1 & w^* \\ 0 & B \end{bmatrix}, \tag{4.5} {{< /katex >}}
>
> where \\( 0 \\) is a column vector of dimension \\( m - 1 \\), {{< katex >}} w^* {{< /katex >}} is a row vector of dimension \\( n - 1 \\), and \\( B \\) has dimensions \\( (m-1) \times (n-1) \\). (The first column is {{< katex >}} U_1^* A v_1 = \sigma_1 U_1^* u_1 = \sigma_1 e_1 {{< /katex >}}.) Furthermore,
>
> {{< katex display >}} \left\| \begin{bmatrix} \sigma_1 & w^* \\ 0 & B \end{bmatrix} \begin{bmatrix} \sigma_1 \\ w \end{bmatrix} \right\|_2 \ge \sigma_1^2 + w^* w = (\sigma_1^2 + w^* w)^{1/2} \left\| \begin{bmatrix} \sigma_1 \\ w \end{bmatrix} \right\|_2, {{< /katex >}}
>
> which implies {{< katex >}} \|S\|_2 \ge (\sigma_1^2 + w^* w)^{1/2} {{< /katex >}}. Since {{< katex >}} U_1 {{< /katex >}} and {{< katex >}} V_1 {{< /katex >}} are unitary, {{< katex >}} \|S\|_2 = \|A\|_2 = \sigma_1 {{< /katex >}}, so \\( w = 0 \\).
>
> If \\( n = 1 \\) or \\( m = 1 \\), we are done. Otherwise, the submatrix \\( B \\) describes the action of \\( A \\) on the subspace orthogonal to {{< katex >}} v_1 {{< /katex >}}. By the induction hypothesis, \\( B \\) has an SVD {{< katex >}} B = U_2 \Sigma_2 V_2^* {{< /katex >}}. Then
>
> {{< katex display >}} A = U_1 \begin{bmatrix} 1 & 0 \\ 0 & U_2 \end{bmatrix} \begin{bmatrix} \sigma_1 & 0 \\ 0 & \Sigma_2 \end{bmatrix} \begin{bmatrix} 1 & 0 \\ 0 & V_2 \end{bmatrix}^* V_1^* {{< /katex >}}
>
> is an SVD of \\( A \\), which completes the proof of existence.

> **Proof (uniqueness)**
>
> Geometrically the claim is straightforward: if the semiaxis lengths of a hyperellipse are distinct, then the semiaxes themselves are determined by the geometry, up to signs.
>
> Algebraically, first note that {{< katex >}} \sigma_1 {{< /katex >}} is uniquely determined by the condition that it equals {{< katex >}} \|A\|_2 {{< /katex >}}, which follows from (4.4). Now suppose that in addition to {{< katex >}} v_1 {{< /katex >}} there is another linearly independent vector \\( w \\) with {{< katex >}} \|w\|_2 = 1 {{< /katex >}} and {{< katex >}} \|Aw\|_2 = \sigma_1 {{< /katex >}}. Define a unit vector {{< katex >}} v_2 {{< /katex >}}, orthogonal to {{< katex >}} v_1 {{< /katex >}}, as a linear combination of {{< katex >}} v_1 {{< /katex >}} and \\( w \\):
>
> {{< katex display >}} v_2 = \frac{w - (v_1^* w) v_1}{\| w - (v_1^* w) v_1 \|_2}. {{< /katex >}}
>
> Since {{< katex >}} \|A\|_2 = \sigma_1 {{< /katex >}}, we have {{< katex >}} \|A v_2\|_2 \le \sigma_1 {{< /katex >}}. This must be an equality, since otherwise, writing {{< katex >}} w = v_1 c + v_2 s {{< /katex >}} for constants \\( c \\) and \\( s \\) with {{< katex >}} |c|^2 + |s|^2 = 1 {{< /katex >}}, we would have {{< katex >}} \|Aw\|_2 < \sigma_1 {{< /katex >}}. So {{< katex >}} v_2 {{< /katex >}} is a second right singular vector of \\( A \\) corresponding to the singular value {{< katex >}} \sigma_1 {{< /katex >}}. It leads to a vector \\( y \\) (the last \\( n - 1 \\) components of {{< katex >}} V_1^* v_2 {{< /katex >}}) with {{< katex >}} \|y\|_2 = 1 {{< /katex >}} and {{< katex >}} \|By\|_2 = \sigma_1 {{< /katex >}}. We conclude that if the singular vector {{< katex >}} v_1 {{< /katex >}} is not unique, then the corresponding singular value {{< katex >}} \sigma_1 {{< /katex >}} is not simple.
>
> To finish, once {{< katex >}} \sigma_1 {{< /katex >}}, {{< katex >}} v_1 {{< /katex >}}, and {{< katex >}} u_1 {{< /katex >}} are determined, the remainder of the SVD is determined by the action of \\( A \\) on the space orthogonal to {{< katex >}} v_1 {{< /katex >}}. Since {{< katex >}} v_1 {{< /katex >}} is unique up to sign, this orthogonal space is uniquely defined, and uniqueness of the remaining singular values and vectors follows by induction.
