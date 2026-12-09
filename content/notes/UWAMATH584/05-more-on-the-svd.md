---
title: "More on the SVD"
weight: 50
---

# More on the SVD

We continue with the singular value decomposition, with emphasis on its connection to low-rank approximation of matrices in the 2-norm and the Frobenius norm.

## A Change of Bases

The SVD lets us say that every matrix is diagonal, provided we use the right bases for the domain and range spaces.

Any {{< katex >}} b \in \mathbb{C}^m {{< /katex >}} can be expanded in the basis of left singular vectors of \\( A \\) (columns of \\( U \\)), and any {{< katex >}} x \in \mathbb{C}^n {{< /katex >}} in the basis of right singular vectors of \\( A \\) (columns of \\( V \\)). The coordinate vectors for these expansions are

{{< katex display >}}
b' = U^* b, \qquad x' = V^* x.
{{< /katex >}}

By (4.3), the relation \\( b = Ax \\) can be expressed in terms of \\( b' \\) and \\( x' \\):

{{< katex display >}}
b = Ax \iff U^* b = U^* A x = U^* U \Sigma V^* x \iff b' = \Sigma x'.
{{< /katex >}}

Whenever \\( b = Ax \\), we have {{< katex >}} b' = \Sigma x' {{< /katex >}}. So \\( A \\) reduces to the diagonal matrix \\( \Sigma \\) when the range is expressed in the basis of columns of \\( U \\) and the domain in the basis of columns of \\( V \\).

## SVD vs. Eigenvalue Decomposition

Diagonalizing a matrix by a change of basis is also the idea behind eigenvalues. A nondefective square matrix \\( A \\) can be expressed as a diagonal matrix of eigenvalues \\( \Lambda \\), if the range and domain are both represented in a basis of eigenvectors.

If the columns of {{< katex >}} X \in \mathbb{C}^{m \times m} {{< /katex >}} contain linearly independent eigenvectors of {{< katex >}} A \in \mathbb{C}^{m \times m} {{< /katex >}}, the *eigenvalue decomposition* of \\( A \\) is

{{< katex display >}}
A = X \Lambda X^{-1}, \tag{5.1}
{{< /katex >}}

where \\( \Lambda \\) is an \\( m \times m \\) diagonal matrix whose entries are the eigenvalues of \\( A \\). So if, for {{< katex >}} b, x \in \mathbb{C}^m {{< /katex >}} satisfying \\( b = Ax \\), we define

{{< katex display >}}
b' = X^{-1} b, \qquad x' = X^{-1} x,
{{< /katex >}}

then the newly expanded vectors satisfy {{< katex >}} b' = \Lambda x' {{< /katex >}}. Eigenvalues are treated systematically in Lecture 24.

The two decompositions differ in fundamental ways:

- The SVD uses two different bases (the left and right singular vectors). The eigenvalue decomposition uses just one (the eigenvectors).
- The SVD uses orthonormal bases. The eigenvalue decomposition uses a basis that generally is not orthogonal.
- Not all matrices (even square ones) have an eigenvalue decomposition, but all matrices (even rectangular ones) have an SVD, by Theorem 4.1.
- In applications, eigenvalues tend to be relevant to problems involving the behavior of iterated forms of \\( A \\), such as matrix powers {{< katex >}} A^k {{< /katex >}} or exponentials {{< katex >}} e^{tA} {{< /katex >}}. Singular vectors tend to be relevant to problems involving the behavior of \\( A \\) itself, or its inverse.

## Matrix Properties via the SVD

The SVD connects to most of the other basic topics of linear algebra. For the theorems below, \\( A \\) has dimensions \\( m \times n \\), \\( p \\) is the minimum of \\( m \\) and \\( n \\), \\( r \le p \\) is the number of nonzero singular values of \\( A \\), and {{< katex >}} \langle x, y, \dots, z \rangle {{< /katex >}} denotes the space spanned by the vectors \\( x, y, \dots, z \\).

