---
title: "Norms"
weight: 30
---

# Norms

Norms capture the notions of size and distance in a vector space. They are how we measure approximation and convergence throughout numerical linear algebra.

## Vector Norms

A *norm* is a function {{< katex >}} \| \cdot \| : \mathbb{C}^m \to \mathbb{R} {{< /katex >}} that assigns a real-valued length to each vector. To behave like a length, it must satisfy three conditions. For all vectors \\( x \\) and \\( y \\) and all scalars {{< katex >}} \alpha \in \mathbb{C} {{< /katex >}},

{{< katex display >}}
\begin{aligned}
&(1) \quad \|x\| \ge 0, \text{ and } \|x\| = 0 \text{ only if } x = 0, \\
&(2) \quad \|x + y\| \le \|x\| + \|y\|, \\
&(3) \quad \|\alpha x\| = |\alpha| \, \|x\|.
\end{aligned}
\tag{3.1}
{{< /katex >}}

In words: (1) a nonzero vector has positive norm, (2) the norm of a sum is at most the sum of the norms (the *triangle inequality*), and (3) scaling a vector scales its norm by the same amount.

In Lecture 2, {{< katex >}} \| \cdot \| {{< /katex >}} meant Euclidean length. The conditions (3.1) allow other notions of length, and the flexibility is sometimes useful.

The most important vector norms are the \\( p \\)-norms:

{{< katex display >}}
\begin{aligned}
\|x\|_1 &= \sum_{i=1}^{m} |x_i|, \\
\|x\|_2 &= \left( \sum_{i=1}^{m} |x_i|^2 \right)^{1/2} = \sqrt{x^* x}, \\
\|x\|_\infty &= \max_{1 \le i \le m} |x_i|, \\
\|x\|_p &= \left( \sum_{i=1}^{m} |x_i|^p \right)^{1/p} \qquad (1 \le p < \infty).
\end{aligned}
\tag{3.2}
{{< /katex >}}

Each norm has its own closed unit ball {{< katex >}} \{x \in \mathbb{C}^m : \|x\| \le 1\} {{< /katex >}}. For \\( m = 2 \\) (and real \\( x \\)) they look like this:

<p align="center"> <img alt="Unit balls of the 1-, 2-, infinity- and p-norms in the plane" src="/r/img/amath584/lec03-unit-balls.svg" width="80%" /> </p>

<p align="center"><em>Unit balls in {{< katex >}} \mathbb{R}^2 {{< /katex >}}: a diamond for the 1-norm, a disk for the 2-norm, a square for the {{< katex >}} \infty {{< /katex >}}-norm, and a rounded square for {{< katex >}} p {{< /katex >}} between 2 and {{< katex >}} \infty {{< /katex >}} (drawn here for {{< katex >}} p = 4 {{< /katex >}}).</em></p>

The 2-norm is the Euclidean length, with a spherical unit ball. The 1-norm is what airlines use to limit the size of a suitcase. The unit ball of the 4-norm is the "superellipse" shape of Sergel plaza in Stockholm, popularized by Piet Hein.

After the \\( p \\)-norms, the most useful norms are the *weighted \\( p \\)-norms*, in which each coordinate gets its own weight. Given any norm {{< katex >}} \| \cdot \| {{< /katex >}}, a weighted norm can be written

{{< katex display >}}
\|x\|_W = \|Wx\|. \tag{3.3}
{{< /katex >}}

Here \\( W \\) is the diagonal matrix whose \\( i \\)th diagonal entry is the weight {{< katex >}} w_i \ne 0 {{< /katex >}}. For example, a weighted 2-norm {{< katex >}} \| \cdot \|_W {{< /katex >}} on {{< katex >}} \mathbb{C}^m {{< /katex >}} is

{{< katex display >}}
\|x\|_W = \left( \sum_{i=1}^{m} |w_i x_i|^2 \right)^{1/2}. \tag{3.4}
{{< /katex >}}

Its unit ball is an axis-aligned ellipse:

<p align="center"> <img alt="Unit ball of a weighted 2-norm" src="/r/img/amath584/lec03-weighted-ball.svg" width="35%" /> </p>

