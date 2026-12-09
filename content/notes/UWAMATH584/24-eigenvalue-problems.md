---
title: "Eigenvalue Problems"
weight: 240
---

# Eigenvalue Problems

The best eigenvalue algorithms are powerful but far from obvious. Before getting to them, we review the mathematics of eigenvalues and eigenvectors. The algorithms begin in Lecture 25.

## Eigenvalues and Eigenvectors

Let {{< katex >}} A \in \mathbb{C}^{m \times m} {{< /katex >}} be a square matrix. A nonzero vector {{< katex >}} x \in \mathbb{C}^m {{< /katex >}} is an *eigenvector* of {{< katex >}} A {{< /katex >}}, and {{< katex >}} \lambda \in \mathbb{C} {{< /katex >}} is its corresponding *eigenvalue*, if

{{< katex display >}}
Ax = \lambda x. \tag{24.1}
{{< /katex >}}

The idea is that on certain subspaces {{< katex >}} S {{< /katex >}} of {{< katex >}} \mathbb{C}^m {{< /katex >}}, the action of {{< katex >}} A {{< /katex >}} looks like multiplication by a scalar. Such a subspace is an *eigenspace*, and every nonzero {{< katex >}} x \in S {{< /katex >}} is an eigenvector.

The set of all eigenvalues of {{< katex >}} A {{< /katex >}} is the *spectrum* of {{< katex >}} A {{< /katex >}}, a subset of {{< katex >}} \mathbb{C} {{< /katex >}} written {{< katex >}} \Lambda(A) {{< /katex >}}.

Eigenvalue problems are different in kind from the linear systems and least squares problems of the earlier lectures. For a system of equations, the domain and range of {{< katex >}} A {{< /katex >}} can be different spaces. The Vandermonde matrix of Example 1.1 maps {{< katex >}} n {{< /katex >}}-vectors of polynomial coefficients to {{< katex >}} m {{< /katex >}}-vectors of sampled values, and asking for its eigenvalues would be meaningless. Eigenvalues only make sense when the domain and range are the same space. This matches how they are used: in applications where a matrix is compounded with itself, explicitly as a power {{< katex >}} A^k {{< /katex >}} or implicitly in a function such as {{< katex >}} e^{tA} {{< /katex >}}.

Eigenvalues and eigenvectors are useful for two broad reasons.

- **Algorithmic.** Eigenvalue analysis can reduce a coupled system to a collection of scalar problems.
- **Physical.** Eigenvalue analysis gives insight into evolving systems governed by linear equations. The standard examples are *resonance* (musical instruments that are struck, plucked, or bowed) and *stability* (fluid flows subject to small perturbations). In these settings eigenvalues are most informative about behavior for large times {{< katex >}} t {{< /katex >}}.

## Eigenvalue Decomposition

An *eigenvalue decomposition* of a square matrix {{< katex >}} A {{< /katex >}}, mentioned already in (5.1), is a factorization

{{< katex display >}}
A = X \Lambda X^{-1}, \tag{24.2}
{{< /katex >}}

where {{< katex >}} X {{< /katex >}} is nonsingular and {{< katex >}} \Lambda {{< /katex >}} is diagonal. Such a factorization does not always exist, as we see below.

Equivalently,

{{< katex display >}}
AX = X\Lambda, \tag{24.3}
{{< /katex >}}

that is,

{{< katex display >}}
\begin{bmatrix} \\ & A & \\ \\ \end{bmatrix}
\left[ \begin{array}{c|c|c|c} \\ x_1 & x_2 & \cdots & x_m \\ \\ \end{array} \right]
=
\left[ \begin{array}{c|c|c|c} \\ x_1 & x_2 & \cdots & x_m \\ \\ \end{array} \right]
\begin{bmatrix} \lambda_1 \\ & \lambda_2 \\ & & \ddots \\ & & & \lambda_m \end{bmatrix}.
{{< /katex >}}

