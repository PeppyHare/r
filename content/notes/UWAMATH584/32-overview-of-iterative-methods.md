---
title: "Overview of Iterative Methods"
weight: 320
---

# Overview of Iterative Methods

With this lecture we leave direct methods, a classical and thoroughly understood subject, and turn to iterative methods, which are much less settled. These are the methods that seem likely to dominate large-scale computation in the future.

## Why Iterate?

The case for iterative algorithms rests on one fact: noniterative ("direct") algorithms for general matrices require {{< katex >}} O(m^3) {{< /katex >}} work. That is too much in two senses. In the absolute sense, {{< katex >}} m^3 {{< /katex >}} is huge when \\( m \\) is large. In the relative sense, the input to most matrix problems is only {{< katex >}} O(m^2) {{< /katex >}} numbers, so it seems unreasonable to have to spend {{< katex >}} O(m^3) {{< /katex >}} work to solve them.

A rough history of what dimension counted as "very large" for a dense, direct matrix computation:

| Year | Dimension | Era |
|------|-----------|-----|
| 1950 | {{< katex >}} m = 20 {{< /katex >}} | Wilkinson |
| 1965 | {{< katex >}} m = 200 {{< /katex >}} | Forsythe and Moler |
| 1980 | {{< katex >}} m = 2000 {{< /katex >}} | LINPACK |
| 1995 | {{< katex >}} m = 20000 {{< /katex >}} | LAPACK |

(The "Forsythe and Moler era" is named after an influential 1967 textbook; at that time a matrix with dimension in the hundreds stretched the limits of the available machines.)

Over these forty-five years the dimension of tractable matrix problems grew by a factor of {{< katex >}} 10^3 {{< /katex >}}. Over the same period computer hardware sped up by a factor of {{< katex >}} 10^9 {{< /katex >}}, from flops to gigaflops. Since {{< katex >}} 10^9 = (10^3)^3 {{< /katex >}}, this history is the {{< katex >}} O(m^3) {{< /katex >}} bottleneck of direct algorithms made visible.

Put differently: if matrix problems could be solved in {{< katex >}} O(m^2) {{< /katex >}} rather than {{< katex >}} O(m^3) {{< /katex >}} operations, some of the matrices treated today could be 10 to 100 times larger. That is the aim of matrix iterative methods. It is achieved for some matrices and not for others.

## Structure, Sparsity, and Black Boxes

It is not obvious that the {{< katex >}} O(m^3) {{< /katex >}} bottleneck can be beaten, and for "random" matrix problems it very likely cannot. But the large matrices that occur in practice are far from random, for a simple reason. Small matrices, of dimension 3 or 30, may arise directly with more or less arbitrary entries (the relations between three forces in a structure, or between thirty species in a chemical reaction). Large matrices usually arise indirectly, from the discretization of differential or integral equations. If \\( m \\) is very large, it is probably an approximation to \\( \infty \\). So most large matrices of computational interest are simpler than their huge number of entries suggests: they have some kind of structure, and over the years ways have been found to exploit it in more and more settings.

The most obvious structure is *sparsity*, a preponderance of zero entries (the opposite of *sparse* is *dense*). For example, a finite difference discretization of a partial differential equation may give a matrix of dimension {{< katex >}} m = 10^5 {{< /katex >}} with only {{< katex >}} \nu = 10 {{< /katex >}} nonzero entries per row. The iterative methods we discuss exploit this readily, because they use the matrix only in the form of a *black box*:

{{< katex display >}}
x \;\longrightarrow\; \boxed{\;\begin{matrix}\text{BLACK}\\ \text{BOX}\end{matrix}\;} \;\longrightarrow\; Ax.
{{< /katex >}}

The iterative algorithm needs nothing beyond the ability to compute \\( Ax \\) for any \\( x \\); in a program this is a procedure whose inner workings are of no concern to the designer of the iterative algorithm. (Some iterative algorithms also need {{< katex >}} A^* x {{< /katex >}}.) For a sparse \\( A \\), it is easy to write a procedure that computes \\( Ax \\) in {{< katex >}} O(\nu m) {{< /katex >}} rather than {{< katex >}} O(m^2) {{< /katex >}} operations. Contrast this with the algorithms of direct linear algebra, such as Gaussian or Householder triangularization, which manipulate matrix entries explicitly to introduce zeros and in doing so generally destroy sparsity.