<p align="center"><em>Unit ball of a weighted 2-norm in {{< katex >}} \mathbb{R}^2 {{< /katex >}}, with semiaxes {{< katex >}} 1/|w_1| {{< /katex >}} and {{< katex >}} 1/|w_2| {{< /katex >}}.</em></p>

The idea extends to an arbitrary nonsingular \\( W \\), not necessarily diagonal.

The most important norms in this book are the unweighted 2-norm and its induced matrix norm.

## Matrix Norms Induced by Vector Norms

An \\( m \times n \\) matrix can be viewed as a vector in an \\( mn \\)-dimensional space, so any \\( mn \\)-dimensional norm measures the "size" of a matrix. For matrices, though, the *induced matrix norms* are more useful. They are defined by how the matrix behaves as an operator between its normed domain and range spaces.

Given vector norms {{< katex >}} \| \cdot \|_{(n)} {{< /katex >}} and {{< katex >}} \| \cdot \|_{(m)} {{< /katex >}} on the domain and range of {{< katex >}} A \in \mathbb{C}^{m \times n} {{< /katex >}}, the induced matrix norm {{< katex >}} \|A\|_{(m,n)} {{< /katex >}} is the smallest number \\( C \\) for which the following holds for all {{< katex >}} x \in \mathbb{C}^n {{< /katex >}}:

{{< katex display >}}
\|Ax\|_{(m)} \le C \|x\|_{(n)}. \tag{3.5}
{{< /katex >}}

That is, {{< katex >}} \|A\|_{(m,n)} {{< /katex >}} is the supremum of the ratios {{< katex >}} \|Ax\|_{(m)} / \|x\|_{(n)} {{< /katex >}} over all {{< katex >}} x \in \mathbb{C}^n {{< /katex >}}: the largest factor by which \\( A \\) can stretch a vector. We say {{< katex >}} \| \cdot \|_{(m,n)} {{< /katex >}} is the matrix norm *induced by* {{< katex >}} \| \cdot \|_{(m)} {{< /katex >}} and {{< katex >}} \| \cdot \|_{(n)} {{< /katex >}}.

By condition (3) of (3.1), the action of \\( A \\) is determined by its action on unit vectors, so equivalently

{{< katex display >}}
\|A\|_{(m,n)} = \sup_{\substack{x \in \mathbb{C}^n \\ x \ne 0}} \frac{\|Ax\|_{(m)}}{\|x\|_{(n)}} = \sup_{\substack{x \in \mathbb{C}^n \\ \|x\|_{(n)} = 1}} \|Ax\|_{(m)}. \tag{3.6}
{{< /katex >}}

This form is handy for visualizing induced norms: look at the image of the unit ball.

## Examples

### Example 3.1

The matrix

{{< katex display >}}
A = \begin{bmatrix} 1 & 2 \\ 0 & 2 \end{bmatrix} \tag{3.7}
{{< /katex >}}

maps {{< katex >}} \mathbb{C}^2 {{< /katex >}} to {{< katex >}} \mathbb{C}^2 {{< /katex >}}, and also {{< katex >}} \mathbb{R}^2 {{< /katex >}} to {{< katex >}} \mathbb{R}^2 {{< /katex >}}. The real picture is easier to draw and, since the entries of \\( A \\) are real, it is enough for determining matrix \\( p \\)-norms.

<p align="center"> <img alt="Figure 3.1: unit balls in the 1-, 2- and infinity-norms and their images under A" src="/r/img/amath584/fig03-1-induced-norms.svg" /> </p>

<p align="center"><em>Figure 3.1. Left: the unit balls of {{< katex >}} \mathbb{R}^2 {{< /katex >}} in the 1-, 2-, and {{< katex >}} \infty {{< /katex >}}-norms. Right: their images under the matrix {{< katex >}} A {{< /katex >}} of (3.7). The filled and open dots are {{< katex >}} e_2 {{< /katex >}} and {{< katex >}} e_1 {{< /katex >}} and their images; the dashed segments are the unit vector amplified most in each norm and its image.</em></p>

In every norm, \\( A \\) maps {{< katex >}} e_1 = (1, 0)^* {{< /katex >}} to the first column of \\( A \\), which is {{< katex >}} e_1 {{< /katex >}} itself, and {{< katex >}} e_2 = (0, 1)^* {{< /katex >}} to the second column, {{< katex >}} (2, 2)^* {{< /katex >}}. What differs is which unit vector gets stretched the most:

