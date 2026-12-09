---
title: "Other Eigenvalue Algorithms"
weight: 300
---

# Other Eigenvalue Algorithms

The QR algorithm is not the only way to compute eigenvalues. Here we look briefly at three well-known alternatives for real symmetric eigenvalue problems: the Jacobi algorithm, for full matrices, and the bisection and divide-and-conquer algorithms, for tridiagonal matrices.

## Jacobi

The *Jacobi algorithm*, introduced by Jacobi in 1845, is one of the oldest ideas for computing eigenvalues. It has attracted attention throughout the computer era, especially since the arrival of parallel computing, but has never quite displaced the competition.

The idea: for matrices of dimension 5 or larger, eigenvalues can only be found by iteration (Lecture 25), but smaller matrices can be handled in one step. So diagonalize a small submatrix of \\( A \\), then another, and so on, and hope the process converges to a diagonalization of the whole matrix.

This has been tried with \\( 4 \times 4 \\) submatrices, but the standard approach uses \\( 2 \times 2 \\) submatrices. A \\( 2 \times 2 \\) real symmetric matrix can be diagonalized in the form

{{< katex display >}}
J^T \begin{bmatrix} a & d \\ d & b \end{bmatrix} J = \begin{bmatrix} \neq 0 & 0 \\ 0 & \neq 0 \end{bmatrix}, \tag{30.1}
{{< /katex >}}

where \\( J \\) is orthogonal. There are several ways to choose \\( J \\). One is a \\( 2 \times 2 \\) Householder reflection of the form

{{< katex display >}}
F = \begin{bmatrix} -c & s \\ s & c \end{bmatrix}, \tag{30.2}
{{< /katex >}}

where {{< katex >}} s = \sin\theta {{< /katex >}} and {{< katex >}} c = \cos\theta {{< /katex >}} for some \\( \theta \\). Here {{< katex >}} \det F = -1 {{< /katex >}}, the mark of a reflection. The alternative is a rotation,

{{< katex display >}}
J = \begin{bmatrix} c & s \\ -s & c \end{bmatrix}, \tag{30.3}
{{< /katex >}}

with {{< katex >}} \det J = 1 {{< /katex >}}. This is the standard choice for the Jacobi algorithm. It can be shown that the diagonalization (30.1) is achieved if \\( \theta \\) satisfies

{{< katex display >}}
\tan(2\theta) = \frac{2d}{b - a}, \tag{30.4}
{{< /katex >}}

and the matrix \\( J \\) based on this choice is called a *Jacobi rotation*. It has the same form as a Givens rotation; the only difference is that \\( \theta \\) is chosen to make {{< katex >}} J^T A J {{< /katex >}} diagonal rather than {{< katex >}} J^T A {{< /katex >}} triangular.

Now let {{< katex >}} A \in \mathbb{R}^{m \times m} {{< /katex >}} be symmetric. The Jacobi algorithm applies transformations (30.1) repeatedly, with \\( J \\) defined by (30.3) and (30.4) and enlarged to an \\( m \times m \\) matrix that is the identity except in four entries, where it has the form (30.3). Applying {{< katex >}} J^T {{< /katex >}} on the left modifies two rows of \\( A \\), and applying \\( J \\) on the right modifies two columns. Each step introduces a symmetric pair of zeros but destroys zeros created earlier. As with the QR algorithm, though, the usual effect is that the magnitudes of these nonzeros shrink steadily.

### Which entries to zero