> **Theorem 5.1**
>
> The rank of \\( A \\) is \\( r \\), the number of nonzero singular values.

> **Proof**
>
> The rank of a diagonal matrix is the number of its nonzero entries, and in the decomposition {{< katex >}} A = U \Sigma V^* {{< /katex >}}, \\( U \\) and \\( V \\) are of full rank. Therefore {{< katex >}} \operatorname{rank}(A) = \operatorname{rank}(\Sigma) = r {{< /katex >}}.

> **Theorem 5.2**
>
> {{< katex >}} \operatorname{range}(A) = \langle u_1, \dots, u_r \rangle {{< /katex >}} and {{< katex >}} \operatorname{null}(A) = \langle v_{r+1}, \dots, v_n \rangle {{< /katex >}}.

> **Proof**
>
> This follows from the fact that {{< katex >}} \operatorname{range}(\Sigma) = \langle e_1, \dots, e_r \rangle \subseteq \mathbb{C}^m {{< /katex >}} and {{< katex >}} \operatorname{null}(\Sigma) = \langle e_{r+1}, \dots, e_n \rangle \subseteq \mathbb{C}^n {{< /katex >}}.

> **Theorem 5.3**
>
> {{< katex >}} \|A\|_2 = \sigma_1 {{< /katex >}} and {{< katex >}} \|A\|_F = \sqrt{\sigma_1^2 + \sigma_2^2 + \cdots + \sigma_r^2} {{< /katex >}}.

> **Proof**
>
> The first result was already established in the proof of Theorem 4.1: since {{< katex >}} A = U \Sigma V^* {{< /katex >}} with unitary \\( U \\) and \\( V \\), {{< katex >}} \|A\|_2 = \|\Sigma\|_2 = \max\{|\sigma_j|\} = \sigma_1 {{< /katex >}}, by Theorem 3.1. For the second, by Theorem 3.1 and the remark following it, the Frobenius norm is invariant under unitary multiplication, so {{< katex >}} \|A\|_F = \|\Sigma\|_F {{< /katex >}}, and by (3.16) this is the stated formula.

> **Theorem 5.4**
>
> The nonzero singular values of \\( A \\) are the square roots of the nonzero eigenvalues of {{< katex >}} A^* A {{< /katex >}} or {{< katex >}} A A^* {{< /katex >}}. (These matrices have the same nonzero eigenvalues.)

> **Proof**
>
> From the calculation
>
> {{< katex display >}} A^* A = (U \Sigma V^*)^* (U \Sigma V^*) = V \Sigma^* U^* U \Sigma V^* = V (\Sigma^* \Sigma) V^*, {{< /katex >}}
>
> we see that {{< katex >}} A^* A {{< /katex >}} is similar to {{< katex >}} \Sigma^* \Sigma {{< /katex >}} and hence has the same \\( n \\) eigenvalues (see Lecture 24). The eigenvalues of the diagonal matrix {{< katex >}} \Sigma^* \Sigma {{< /katex >}} are {{< katex >}} \sigma_1^2, \sigma_2^2, \dots, \sigma_p^2 {{< /katex >}}, with \\( n - p \\) additional zero eigenvalues if \\( n > p \\). A similar calculation applies to the \\( m \\) eigenvalues of {{< katex >}} A A^* {{< /katex >}}.

> **Theorem 5.5**
>
> If {{< katex >}} A = A^* {{< /katex >}}, then the singular values of \\( A \\) are the absolute values of the eigenvalues of \\( A \\).