Reading this column by column, if {{< katex >}} x_j {{< /katex >}} is the {{< katex >}} j {{< /katex >}}th column of {{< katex >}} X {{< /katex >}} and {{< katex >}} \lambda_j {{< /katex >}} is the {{< katex >}} j {{< /katex >}}th diagonal entry of {{< katex >}} \Lambda {{< /katex >}}, then {{< katex >}} A x_j = \lambda_j x_j {{< /katex >}}. So the columns of {{< katex >}} X {{< /katex >}} are eigenvectors of {{< katex >}} A {{< /katex >}} and the diagonal entries of {{< katex >}} \Lambda {{< /katex >}} are the corresponding eigenvalues.

The eigenvalue decomposition is a change of basis to "eigenvector coordinates." If {{< katex >}} Ax = b {{< /katex >}} and {{< katex >}} A = X \Lambda X^{-1} {{< /katex >}}, then

{{< katex display >}}
(X^{-1} b) = \Lambda (X^{-1} x). \tag{24.4}
{{< /katex >}}

To compute {{< katex >}} Ax {{< /katex >}} we can therefore expand {{< katex >}} x {{< /katex >}} in the basis of columns of {{< katex >}} X {{< /katex >}}, apply the diagonal matrix {{< katex >}} \Lambda {{< /katex >}}, and read the result as the coefficients of a linear combination of the columns of {{< katex >}} X {{< /katex >}}.

## Geometric Multiplicity

The eigenvectors belonging to a single eigenvalue, together with the zero vector, form a subspace of {{< katex >}} \mathbb{C}^m {{< /katex >}}: an eigenspace. For an eigenvalue {{< katex >}} \lambda {{< /katex >}} of {{< katex >}} A {{< /katex >}} we write this eigenspace as {{< katex >}} E_\lambda {{< /katex >}}. It is an example of an *invariant subspace* of {{< katex >}} A {{< /katex >}}, meaning {{< katex >}} A E_\lambda \subseteq E_\lambda {{< /katex >}}.

The dimension of {{< katex >}} E_\lambda {{< /katex >}} is the maximum number of linearly independent eigenvectors that share the eigenvalue {{< katex >}} \lambda {{< /katex >}}. This number is the *geometric multiplicity* of {{< katex >}} \lambda {{< /katex >}}. Equivalently, it is the dimension of the nullspace of {{< katex >}} A - \lambda I {{< /katex >}}, since that nullspace is exactly {{< katex >}} E_\lambda {{< /katex >}}.

## Characteristic Polynomial

The *characteristic polynomial* of {{< katex >}} A \in \mathbb{C}^{m \times m} {{< /katex >}}, written {{< katex >}} p_A {{< /katex >}} or just {{< katex >}} p {{< /katex >}}, is the degree {{< katex >}} m {{< /katex >}} polynomial

{{< katex display >}}
p_A(z) = \det(zI - A). \tag{24.5}
{{< /katex >}}

Because of where the minus sign sits, {{< katex >}} p {{< /katex >}} is *monic*: the coefficient of its degree {{< katex >}} m {{< /katex >}} term is 1.

> **Theorem 24.1**
>
> {{< katex >}} \lambda {{< /katex >}} is an eigenvalue of {{< katex >}} A {{< /katex >}} if and only if {{< katex >}} p_A(\lambda) = 0 {{< /katex >}}.

> **Proof**
>
> This is the definition of an eigenvalue, unwound:
>
> {{< katex display >}}
\begin{aligned}
\lambda \text{ is an eigenvalue} &\iff \text{there is a nonzero vector } x \text{ such that } \lambda x - Ax = 0 \\
&\iff \lambda I - A \text{ is singular} \\
&\iff \det(\lambda I - A) = 0.
\end{aligned}
{{< /katex >}}

An important consequence: **even if a matrix is real, some of its eigenvalues may be complex**, since a real polynomial can have complex roots. Physically, this corresponds to the fact that real dynamical systems can oscillate as well as grow or decay. Algorithmically, it means the output of an eigenvalue computation may have to be complex even when the input is real.

## Algebraic Multiplicity

By the fundamental theorem of algebra, we can factor {{< katex >}} p_A {{< /katex >}} as