*Largest entry first.* The approach suited to hand computation is to zero the largest off-diagonal entry {{< katex >}} a_{ij} {{< /katex >}} at each step. Convergence analysis is then easy: one can show that the sum of the squares of the off-diagonal entries decreases by at least the factor {{< katex >}} 1 - 2/(m^2 - m) {{< /katex >}} at each step. After {{< katex >}} O(m^2) {{< /katex >}} steps, each costing {{< katex >}} O(m) {{< /katex >}} operations, the sum of squares drops by a constant factor, so convergence to accuracy {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} is assured after {{< katex >}} O(m^3 \log(\epsilon_{\text{machine}})) {{< /katex >}} operations. In fact the convergence is better than this, ultimately quadratic rather than linear, so the actual operation count is {{< katex >}} O(m^3 \log(\lvert \log(\epsilon_{\text{machine}}) \rvert)) {{< /katex >}}.

*Cyclic order.* On a computer the off-diagonal entries are generally eliminated in a cyclic order, which avoids the {{< katex >}} O(m^2) {{< /katex >}} search for the largest. For example, if the {{< katex >}} m(m-1)/2 {{< /katex >}} superdiagonal entries are eliminated in the simplest row-wise order, beginning with {{< katex >}} a_{12}, a_{13}, \ldots {{< /katex >}}, rapid asymptotic convergence is again guaranteed. One *sweep* consists of \\( 2 \times 2 \\) operations on all {{< katex >}} m(m-1)/2 {{< /katex >}} pairs of off-diagonal entries. After a sweep the accuracy has generally improved by better than a constant factor, and again the convergence is ultimately quadratic.

### Assessment

The Jacobi method works on only a pair of rows and columns at a time, which makes it easy to parallelize. The matrix is not tridiagonalized first, since Jacobi rotations would destroy that structure. For matrices of dimension {{< katex >}} m \leq 1000 {{< /katex >}}, convergence typically takes fewer than ten sweeps, and the final componentwise accuracy is generally even better than what the QR algorithm achieves. The drawback is speed: even on parallel machines, Jacobi is usually not as fast as tridiagonalization followed by the QR or divide-and-conquer algorithm, though it usually comes within a factor of 10.

## Bisection

The method of *bisection* is of great practical importance. Once a symmetric matrix has been tridiagonalized, it is the standard next step when we want only a subset of the eigenvalues: the largest 10%, say, or the smallest thirty, or all those in the interval \\( [1, 2] \\). Once the desired eigenvalues are found, the corresponding eigenvectors can be obtained by one step of inverse iteration (Algorithm 27.2).

The starting point is elementary. The eigenvalues of a real symmetric matrix are real, so we can find them by searching the real line for roots of the polynomial {{< katex >}} p(x) = \det(A - xI) {{< /katex >}}. This sounds like the unstable polynomial rootfinding warned against in Lectures 15 and 25, but those warnings concerned finding roots from the polynomial *coefficients*. Here we never look at coefficients. We evaluate \\( p(x) \\) at various points \\( x \\) and apply ordinary bisection for nonlinear functions. The evaluations could be done, for example, by Gaussian elimination with pivoting, and the resulting algorithm would be highly stable.

What makes bisection powerful, rather than merely workable, are some further properties of eigenvalues and determinants.

### Interlacing

Given a symmetric {{< katex >}} A \in \mathbb{R}^{m \times m} {{< /katex >}}, let {{< katex >}} A^{(1)}, \ldots, A^{(m)} {{< /katex >}} denote its principal (upper-left) square submatrices of dimensions \\( 1, \ldots, m \\). The eigenvalues of these matrices *interlace*. To get the sharp form of this property, assume \\( A \\) is tridiagonal and *irreducible*, meaning all its off-diagonal entries are nonzero:

{{< katex display >}}
A = \begin{bmatrix}
a_1 & b_1 & & & \\
b_1 & a_2 & b_2 & & \\
 & b_2 & a_3 & \ddots & \\
 & & \ddots & \ddots & b_{m-1} \\
 & & & b_{m-1} & a_m
\end{bmatrix}, \qquad b_j \neq 0 . \tag{30.5}
{{< /katex >}}