> **Proof**
>
> A hermitian matrix has a complete set of orthogonal eigenvectors, and all of its eigenvalues are real (Exercise 2.3). Equivalently, (5.1) holds with \\( X \\) equal to some unitary matrix \\( Q \\) and \\( \Lambda \\) a real diagonal matrix. But then we can write
>
> {{< katex display >}} A = Q \Lambda Q^* = Q |\Lambda| \operatorname{sign}(\Lambda) Q^*, \tag{5.2} {{< /katex >}}
>
> where {{< katex >}} |\Lambda| {{< /katex >}} and {{< katex >}} \operatorname{sign}(\Lambda) {{< /katex >}} denote the diagonal matrices whose entries are the numbers {{< katex >}} |\lambda_j| {{< /katex >}} and {{< katex >}} \operatorname{sign}(\lambda_j) {{< /katex >}}, respectively. (The factor {{< katex >}} \operatorname{sign}(\Lambda) {{< /katex >}} could equally well go on the left of {{< katex >}} |\Lambda| {{< /katex >}}.) Since {{< katex >}} \operatorname{sign}(\Lambda) Q^* {{< /katex >}} is unitary whenever \\( Q \\) is unitary, (5.2) is an SVD of \\( A \\), with singular values equal to the diagonal entries of {{< katex >}} |\Lambda| {{< /katex >}}, namely {{< katex >}} |\lambda_j| {{< /katex >}}. If desired, these can be put into nonincreasing order by inserting suitable permutation matrices as factors in the left-hand unitary matrix of (5.2), \\( Q \\), and the right-hand unitary matrix, {{< katex >}} \operatorname{sign}(\Lambda) Q^* {{< /katex >}}.

> **Theorem 5.6**
>
> For {{< katex >}} A \in \mathbb{C}^{m \times m} {{< /katex >}}, {{< katex >}} |\det(A)| = \prod_{i=1}^{m} \sigma_i {{< /katex >}}.

> **Proof**
>
> The determinant of a product of square matrices is the product of the determinants of the factors. Furthermore, the determinant of a unitary matrix is always 1 in absolute value; this follows from the formula {{< katex >}} U^* U = I {{< /katex >}} and the property {{< katex >}} \det(U^*) = (\det(U))^* {{< /katex >}}. Therefore,
>
> {{< katex display >}} |\det(A)| = |\det(U \Sigma V^*)| = |\det(U)| \, |\det(\Sigma)| \, |\det(V^*)| = |\det(\Sigma)| = \prod_{i=1}^{m} \sigma_i. {{< /katex >}}

## Low-Rank Approximations

Another way to understand what the SVD is: consider how a matrix \\( A \\) can be represented as a sum of rank-one matrices.

> **Theorem 5.7**
>
> \\( A \\) is the sum of \\( r \\) rank-one matrices:
>
> {{< katex display >}} A = \sum_{j=1}^{r} \sigma_j u_j v_j^*. \tag{5.3} {{< /katex >}}

> **Proof**
>
> If we write \\( \Sigma \\) as a sum of \\( r \\) matrices {{< katex >}} \Sigma_j {{< /katex >}}, where {{< katex >}} \Sigma_j = \operatorname{diag}(0, \dots, 0, \sigma_j, 0, \dots, 0) {{< /katex >}}, then (5.3) follows from (4.3).

There are many ways to write an \\( m \times n \\) matrix as a sum of rank-one matrices. \\( A \\) is the sum of its \\( m \\) rows, or its \\( n \\) columns, or its \\( mn \\) entries. Gaussian elimination reduces \\( A \\) to the sum of a full rank-one matrix, a rank-one matrix whose first row and column are zero, a rank-one matrix whose first two rows and columns are zero, and so on.

Formula (5.3) has a deeper property than these: the \\( \nu \\)th partial sum captures as much of the energy of \\( A \\) as possible. This holds with "energy" defined by either the 2-norm or the Frobenius norm. To make it precise we pose the problem of best approximation of \\( A \\) by matrices of lower rank.

> **Theorem 5.8**
>
> For any \\( \nu \\) with {{< katex >}} 0 \le \nu \le r {{< /katex >}}, define
>
> {{< katex display >}} A_\nu = \sum_{j=1}^{\nu} \sigma_j u_j v_j^*; \tag{5.4} {{< /katex >}}
>
> if {{< katex >}} \nu = p = \min\{m, n\} {{< /katex >}}, define {{< katex >}} \sigma_{\nu+1} = 0 {{< /katex >}}. Then
>
> {{< katex display >}} \|A - A_\nu\|_2 = \inf_{\substack{B \in \mathbb{C}^{m \times n} \\ \operatorname{rank}(B) \le \nu}} \|A - B\|_2 = \sigma_{\nu+1}. {{< /katex >}}