{{< katex display >}}
p_A(z) = (z - \lambda_1)(z - \lambda_2) \cdots (z - \lambda_m) \tag{24.6}
{{< /katex >}}

for some numbers {{< katex >}} \lambda_j \in \mathbb{C} {{< /katex >}}. By Theorem 24.1, each {{< katex >}} \lambda_j {{< /katex >}} is an eigenvalue of {{< katex >}} A {{< /katex >}}, and every eigenvalue of {{< katex >}} A {{< /katex >}} appears in the list. An eigenvalue may appear more than once. The *algebraic multiplicity* of an eigenvalue {{< katex >}} \lambda {{< /katex >}} is its multiplicity as a root of {{< katex >}} p_A {{< /katex >}}. An eigenvalue is *simple* if its algebraic multiplicity is 1.

The factorization (24.6) immediately counts the eigenvalues.

> **Theorem 24.2**
>
> If {{< katex >}} A \in \mathbb{C}^{m \times m} {{< /katex >}}, then {{< katex >}} A {{< /katex >}} has {{< katex >}} m {{< /katex >}} eigenvalues, counted with algebraic multiplicity. In particular, if the roots of {{< katex >}} p_A {{< /katex >}} are simple, then {{< katex >}} A {{< /katex >}} has {{< katex >}} m {{< /katex >}} distinct eigenvalues.

In particular, every matrix has at least one eigenvalue.

The algebraic multiplicity of an eigenvalue is always at least as large as its geometric multiplicity. Proving this takes a short detour through similarity transformations.

## Similarity Transformations

If {{< katex >}} X \in \mathbb{C}^{m \times m} {{< /katex >}} is nonsingular, the map {{< katex >}} A \mapsto X^{-1} A X {{< /katex >}} is a *similarity transformation* of {{< katex >}} A {{< /katex >}}. Two matrices {{< katex >}} A {{< /katex >}} and {{< katex >}} B {{< /katex >}} are *similar* if one is a similarity transformation of the other, i.e., if there is a nonsingular {{< katex >}} X \in \mathbb{C}^{m \times m} {{< /katex >}} with {{< katex >}} B = X^{-1} A X {{< /katex >}}. Just as in the special case of the diagonalization (24.2), any similarity transformation is a change of basis.

Similar matrices share many properties.

> **Theorem 24.3**
>
> If {{< katex >}} X {{< /katex >}} is nonsingular, then {{< katex >}} A {{< /katex >}} and {{< katex >}} X^{-1} A X {{< /katex >}} have the same characteristic polynomial, eigenvalues, and algebraic and geometric multiplicities.

> **Proof**
>
> The characteristic polynomials agree by direct computation:
>
> {{< katex display >}}
\begin{aligned}
p_{X^{-1}AX}(z) &= \det(zI - X^{-1} A X) = \det(X^{-1}(zI - A)X) \\
&= \det(X^{-1}) \det(zI - A) \det(X) = \det(zI - A) = p_A(z).
\end{aligned}
{{< /katex >}}
>
> Since the characteristic polynomials agree, so do the eigenvalues and their algebraic multiplicities. For the geometric multiplicities, one checks that if {{< katex >}} E_\lambda {{< /katex >}} is an eigenspace for {{< katex >}} A {{< /katex >}}, then {{< katex >}} X^{-1} E_\lambda {{< /katex >}} is an eigenspace for {{< katex >}} X^{-1} A X {{< /katex >}}, and conversely. Since {{< katex >}} X^{-1} {{< /katex >}} is nonsingular, the two spaces have the same dimension.

Now we can relate the two kinds of multiplicity.

> **Theorem 24.4**
>
> The algebraic multiplicity of an eigenvalue {{< katex >}} \lambda {{< /katex >}} is at least as great as its geometric multiplicity.