(If there are zeros on the off-diagonal, the problem can be deflated as in Algorithm 28.2.) The eigenvalues of {{< katex >}} A^{(k)} {{< /katex >}} are then distinct; denote them by {{< katex >}} \lambda_1^{(k)} < \lambda_2^{(k)} < \cdots < \lambda_k^{(k)} {{< /katex >}}. The crucial property is that these eigenvalues *strictly interlace*:

{{< katex display >}}
\lambda_j^{(k+1)} < \lambda_j^{(k)} < \lambda_{j+1}^{(k+1)} \tag{30.6}
{{< /katex >}}

for {{< katex >}} k = 1, 2, \ldots, m-1 {{< /katex >}} and {{< katex >}} j = 1, 2, \ldots, k-1 {{< /katex >}}. Each eigenvalue of {{< katex >}} A^{(k)} {{< /katex >}} lies strictly between two consecutive eigenvalues of {{< katex >}} A^{(k+1)} {{< /katex >}} (Figure 30.1).

<p align="center"> <img alt="Figure 30.1: eigenvalues of the principal submatrices of a 4 by 4 tridiagonal matrix, interlacing" src="/r/img/amath584/fig30-1-interlacing.svg" width="80%" /> </p>

<p align="center"><em>Figure 30.1. Strict interlacing (30.6), computed for the {{< katex >}} 4 \times 4 {{< /katex >}} example matrix of the next section. Each row shows the eigenvalues of one principal submatrix {{< katex >}} A^{(k)} {{< /katex >}}; the dashed lines drop each eigenvalue onto the row below, where it separates two eigenvalues of {{< katex >}} A^{(k+1)} {{< /katex >}}.</em></p>

### Counting eigenvalues with Sturm sequences

Interlacing makes it possible to count exactly how many eigenvalues lie in a given interval. Consider the \\( 4 \times 4 \\) tridiagonal matrix

{{< katex display >}}
A = \begin{bmatrix} 1 & 1 & & \\ 1 & 0 & 1 & \\ & 1 & 2 & 1 \\ & & 1 & -1 \end{bmatrix} .
{{< /katex >}}

From the numbers

{{< katex display >}}
\det(A^{(1)}) = 1, \quad \det(A^{(2)}) = -1, \quad \det(A^{(3)}) = -3, \quad \det(A^{(4)}) = 4,
{{< /katex >}}

we conclude that {{< katex >}} A^{(1)} {{< /katex >}} has no negative eigenvalues, {{< katex >}} A^{(2)} {{< /katex >}} has one, {{< katex >}} A^{(3)} {{< /katex >}} has one, and {{< katex >}} A^{(4)} {{< /katex >}} has two. (The determinant is the product of the eigenvalues, so its sign gives the parity of the number of negative eigenvalues, and interlacing means that number can go up by at most one from each submatrix to the next.)

In general, for any symmetric tridiagonal {{< katex >}} A \in \mathbb{R}^{m \times m} {{< /katex >}}, **the number of negative eigenvalues is equal to the number of sign changes in the sequence**

{{< katex display >}}
1, \ \det(A^{(1)}), \ \det(A^{(2)}), \ \ldots, \ \det(A^{(m)}), \tag{30.7}
{{< /katex >}}

which is known as a *Sturm sequence*. This works even if zero determinants are encountered, provided a "sign change" means a transition from \\( + \\) or \\( 0 \\) to \\( - \\), or from \\( - \\) or \\( 0 \\) to \\( + \\), but not from \\( + \\) or \\( - \\) to \\( 0 \\).

By shifting \\( A \\) by a multiple of the identity we can count the eigenvalues in any interval \\( [a, b) \\): it is the number of eigenvalues in {{< katex >}} (-\infty, b) {{< /katex >}} minus the number in {{< katex >}} (-\infty, a) {{< /katex >}}.

### Three-term recurrence