- 1-norm: the most amplified unit vector is {{< katex >}} (0, 1)^* {{< /katex >}} (or its negative), with amplification factor 4, so {{< katex >}} \|A\|_1 = 4 {{< /katex >}}.
- \\( \infty \\)-norm: the most amplified unit vector is {{< katex >}} (1, 1)^* {{< /katex >}} (or its negative), with amplification factor 3, so {{< katex >}} \|A\|_\infty = 3 {{< /katex >}}.
- 2-norm: the most amplified unit vector is neither of these (it is the dashed segment in the middle row, pointing along the long axis of the ellipse after mapping), and the amplification factor is approximately 2.9208, so {{< katex >}} \|A\|_2 \approx 2.9208 {{< /katex >}}. It has to be at least {{< katex >}} \sqrt{8} \approx 2.8284 {{< /katex >}}, since {{< katex >}} (0, 1)^* {{< /katex >}} maps to {{< katex >}} (2, 2)^* {{< /katex >}}.

How to compute 2-norms like this one comes in Lecture 5.

### Example 3.2: The p-Norm of a Diagonal Matrix

Let \\( D \\) be the diagonal matrix

{{< katex display >}}
D = \begin{bmatrix} d_1 & & & \\ & d_2 & & \\ & & \ddots & \\ & & & d_m \end{bmatrix}.
{{< /katex >}}

As in the 2-norm row of Figure 3.1, the image of the 2-norm unit sphere under \\( D \\) is an \\( m \\)-dimensional ellipse whose semiaxis lengths are the numbers {{< katex >}} |d_i| {{< /katex >}}. The unit vectors amplified most are the ones mapped to the longest semiaxis, of length {{< katex >}} \max_i \{|d_i|\} {{< /katex >}}. Therefore {{< katex >}} \|D\|_2 = \max_{1 \le i \le m} \{|d_i|\} {{< /katex >}}.

In Lecture 4 we will see that *every* matrix maps the 2-norm unit sphere to an ellipse (a *hyperellipse* if \\( m > 2 \\)), though the axes may be oriented arbitrarily.

The result holds for any \\( p \\): if \\( D \\) is diagonal, then {{< katex >}} \|D\|_p = \max_{1 \le i \le m} |d_i| {{< /katex >}}.

### Example 3.3: The 1-Norm of a Matrix

For any \\( m \times n \\) matrix \\( A \\), {{< katex >}} \|A\|_1 {{< /katex >}} equals the "maximum column sum" of \\( A \\). To derive this, write \\( A \\) in terms of its columns,

{{< katex display >}}
A = \left[ \begin{array}{c|c|c} & & \\ a_1 & \cdots & a_n \\ & & \end{array} \right], \tag{3.8}
{{< /katex >}}

where each {{< katex >}} a_j {{< /katex >}} is an \\( m \\)-vector. The 1-norm unit ball in {{< katex >}} \mathbb{C}^n {{< /katex >}} is the diamond-shaped set {{< katex >}} \{x \in \mathbb{C}^n : \sum_{j=1}^{n} |x_j| \le 1\} {{< /katex >}}. Any vector \\( Ax \\) in the image of this set satisfies

{{< katex display >}}
\|Ax\|_1 = \Big\| \sum_{j=1}^{n} x_j a_j \Big\|_1 \le \sum_{j=1}^{n} |x_j| \, \|a_j\|_1 \le \max_{1 \le j \le n} \|a_j\|_1.
{{< /katex >}}

So {{< katex >}} \|A\|_1 \le \max_{1 \le j \le n} \|a_j\|_1 {{< /katex >}}. Choosing {{< katex >}} x = e_j {{< /katex >}}, where \\( j \\) maximizes {{< katex >}} \|a_j\|_1 {{< /katex >}}, attains the bound. Thus

{{< katex display >}}
\|A\|_1 = \max_{1 \le j \le n} \|a_j\|_1. \tag{3.9}
{{< /katex >}}

### Example 3.4: The Infinity-Norm of a Matrix

By much the same argument, the \\( \infty \\)-norm of an \\( m \times n \\) matrix is the "maximum row sum",

{{< katex display >}}
\|A\|_\infty = \max_{1 \le i \le m} \|a_i^*\|_1, \tag{3.10}
{{< /katex >}}