Historically, sparsity has been the structure exploited most often in iterative matrix computations. (It is also exploited by fast direct methods such as nested dissection or minimal degree reordering, which the book does not cover.) More recently it has become clear that other kinds of structure can be exploited even when the matrices are dense. For example, the numerical solution of integral equations typically leads to dense matrix problems; in engineering these are called boundary element or panel methods. The coefficients of such matrices often have a great deal of regularity, and finding ways to take advantage of it, for instance by multipole methods or wavelet expansions, is an active research area. The black boxes that implement such methods may contain thousands of lines of code based on ideas that only specialists understand.

## Projection into Krylov Subspaces

The iterative methods in the rest of the book are all based on projecting an \\( m \\)-dimensional problem into a lower-dimensional Krylov subspace. Given a matrix \\( A \\) and a vector \\( b \\), the associated *Krylov sequence* is the set of vectors {{< katex >}} b, Ab, A^2 b, A^3 b, \ldots {{< /katex >}}, which the black box can compute in the form {{< katex >}} b, Ab, A(Ab), A(A(Ab)), \ldots {{< /katex >}}. The corresponding *Krylov subspaces* are the spaces spanned by successively larger groups of these vectors.

The algorithms we discuss are organized by two questions: is the problem a linear system or an eigenvalue problem, and is the matrix hermitian or not?

| | {{< katex >}} Ax = b {{< /katex >}} | {{< katex >}} Ax = \lambda x {{< /katex >}} |
|---|---|---|
| {{< katex >}} A = A^* {{< /katex >}} | CG | Lanczos |
| {{< katex >}} A \ne A^* {{< /katex >}} | GMRES, CGN, BCG et al. | Arnoldi |

(The field is full of acronyms. CG stands for conjugate gradients, and it requires \\( A \\) to be positive definite as well as hermitian.)

In each of these methods, projection into the Krylov subspaces reduces the original matrix problem to a sequence of matrix problems of dimensions {{< katex >}} n = 1, 2, 3, \ldots {{< /katex >}}. When \\( A \\) is hermitian the reduced matrices are tridiagonal; in the nonhermitian case they are Hessenberg. The Arnoldi iteration, for example, approximates eigenvalues of a large matrix by computing eigenvalues of certain Hessenberg matrices of successively larger dimensions.

## Number of Steps, Work per Step, and Preconditioning

Gaussian elimination, QR factorization, and most other algorithms of dense linear algebra follow the same pattern: \\( O(m) \\) steps, each requiring {{< katex >}} O(m^2) {{< /katex >}} work, for a total of {{< katex >}} O(m^3) {{< /katex >}}. (These figures, especially the second, may change on a parallel computer.) For iterative methods the same figures apply, but now as a typical worst case. When iterative methods succeed, they do so by reducing one or both of the factors.

**Number of steps.** The number of steps needed to converge to a satisfactory precision typically depends on spectral properties of \\( A \\), with "spectral" interpreted broadly. For example:

- The conjugate gradient iteration is guaranteed to solve a hermitian positive definite system \\( Ax = b \\) quickly if the eigenvalues of \\( A \\) are clustered well away from the origin.
- The Lanczos iteration is guaranteed to compute certain eigenvalues of a real hermitian matrix quickly if those eigenvalues are well separated from the rest of the spectrum (and the starting vector is suitably generic).

The analysis of convergence rates rests on approximation theory: the convergence of Krylov subspace iterations is closely related to problems of approximating functions \\( f(z) \\) by polynomials \\( p(z) \\) on subsets of the real axis or the complex plane.

**Work per step.** This depends mainly on the structure of the matrix and on how well the {{< katex >}} x \mapsto Ax {{< /katex >}} black box takes advantage of it.