The last ingredient is that for a tridiagonal matrix, the determinants of the {{< katex >}} \{A^{(k)}\} {{< /katex >}} satisfy a three-term recurrence. Expanding {{< katex >}} \det(A^{(k)}) {{< /katex >}} by minors with respect to the entries {{< katex >}} b_{k-1} {{< /katex >}} and {{< katex >}} a_k {{< /katex >}} in row \\( k \\) gives, from (30.5),

{{< katex display >}}
\det(A^{(k)}) = a_k \det(A^{(k-1)}) - b_{k-1}^2 \det(A^{(k-2)}) . \tag{30.8}
{{< /katex >}}

Introducing the shift by \\( xI \\) and writing {{< katex >}} p^{(k)}(x) = \det(A^{(k)} - xI) {{< /katex >}}, we get

{{< katex display >}}
p^{(k)}(x) = (a_k - x) \, p^{(k-1)}(x) - b_{k-1}^2 \, p^{(k-2)}(x) . \tag{30.9}
{{< /katex >}}

With the definitions {{< katex >}} p^{(-1)}(x) = 0 {{< /katex >}} and {{< katex >}} p^{(0)}(x) = 1 {{< /katex >}}, this recurrence is valid for all {{< katex >}} k = 1, 2, \ldots, m {{< /katex >}}.

### The algorithm and its cost

The bisection algorithm applies (30.9) for a succession of values of \\( x \\), counting sign changes along the way, and so locates eigenvalues in arbitrarily small intervals. Each evaluation of the sequence costs {{< katex >}} O(m) {{< /katex >}} flops, so finding one eigenvalue to relative accuracy {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} costs {{< katex >}} O(m \log(\epsilon_{\text{machine}})) {{< /katex >}} flops. If only a few eigenvalues are needed, this is a distinct improvement over the {{< katex >}} O(m^2) {{< /katex >}} count for the QR algorithm. On a multiprocessor computer, different eigenvalues can be found independently on separate processors.

## Divide-and-Conquer

The divide-and-conquer algorithm, based on recursively subdividing a symmetric tridiagonal eigenvalue problem into smaller ones, is the most important advance in matrix eigenvalue algorithms since the 1960s. It was introduced by Cuppen in 1981, and is more than twice as fast as the QR algorithm if eigenvectors as well as eigenvalues are required.

We give only the essential idea. The details matter a great deal here: the algorithm is not fully stable unless they are done right, which was not well understood for a decade after Cuppen's paper.

### Splitting the matrix

Let {{< katex >}} T \in \mathbb{R}^{m \times m} {{< /katex >}} with \\( m \geq 2 \\) be symmetric, tridiagonal, and irreducible (only nonzeros on the off-diagonal; otherwise the problem can be deflated). Then for any \\( n \\) with {{< katex >}} 1 \leq n < m {{< /katex >}}, \\( T \\) can be split into submatrices as follows:

{{< katex display >}}
T = \left[ \begin{array}{c|c} T_1 & \begin{matrix} & \\ \beta & \end{matrix} \\ \hline \begin{matrix} & \beta \\ & \end{matrix} & T_2 \end{array} \right]
= \left[ \begin{array}{c|c} \hat{T}_1 & \\ \hline & \hat{T}_2 \end{array} \right]
+ \left[ \begin{array}{c|c} \begin{matrix} & \\ & \beta \end{matrix} & \begin{matrix} & \\ \beta & \end{matrix} \\ \hline \begin{matrix} & \beta \\ & \end{matrix} & \begin{matrix} \beta & \\ & \end{matrix} \end{array} \right] . \tag{30.10}
{{< /katex >}}