> **Proof**
>
> Suppose there is some \\( B \\) with {{< katex >}} \operatorname{rank}(B) \le \nu {{< /katex >}} such that {{< katex >}} \|A - B\|_2 < \|A - A_\nu\|_2 = \sigma_{\nu+1} {{< /katex >}}. Then there is an \\( (n - \nu) \\)-dimensional subspace {{< katex >}} W \subseteq \mathbb{C}^n {{< /katex >}} such that {{< katex >}} w \in W \Rightarrow Bw = 0 {{< /katex >}}. Accordingly, for any \\( w \in W \\), we have {{< katex >}} Aw = (A - B)w {{< /katex >}} and
>
> {{< katex display >}} \|Aw\|_2 = \|(A - B)w\|_2 \le \|A - B\|_2 \|w\|_2 < \sigma_{\nu+1} \|w\|_2. {{< /katex >}}
>
> Thus \\( W \\) is an \\( (n - \nu) \\)-dimensional subspace where {{< katex >}} \|Aw\| < \sigma_{\nu+1} \|w\| {{< /katex >}}. But there is a \\( (\nu + 1) \\)-dimensional subspace where {{< katex >}} \|Aw\| \ge \sigma_{\nu+1} \|w\| {{< /katex >}}, namely the space spanned by the first \\( \nu + 1 \\) right singular vectors of \\( A \\). Since the sum of the dimensions of these spaces exceeds \\( n \\), there must be a nonzero vector lying in both, and this is a contradiction.

Theorem 5.8 has a geometric interpretation. What is the best approximation of a hyperellipsoid by a line segment? Take the line segment to be the longest axis. The best approximation by a two-dimensional ellipsoid? Take the ellipsoid spanned by the longest and second-longest axes. Continuing, at each step we improve the approximation by adding the largest axis of the hyperellipsoid not yet included. After \\( r \\) steps we have captured all of \\( A \\). This idea shows up in areas as far apart as image compression and functional analysis.

The analogous result for the Frobenius norm is stated without proof.

> **Theorem 5.9**
>
> For any \\( \nu \\) with {{< katex >}} 0 \le \nu \le r {{< /katex >}}, the matrix {{< katex >}} A_\nu {{< /katex >}} of (5.4) also satisfies
>
> {{< katex display >}} \|A - A_\nu\|_F = \inf_{\substack{B \in \mathbb{C}^{m \times n} \\ \operatorname{rank}(B) \le \nu}} \|A - B\|_F = \sqrt{\sigma_{\nu+1}^2 + \cdots + \sigma_r^2}. {{< /katex >}}

## Computation of the SVD

So far we have looked at properties of the SVD but not at how to compute it. The best methods are variants of the algorithms used for computing eigenvalues, and are covered in Lecture 31.

Once it can be computed, the SVD is a tool for all kinds of problems, and most of the theorems above have computational consequences:

- The best method for determining the rank of a matrix is to count the singular values greater than a judiciously chosen tolerance (Theorem 5.1).
- The most accurate method for finding an orthonormal basis of a range or a nullspace is via Theorem 5.2. (For both of these, QR factorization gives alternative algorithms that are faster but not always as accurate.)
- Theorem 5.3 is the standard method for computing {{< katex >}} \|A\|_2 {{< /katex >}}.
- Theorems 5.8 and 5.9 are the standards for computing low-rank approximations with respect to {{< katex >}} \| \cdot \|_2 {{< /katex >}} and {{< katex >}} \| \cdot \|_F {{< /katex >}}.

The SVD is also an ingredient in robust algorithms for least squares fitting, intersection of subspaces, regularization, and many other problems.