> **Proof**
>
> Let {{< katex >}} n {{< /katex >}} be the geometric multiplicity of {{< katex >}} \lambda {{< /katex >}} for the matrix {{< katex >}} A {{< /katex >}}. Form an {{< katex >}} m \times n {{< /katex >}} matrix {{< katex >}} \hat{V} {{< /katex >}} whose {{< katex >}} n {{< /katex >}} columns are an orthonormal basis of the eigenspace {{< katex >}} \{x : Ax = \lambda x\} {{< /katex >}}. Extend {{< katex >}} \hat{V} {{< /katex >}} to a square unitary matrix {{< katex >}} V {{< /katex >}}. Then {{< katex >}} V^* A V {{< /katex >}} has the form
>
> {{< katex display >}}
B = V^* A V = \begin{bmatrix} \lambda I & C \\ 0 & D \end{bmatrix}, \tag{24.7}
{{< /katex >}}
>
> where {{< katex >}} I {{< /katex >}} is the {{< katex >}} n \times n {{< /katex >}} identity, {{< katex >}} C {{< /katex >}} is {{< katex >}} n \times (m-n) {{< /katex >}}, and {{< katex >}} D {{< /katex >}} is {{< katex >}} (m-n) \times (m-n) {{< /katex >}}. (The first {{< katex >}} n {{< /katex >}} columns of {{< katex >}} AV {{< /katex >}} are {{< katex >}} \lambda \hat{V} {{< /katex >}}, and {{< katex >}} V^* \hat{V} {{< /katex >}} is the first {{< katex >}} n {{< /katex >}} columns of the identity.) By the definition of the determinant,
>
> {{< katex display >}}
\det(zI - B) = \det(zI - \lambda I) \det(zI - D) = (z - \lambda)^n \det(zI - D).
{{< /katex >}}
>
> So the algebraic multiplicity of {{< katex >}} \lambda {{< /katex >}} as an eigenvalue of {{< katex >}} B {{< /katex >}} is at least {{< katex >}} n {{< /katex >}}. Similarity transformations preserve multiplicities (Theorem 24.3), so the same holds for {{< katex >}} A {{< /katex >}}.

## Defective Eigenvalues and Matrices

A generic matrix has algebraic and geometric multiplicities that are equal (all of them 1), but this is not true of every matrix.

### Example 24.1

Consider

{{< katex display >}}
A = \begin{bmatrix} 2 & & \\ & 2 & \\ & & 2 \end{bmatrix}, \qquad
B = \begin{bmatrix} 2 & 1 & \\ & 2 & 1 \\ & & 2 \end{bmatrix}.
{{< /katex >}}

Both have characteristic polynomial {{< katex >}} (z-2)^3 {{< /katex >}}, so each has the single eigenvalue {{< katex >}} \lambda = 2 {{< /katex >}} with algebraic multiplicity 3. For {{< katex >}} A {{< /katex >}} we can choose three independent eigenvectors, for example {{< katex >}} e_1, e_2, e_3 {{< /katex >}}, so the geometric multiplicity is also 3. For {{< katex >}} B {{< /katex >}} the only eigenvectors are scalar multiples of {{< katex >}} e_1 {{< /katex >}}, so the geometric multiplicity is only 1.

An eigenvalue whose algebraic multiplicity exceeds its geometric multiplicity is a *defective eigenvalue*. A matrix with one or more defective eigenvalues is a *defective matrix*.

Any diagonal matrix is nondefective: both multiplicities of an eigenvalue {{< katex >}} \lambda {{< /katex >}} equal the number of times it occurs on the diagonal.

## Diagonalizability

The nondefective matrices are exactly the matrices that have an eigenvalue decomposition (24.2).

> **Theorem 24.5**
>
> An {{< katex >}} m \times m {{< /katex >}} matrix {{< katex >}} A {{< /katex >}} is nondefective if and only if it has an eigenvalue decomposition {{< katex >}} A = X \Lambda X^{-1} {{< /katex >}}.