Here {{< katex >}} T_1 {{< /katex >}} is the upper-left \\( n \times n \\) principal submatrix of \\( T \\), {{< katex >}} T_2 {{< /katex >}} is the lower-right {{< katex >}} (m-n) \times (m-n) {{< /katex >}} principal submatrix, and {{< katex >}} \beta = t_{n+1,n} = t_{n,n+1} \neq 0 {{< /katex >}} is the off-diagonal entry coupling them. The last matrix is zero except for a \\( 2 \times 2 \\) block of \\( \beta \\)'s in rows and columns \\( n, n+1 \\). {{< katex >}} \hat{T}_1 {{< /katex >}} differs from {{< katex >}} T_1 {{< /katex >}} only in that its lower-right entry {{< katex >}} t_{nn} {{< /katex >}} is replaced by {{< katex >}} t_{nn} - \beta {{< /katex >}}, and {{< katex >}} \hat{T}_2 {{< /katex >}} differs from {{< katex >}} T_2 {{< /katex >}} only in that its upper-left entry {{< katex >}} t_{n+1,n+1} {{< /katex >}} is replaced by {{< katex >}} t_{n+1,n+1} - \beta {{< /katex >}}. These two modifications are made so that the rightmost matrix of (30.10) has rank one.

<p align="center"> <img alt="Block picture of the splitting (30.10) of a tridiagonal matrix" src="/r/img/amath584/lec30-dc-splitting.svg" width="85%" /> </p>

<p align="center"><em>The splitting (30.10) as a block picture: shaded blocks are tridiagonal, and the only other nonzeros are the entries {{< katex >}} \beta {{< /katex >}} at the corner where the blocks meet.</em></p>

In words: **a tridiagonal matrix can be written as the sum of a \\( 2 \times 2 \\) block-diagonal matrix with tridiagonal blocks and a rank-one correction.**

### The recursion

Split \\( T \\) as in (30.10) with {{< katex >}} n \approx m/2 {{< /katex >}}. Suppose the eigenvalues of {{< katex >}} \hat{T}_1 {{< /katex >}} and {{< katex >}} \hat{T}_2 {{< /katex >}} are known. Because the correction has rank one, a nonlinear but rapid calculation gets us from those eigenvalues to the eigenvalues of \\( T \\). Now recurse: find the eigenvalues of {{< katex >}} \hat{T}_1 {{< /katex >}} and {{< katex >}} \hat{T}_2 {{< /katex >}} by further subdivisions with rank-one corrections, and so on. An \\( m \times m \\) eigenvalue problem is thereby reduced to a set of \\( 1 \times 1 \\) eigenvalue problems together with a collection of rank-one corrections. (In practice, for efficiency, one switches to the QR algorithm once the submatrices are small enough, rather than recursing all the way down.)

### Eigenvalues of a diagonal matrix plus a rank-one correction

The key mathematical question: given the eigenvalues of {{< katex >}} \hat{T}_1 {{< /katex >}} and {{< katex >}} \hat{T}_2 {{< /katex >}}, how do we find those of \\( T \\)? Suppose the diagonalizations

{{< katex display >}}
\hat{T}_1 = Q_1 D_1 Q_1^T, \qquad \hat{T}_2 = Q_2 D_2 Q_2^T
{{< /katex >}}

have been computed. Then from (30.10),

{{< katex display >}}
T = \begin{bmatrix} Q_1 & \\ & Q_2 \end{bmatrix}
\left( \begin{bmatrix} D_1 & \\ & D_2 \end{bmatrix} + \beta z z^T \right)
\begin{bmatrix} Q_1^T & \\ & Q_2^T \end{bmatrix} \tag{30.11}
{{< /katex >}}

with {{< katex >}} z^T = (q_1^T, q_2^T) {{< /katex >}}, where {{< katex >}} q_1^T {{< /katex >}} is the last row of {{< katex >}} Q_1 {{< /katex >}} and {{< katex >}} q_2^T {{< /katex >}} is the first row of {{< katex >}} Q_2 {{< /katex >}}. This is a similarity transformation, so the problem is reduced to finding the eigenvalues of a diagonal matrix plus a rank-one correction.