where {{< katex >}} a_i^* {{< /katex >}} denotes the \\( i \\)th row of \\( A \\).

## Cauchy-Schwarz and Hölder Inequalities

Matrix \\( p \\)-norms with {{< katex >}} p \ne 1, \infty {{< /katex >}} are harder to compute. A useful tool is that inner products can be bounded with \\( p \\)-norms. Let \\( p \\) and \\( q \\) satisfy {{< katex >}} 1/p + 1/q = 1 {{< /katex >}} with {{< katex >}} 1 \le p, q \le \infty {{< /katex >}}. The *Hölder inequality* states that for any vectors \\( x \\) and \\( y \\),

{{< katex display >}}
|x^* y| \le \|x\|_p \|y\|_q. \tag{3.11}
{{< /katex >}}

The *Cauchy-Schwarz inequality* is the special case \\( p = q = 2 \\):

{{< katex display >}}
|x^* y| \le \|x\|_2 \|y\|_2. \tag{3.12}
{{< /katex >}}

The book does not derive these (see any linear algebra text). Both bounds are tight: for certain \\( x \\) and \\( y \\) they hold with equality.

### Example 3.5: The 2-Norm of a Row Vector

Consider a matrix \\( A \\) with a single row, written {{< katex >}} A = a^* {{< /katex >}} for a column vector \\( a \\). By Cauchy-Schwarz, for any \\( x \\),

{{< katex display >}}
\|Ax\|_2 = |a^* x| \le \|a\|_2 \|x\|_2.
{{< /katex >}}

The bound is tight, since {{< katex >}} \|Aa\|_2 = \|a\|_2^2 {{< /katex >}}. Therefore

{{< katex display >}}
\|A\|_2 = \sup_{x \ne 0} \{ \|Ax\|_2 / \|x\|_2 \} = \|a\|_2.
{{< /katex >}}

### Example 3.6: The 2-Norm of an Outer Product

More generally, take the rank-one outer product {{< katex >}} A = u v^* {{< /katex >}}, where \\( u \\) is an \\( m \\)-vector and \\( v \\) is an \\( n \\)-vector. For any \\( n \\)-vector \\( x \\),

{{< katex display >}}
\|Ax\|_2 = \|u v^* x\|_2 = \|u\|_2 |v^* x| \le \|u\|_2 \|v\|_2 \|x\|_2. \tag{3.13}
{{< /katex >}}

So {{< katex >}} \|A\|_2 \le \|u\|_2 \|v\|_2 {{< /katex >}}. This is in fact an equality: take \\( x = v \\).

## Bounding ‖AB‖ in an Induced Matrix Norm

Let {{< katex >}} \| \cdot \|_{(\ell)} {{< /katex >}}, {{< katex >}} \| \cdot \|_{(m)} {{< /katex >}}, and {{< katex >}} \| \cdot \|_{(n)} {{< /katex >}} be norms on {{< katex >}} \mathbb{C}^\ell {{< /katex >}}, {{< katex >}} \mathbb{C}^m {{< /katex >}}, and {{< katex >}} \mathbb{C}^n {{< /katex >}}, and let \\( A \\) be \\( \ell \times m \\) and \\( B \\) be \\( m \times n \\). For any {{< katex >}} x \in \mathbb{C}^n {{< /katex >}},

{{< katex display >}}
\|ABx\|_{(\ell)} \le \|A\|_{(\ell,m)} \|Bx\|_{(m)} \le \|A\|_{(\ell,m)} \|B\|_{(m,n)} \|x\|_{(n)}.
{{< /katex >}}

Therefore the induced norm of \\( AB \\) satisfies

{{< katex display >}}
\|AB\|_{(\ell,n)} \le \|A\|_{(\ell,m)} \|B\|_{(m,n)}. \tag{3.14}
{{< /katex >}}

This is generally not an equality. For example, {{< katex >}} \|A^n\| \le \|A\|^n {{< /katex >}} holds for any square matrix in any matrix norm induced by a vector norm, but {{< katex >}} \|A^n\| = \|A\|^n {{< /katex >}} does not hold in general for \\( n \ge 2 \\).

## General Matrix Norms

Matrix norms need not be induced by vector norms. In general a matrix norm only has to satisfy the three conditions (3.1) on the \\( mn \\)-dimensional vector space of matrices:

{{< katex display >}}
\begin{aligned}
&(1) \quad \|A\| \ge 0, \text{ and } \|A\| = 0 \text{ only if } A = 0, \\
&(2) \quad \|A + B\| \le \|A\| + \|B\|, \\
&(3) \quad \|\alpha A\| = |\alpha| \, \|A\|.
\end{aligned}
\tag{3.15}
{{< /katex >}}

The most important matrix norm not induced by a vector norm is the *Hilbert-Schmidt* or *Frobenius norm*,

{{< katex display >}}
\|A\|_F = \left( \sum_{i=1}^{m} \sum_{j=1}^{n} |a_{ij}|^2 \right)^{1/2}. \tag{3.16}
{{< /katex >}}

This is the 2-norm of the matrix viewed as an \\( mn \\)-dimensional vector. It can also be written in terms of rows or columns. If {{< katex >}} a_j {{< /katex >}} is the \\( j \\)th column of \\( A \\),

{{< katex display >}}
\|A\|_F = \left( \sum_{j=1}^{n} \|a_j\|_2^2 \right)^{1/2}. \tag{3.17}
{{< /katex >}}

This identity and its row analogue are expressed compactly by

{{< katex display >}}
\|A\|_F = \sqrt{\operatorname{tr}(A^* A)} = \sqrt{\operatorname{tr}(A A^*)}, \tag{3.18}
{{< /katex >}}

where {{< katex >}} \operatorname{tr}(B) {{< /katex >}} is the *trace* of \\( B \\), the sum of its diagonal entries.

Like an induced norm, the Frobenius norm bounds products. Let \\( C = AB \\) with entries {{< katex >}} c_{ik} {{< /katex >}}, let {{< katex >}} a_i^* {{< /katex >}} be the \\( i \\)th row of \\( A \\), and let {{< katex >}} b_j {{< /katex >}} be the \\( j \\)th column of \\( B \\). Then {{< katex >}} c_{ij} = a_i^* b_j {{< /katex >}}, so by Cauchy-Schwarz {{< katex >}} |c_{ij}| \le \|a_i\|_2 \|b_j\|_2 {{< /katex >}}. Squaring and summing over all \\( i, j \\),

{{< katex display >}}
\begin{aligned}
\|AB\|_F^2 &= \sum_{i=1}^{n} \sum_{j=1}^{m} |c_{ij}|^2 \\
&\le \sum_{i=1}^{n} \sum_{j=1}^{m} \left( \|a_i\|_2 \|b_j\|_2 \right)^2 \\
&= \sum_{i=1}^{n} \left( \|a_i\|_2 \right)^2 \sum_{j=1}^{m} \left( \|b_j\|_2 \right)^2 = \|A\|_F^2 \|B\|_F^2.
\end{aligned}
{{< /katex >}}

(The summation limits are as printed in the book; the sums run over all rows of \\( A \\) and all columns of \\( B \\).)

## Invariance under Unitary Multiplication

Like the vector 2-norm, the matrix 2-norm is invariant under multiplication by unitary matrices. So is the Frobenius norm.

> **Theorem 3.1**
>
> For any {{< katex >}} A \in \mathbb{C}^{m \times n} {{< /katex >}} and unitary {{< katex >}} Q \in \mathbb{C}^{m \times m} {{< /katex >}}, we have
>
> {{< katex display >}} \|QA\|_2 = \|A\|_2, \qquad \|QA\|_F = \|A\|_F. {{< /katex >}}

> **Proof**
>
> Since {{< katex >}} \|Qx\|_2 = \|x\|_2 {{< /katex >}} for every \\( x \\), by (2.10), invariance in the 2-norm follows from (3.6). For the Frobenius norm we can use (3.18): {{< katex >}} \operatorname{tr}((QA)^*(QA)) = \operatorname{tr}(A^* Q^* Q A) = \operatorname{tr}(A^* A) {{< /katex >}}.

Theorem 3.1 still holds if \\( Q \\) is a rectangular matrix with orthonormal columns, {{< katex >}} Q \in \mathbb{C}^{p \times m} {{< /katex >}} with \\( p > m \\). Analogous identities hold for multiplication on the right by unitary matrices, or more generally by rectangular matrices with orthonormal rows.