> **Proof**
>
> ({{< katex >}} \Longleftarrow {{< /katex >}}) Given {{< katex >}} A = X \Lambda X^{-1} {{< /katex >}}, Theorem 24.3 says {{< katex >}} \Lambda {{< /katex >}} is similar to {{< katex >}} A {{< /katex >}}, with the same eigenvalues and the same multiplicities. Since {{< katex >}} \Lambda {{< /katex >}} is diagonal it is nondefective, and so {{< katex >}} A {{< /katex >}} is too.
>
> ({{< katex >}} \Longrightarrow {{< /katex >}}) A nondefective matrix must have {{< katex >}} m {{< /katex >}} linearly independent eigenvectors: eigenvectors with different eigenvalues are linearly independent, and each eigenvalue contributes as many linearly independent eigenvectors as its multiplicity. Put these {{< katex >}} m {{< /katex >}} eigenvectors into the columns of a matrix {{< katex >}} X {{< /katex >}}. Then {{< katex >}} X {{< /katex >}} is nonsingular and {{< katex >}} A = X \Lambda X^{-1} {{< /katex >}}.

Because of this theorem, another word for nondefective is *diagonalizable*.

Does a diagonalizable {{< katex >}} A {{< /katex >}} "behave like" its diagonal form {{< katex >}} \Lambda {{< /katex >}}? It depends on what behavior we measure and on the condition number of the eigenvector matrix {{< katex >}} X {{< /katex >}}. If {{< katex >}} X {{< /katex >}} is highly ill-conditioned, a lot of information can be lost in passing from {{< katex >}} A {{< /katex >}} to {{< katex >}} \Lambda {{< /katex >}}. This is taken up under nonnormality in Lecture 34.

## Determinant and Trace

The *trace* of {{< katex >}} A \in \mathbb{C}^{m \times m} {{< /katex >}} is the sum of its diagonal elements: {{< katex >}} \operatorname{tr}(A) = \sum_{j=1}^m a_{jj} {{< /katex >}}. Both the trace and the determinant are simple functions of the eigenvalues.

> **Theorem 24.6**
>
> The determinant {{< katex >}} \det(A) {{< /katex >}} and trace {{< katex >}} \operatorname{tr}(A) {{< /katex >}} are equal to the product and the sum of the eigenvalues of {{< katex >}} A {{< /katex >}}, respectively, counted with algebraic multiplicity:
>
> {{< katex display >}}
\det(A) = \prod_{j=1}^m \lambda_j, \qquad \operatorname{tr}(A) = \sum_{j=1}^m \lambda_j. \tag{24.8}
{{< /katex >}}

> **Proof**
>
> From (24.5) and (24.6),
>
> {{< katex display >}}
\det(A) = (-1)^m \det(-A) = (-1)^m p_A(0) = \prod_{j=1}^m \lambda_j,
{{< /katex >}}
>
> which is the first formula. For the second, (24.5) shows that the coefficient of the {{< katex >}} z^{m-1} {{< /katex >}} term of {{< katex >}} p_A {{< /katex >}} is the negative of the sum of the diagonal elements of {{< katex >}} A {{< /katex >}}, that is, {{< katex >}} -\operatorname{tr}(A) {{< /katex >}}. From (24.6), the same coefficient is {{< katex >}} -\sum_{j=1}^m \lambda_j {{< /katex >}}. Hence {{< katex >}} \operatorname{tr}(A) = \sum_{j=1}^m \lambda_j {{< /katex >}}.

## Unitary Diagonalization

Sometimes an {{< katex >}} m \times m {{< /katex >}} matrix not only has {{< katex >}} m {{< /katex >}} linearly independent eigenvectors, but these can be chosen orthogonal. Then {{< katex >}} A {{< /katex >}} is *unitarily diagonalizable*: there is a unitary matrix {{< katex >}} Q {{< /katex >}} such that

{{< katex display >}}
A = Q \Lambda Q^*. \tag{24.9}
{{< /katex >}}

This is at once an eigenvalue decomposition and a singular value decomposition, apart from the signs (possibly complex) of the entries of {{< katex >}} \Lambda {{< /katex >}}.

We have already met one class of unitarily diagonalizable matrices, the hermitian matrices. The following is a consequence of Theorem 24.9 below.

> **Theorem 24.7**
>
> A hermitian matrix is unitarily diagonalizable, and its eigenvalues are real.