Simplify the notation. We want the eigenvalues of {{< katex >}} D + w w^T {{< /katex >}}, where {{< katex >}} D \in \mathbb{R}^{m \times m} {{< /katex >}} is diagonal with distinct diagonal entries {{< katex >}} \{d_j\} {{< /katex >}} and {{< katex >}} w \in \mathbb{R}^m {{< /katex >}} is a vector. (The plus sign corresponds to \\( \beta > 0 \\) above; for \\( \beta < 0 \\) we would consider {{< katex >}} D - w w^T {{< /katex >}}.) We can assume {{< katex >}} w_j \neq 0 {{< /katex >}} for all \\( j \\), since otherwise the problem is reducible. Then the eigenvalues of {{< katex >}} D + w w^T {{< /katex >}} are the roots of the rational function

{{< katex display >}}
f(\lambda) = 1 + \sum_{j=1}^{m} \frac{w_j^2}{d_j - \lambda} . \tag{30.12}
{{< /katex >}}

<p align="center"> <img alt="Figure 30.2: the secular function for a problem of dimension 4, with four poles and four roots" src="/r/img/amath584/fig30-2-secular-function.svg" /> </p>

<p align="center"><em>Figure 30.2. The function {{< katex >}} f(\lambda) {{< /katex >}} of (30.12) for an example of dimension 4. The poles (dotted lines) are the eigenvalues {{< katex >}} d_j {{< /katex >}} of {{< katex >}} D {{< /katex >}}; the roots (dots) are the eigenvalues of {{< katex >}} D + w w^T {{< /katex >}}.</em></p>

The function \\( f \\) has poles at the eigenvalues {{< katex >}} d_j {{< /katex >}} of \\( D \\) and increases monotonically between them, tending to 1 as {{< katex >}} \lambda \to \pm\infty {{< /katex >}}. It has one root strictly between each pair of adjacent poles and one more to the right of the largest pole; these \\( m \\) roots are the eigenvalues of {{< katex >}} D + w w^T {{< /katex >}}.

> **Proof that the eigenvalues are the roots of (30.12)**
>
> Suppose {{< katex >}} (D + w w^T) q = \lambda q {{< /katex >}} for some \\( q \neq 0 \\). Then {{< katex >}} (D - \lambda I) q + w (w^T q) = 0 {{< /katex >}}, which implies {{< katex >}} q + (D - \lambda I)^{-1} w (w^T q) = 0 {{< /katex >}}, and multiplying on the left by {{< katex >}} w^T {{< /katex >}},
>
> {{< katex display >}} w^T q + w^T (D - \lambda I)^{-1} w (w^T q) = 0 . {{< /katex >}}
>
> This is the equation {{< katex >}} f(\lambda)(w^T q) = 0 {{< /katex >}}. Here {{< katex >}} w^T q {{< /katex >}} must be nonzero: otherwise \\( q \\) would be an eigenvector of \\( D \\), hence nonzero in only one position, and since every {{< katex >}} w_j \neq 0 {{< /katex >}} that would give {{< katex >}} w^T q \neq 0 {{< /katex >}} after all. So if \\( q \\) is an eigenvector of {{< katex >}} D + w w^T {{< /katex >}} with eigenvalue \\( \lambda \\), then {{< katex >}} f(\lambda) = 0 {{< /katex >}}. The converse follows because the form of {{< katex >}} f(\lambda) {{< /katex >}} guarantees that it has exactly \\( m \\) zeros.

The equation {{< katex >}} f(\lambda) = 0 {{< /katex >}} is known as the *secular equation*.

### Operation counts

At each recursive step, the roots of (30.12) are found by a rapid iterative process related to Newton's method. Only \\( O(1) \\) iterations are needed per root (or {{< katex >}} O(\log(\lvert \log(\epsilon_{\text{machine}}) \rvert)) {{< /katex >}} if {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} is viewed as a variable), so the cost is \\( O(m) \\) flops per root for an \\( m \times m \\) matrix, or {{< katex >}} O(m^2) {{< /katex >}} flops altogether. If the matrix is split exactly in half at each step, the total count for finding the eigenvalues of a tridiagonal matrix by divide-and-conquer is