**The ideal and the typical.** The ideal iterative method reduces the number of steps from \\( m \\) to \\( O(1) \\) and the work per step from {{< katex >}} O(m^2) {{< /katex >}} to \\( O(m) \\), so that the total work drops from {{< katex >}} O(m^3) {{< /katex >}} to \\( O(m) \\). Such speedups do occur in practice, but a more typical improvement is from {{< katex >}} O(m^3) {{< /katex >}} to {{< katex >}} O(m^2) {{< /katex >}}. In a practical large-scale engineering computation of the mid-1990s where iterative methods succeed, a typical result is that they beat direct algorithms by a factor on the order of 10. As machines get faster and \\( m \\) grows, this factor will grow and iterative algorithms will matter more: the faster the computer, the greater the importance of speed of algorithms.

(Although "Preconditioning" appears in the section title, the book does not discuss it here; it is the subject of Lecture 40.)

## Exact vs. Approximate Solutions

Matrix iterative methods are approximate: in principle they do not deliver exact answers even in the absence of rounding errors, at least when run for the number of steps that is of practical interest. This can make newcomers uneasy, as if iteration were an "engineering solution" lacking elegance and reliability. The unease fades with familiarity. Direct methods are also inexact on a computer: the best we hope for is accuracy to machine precision. Since iterative methods can also be run to the full accuracy of machine precision, the fact that they are approximate in principle matters little. And the ideas involved are some of the most beautiful in numerical linear algebra.

Figure 32.1 illustrates this schematically.

<p align="center"> <img alt="Figure 32.1: residual norm against work for a direct and an iterative method" src="/r/img/amath584/fig32-1-direct-vs-iterative.svg" width="75%" /> </p>

<p align="center"><em>Figure 32.1. Schematic of the residual norm (log scale) against work. The iterative method (dashed) descends steadily to machine precision; the direct method (solid) stays at {{< katex >}} O(1) {{< /katex >}} until its {{< katex >}} O(m^3) {{< /katex >}} operations are done.</em></p>

Under favorable circumstances the iterative method converges geometrically until the residual is {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}}, where it levels off. The direct method makes no progress at all until {{< katex >}} O(m^3) {{< /katex >}} operations are complete, at which point the residual drops in one step to {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}} as well. Both end in the same place; the iterative method gets there sooner.

## Direct Methods That Beat \\( O(m^3) \\)

There do exist direct algorithms (finite, and in principle exact) that solve \\( Ax = b \\) and related problems for dense matrices in fewer than {{< katex >}} O(m^3) {{< /katex >}} operations. The first was discovered in 1969 by Volker Strassen, who reduced Gauss's exponent of 3 to {{< katex >}} \log_2(7) \approx 2.81 {{< /katex >}}. Later improvements brought the best known exponent (as of the book's writing) down to {{< katex >}} \approx 2.376 {{< /katex >}}, due to Coppersmith and Winograd.

Figure 32.2 plots the best known exponent for the direct solution of \\( Ax = b \\) (equivalently, for computing {{< katex >}} A^{-1} {{< /katex >}}, \\( AB \\), or \\( \det A \\)) for \\( m \times m \\) matrices as a function of time.

<p align="center"> <img alt="Figure 32.2: best known exponent for dense matrix problems as a function of year" src="/r/img/amath584/fig32-2-exponent-history.svg" width="75%" /> </p>

<p align="center"><em>Figure 32.2. History of the best known exponent up to the mid-1990s: 3 until Strassen's 1969 result, a cluster of improvements around 1980 bringing it to about 2.5, and 2.376 by the late 1980s.</em></p>

So far these fast algorithms have had negligible impact on practical computation, for two reasons:

1. Little is known in general about their stability properties.
2. More fundamentally, the crossover values of \\( m \\) at which they begin to beat standard methods are exceedingly high. Strassen's {{< katex >}} m^{2.81} {{< /katex >}} algorithm can be made to beat Gaussian elimination for \\( m \\) as low as 100, but because 2.81 is so close to 3, the gain never becomes dramatic for practical \\( m \\). The methods with much lower exponents have such large constant factors that they are slower than Gaussian elimination for every \\( m \\) attainable on current computers.

What will happen in the future, nobody knows. It is possible that someone will discover a "fast matrix inverse" that solves \\( Ax = b \\) in {{< katex >}} m^2 \log m {{< /katex >}} floating point operations. Such a development would trigger the greatest upheaval in the history of numerical computation.