Hermitian matrices are not the only ones. Skew-hermitian matrices, unitary matrices, circulant matrices, and any of these plus a multiple of the identity are also unitarily diagonalizable. The whole class has a neat characterization. A matrix {{< katex >}} A {{< /katex >}} is *normal* if {{< katex >}} A^* A = A A^* {{< /katex >}}, and the following is a standard result (stated without proof).

> **Theorem 24.8**
>
> A matrix is unitarily diagonalizable if and only if it is normal.

## Schur Factorization

The factorization that is most useful in numerical analysis is one that exists for every square matrix, defective or not. A *Schur factorization* of a matrix {{< katex >}} A {{< /katex >}} is a factorization

{{< katex display >}}
A = Q T Q^*, \tag{24.10}
{{< /katex >}}

where {{< katex >}} Q {{< /katex >}} is unitary and {{< katex >}} T {{< /katex >}} is upper-triangular. Since {{< katex >}} A {{< /katex >}} and {{< katex >}} T {{< /katex >}} are similar, the eigenvalues of {{< katex >}} A {{< /katex >}} necessarily appear on the diagonal of {{< katex >}} T {{< /katex >}}.

> **Theorem 24.9**
>
> Every square matrix {{< katex >}} A {{< /katex >}} has a Schur factorization.

> **Proof**
>
> By induction on the dimension {{< katex >}} m {{< /katex >}} of {{< katex >}} A {{< /katex >}}. The case {{< katex >}} m = 1 {{< /katex >}} is trivial, so suppose {{< katex >}} m \ge 2 {{< /katex >}}. Let {{< katex >}} x {{< /katex >}} be any eigenvector of {{< katex >}} A {{< /katex >}}, with eigenvalue {{< katex >}} \lambda {{< /katex >}}. Normalize {{< katex >}} x {{< /katex >}} and make it the first column of a unitary matrix {{< katex >}} U {{< /katex >}}. Then, just as in (24.7), the product {{< katex >}} U^* A U {{< /katex >}} has the form
>
> {{< katex display >}}
U^* A U = \begin{bmatrix} \lambda & B \\ 0 & C \end{bmatrix}.
{{< /katex >}}
>
> By the inductive hypothesis, {{< katex >}} C {{< /katex >}} has a Schur factorization {{< katex >}} V T V^* {{< /katex >}}. Now set
>
> {{< katex display >}}
Q = U \begin{bmatrix} 1 & 0 \\ 0 & V \end{bmatrix}.
{{< /katex >}}
>
> This is a unitary matrix, and
>
> {{< katex display >}}
Q^* A Q = \begin{bmatrix} \lambda & BV \\ 0 & T \end{bmatrix},
{{< /katex >}}
>
> which is upper-triangular. This is the Schur factorization we want.

Theorem 24.7 follows: if {{< katex >}} A {{< /katex >}} is hermitian, then {{< katex >}} T = Q^* A Q {{< /katex >}} is hermitian as well as upper-triangular, so it is diagonal with real diagonal entries.

## Eigenvalue-Revealing Factorizations

We have now seen three *eigenvalue-revealing factorizations*, each of which reduces a matrix to a form that displays its eigenvalues explicitly.

- A diagonalization {{< katex >}} A = X \Lambda X^{-1} {{< /katex >}} exists if and only if {{< katex >}} A {{< /katex >}} is nondefective.
- A unitary diagonalization {{< katex >}} A = Q \Lambda Q^* {{< /katex >}} exists if and only if {{< katex >}} A {{< /katex >}} is normal.
- A unitary triangularization (Schur factorization) {{< katex >}} A = Q T Q^* {{< /katex >}} always exists.

To compute eigenvalues, we construct one of these factorizations. In general it will be the Schur factorization, because it applies to every matrix without restriction, and because it is built from unitary transformations, which tend to give numerically stable algorithms. If {{< katex >}} A {{< /katex >}} is normal, the Schur form comes out diagonal. If {{< katex >}} A {{< /katex >}} is hermitian, we can exploit the symmetry throughout the computation and reduce {{< katex >}} A {{< /katex >}} to diagonal form with half the work, or less, of the general case.