{{< katex display >}}
O\left( m^2 + 2 \left( \frac{m}{2} \right)^2 + 4 \left( \frac{m}{4} \right)^2 + 8 \left( \frac{m}{8} \right)^2 + \cdots + m \left( \frac{m}{m} \right)^2 \right), \tag{30.13}
{{< /katex >}}

a series that sums to {{< katex >}} O(m^2) {{< /katex >}} (not {{< katex >}} O(m^2 \log m) {{< /katex >}}) because of the squares in the denominators. So the operation count appears to be of the same order {{< katex >}} O(m^2) {{< /katex >}} as for the QR algorithm.

Where then is the advantage? The reduction of a full matrix to tridiagonal form ("Phase 1" in the terminology of Lecture 25) requires {{< katex >}} 4m^3/3 {{< /katex >}} flops (26.2), so improving the {{< katex >}} O(m^2) {{< /katex >}} count for diagonalizing the tridiagonal matrix ("Phase 2") hardly matters. The picture changes when eigenvectors are wanted as well:

| | Phase 1 | Phase 2 | Total |
|---|---|---|---|
| QR algorithm, with eigenvectors | {{< katex >}} 8m^3/3 {{< /katex >}} | {{< katex >}} \approx 6m^3 {{< /katex >}} | {{< katex >}} \approx 9m^3 {{< /katex >}} |
| Divide-and-conquer, with eigenvectors | {{< katex >}} 8m^3/3 {{< /katex >}} | {{< katex >}} 4m^3/3 {{< /katex >}} | {{< katex >}} \approx 4m^3 {{< /katex >}} |

With eigenvectors, Phase 2 is also {{< katex >}} O(m^3) {{< /katex >}}. Divide-and-conquer reduces the constant because its nonlinear iterations involve only the scalar function (30.12), not the orthogonal matrices {{< katex >}} Q_j {{< /katex >}}, whereas the QR algorithm must manipulate matrices {{< katex >}} Q_j {{< /katex >}} at every iterative step. The {{< katex >}} O(m^3) {{< /katex >}} part of divide-and-conquer is the multiplication by {{< katex >}} Q_j {{< /katex >}} and {{< katex >}} Q_j^T {{< /katex >}} in (30.11), which summed over all levels of the recursion comes to {{< katex >}} 4m^3/3 {{< /katex >}} flops.

### Numerical deflation

Divide-and-conquer usually does even better than this, for a reason that is not elementary. For most matrices \\( A \\), many of the vectors \\( z \\) and matrices {{< katex >}} Q_j {{< /katex >}} arising in (30.11) are numerically sparse, in the sense that many of their entries have relative magnitudes less than machine precision. This permits *numerical deflation*, in which successive tridiagonal eigenvalue problems are reduced to uncoupled problems of smaller dimensions. In typical cases this lowers the Phase 2 count to an order less than {{< katex >}} m^3 {{< /katex >}} flops, bringing the total for Phases 1 and 2 down to {{< katex >}} 8m^3/3 {{< /katex >}}. For eigenvalues alone, (30.13) becomes an overestimate and the Phase 2 count drops to an order lower than {{< katex >}} m^2 {{< /katex >}} flops. The underlying cause is that most of the eigenvectors of most tridiagonal matrices are "exponentially localized", a fact physicists have related to the transparency of glass.

### Variants

There is not one divide-and-conquer algorithm but many variants. More complicated rank-one updates are often used for stability, and rank-two updates are sometimes used too. Various methods are used to find the roots of {{< katex >}} f(\lambda) {{< /katex >}}, and for large \\( m \\) the fastest way to carry out the multiplications by {{< katex >}} Q_j {{< /katex >}} is via multipole expansions rather than the obvious algorithm. A high-quality implementation is in LAPACK.
