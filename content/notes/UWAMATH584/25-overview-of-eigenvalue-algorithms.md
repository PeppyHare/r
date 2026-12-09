---
title: "Overview of Eigenvalue Algorithms"
weight: 250
---

# Overview of Eigenvalue Algorithms

Lectures 25 through 30 cover the classical "direct" algorithms for computing eigenvalues and eigenvectors, along with a few modern variants. Most of them work in two phases: a preliminary reduction from a full matrix to a structured form, followed by an iteration that converges to the answer. Here we lay out that two-phase structure and explain why it pays off.

## Shortcomings of Obvious Algorithms

The definitions of eigenvalues and eigenvectors are simple, but the good ways to compute them are not the obvious ones.

**Characteristic polynomial.** The first idea is to compute the coefficients of the characteristic polynomial and hand them to a rootfinder. As noted in Lecture 15, this is a bad strategy: polynomial rootfinding is ill-conditioned in general, even when the underlying eigenvalue problem is well-conditioned. (This is also why polynomial rootfinding is not a mainstream topic in scientific computing. It is rarely the best route to solving an applied problem.)

**Power iteration.** A second idea uses the fact that the sequence

{{< katex display >}}
\frac{x}{\|x\|}, \quad \frac{Ax}{\|Ax\|}, \quad \frac{A^2 x}{\|A^2 x\|}, \quad \frac{A^3 x}{\|A^3 x\|}, \quad \ldots
{{< /katex >}}

converges, under certain assumptions, to an eigenvector for the eigenvalue of {{< katex >}} A {{< /katex >}} that is largest in absolute value. This is *power iteration*. It is famous but not effective for general use: except for special matrices, it is very slow.

**What works instead.** The best general purpose algorithms compute an eigenvalue-revealing factorization of {{< katex >}} A {{< /katex >}}, in which the eigenvalues appear as entries of one of the factors. Lecture 24 gave three: diagonalization, unitary diagonalization, and unitary triangularization (Schur factorization). In practice, eigenvalues are computed by constructing one of these. Conceptually, that means applying a sequence of transformations to {{< katex >}} A {{< /katex >}} that introduce zeros where they are needed, just as in the algorithms for linear systems and least squares. Numerical linear algebra is largely one technique applied over and over: putting zeros into matrices.

## A Fundamental Difficulty

There is one new ingredient, though. Algebra seems to rule out any algorithm of this kind succeeding.

Eigenvalue problems reduce to polynomial rootfinding problems, and the converse is also true: any polynomial rootfinding problem can be stated as an eigenvalue problem. Take the monic polynomial

{{< katex display >}}
p(z) = z^m + a_{m-1} z^{m-1} + \cdots + a_1 z + a_0. \tag{25.1}
{{< /katex >}}

Expanding in minors shows that {{< katex >}} p(z) {{< /katex >}} equals {{< katex >}} (-1)^m {{< /katex >}} times the determinant of the {{< katex >}} m \times m {{< /katex >}} matrix

{{< katex display >}}
\begin{bmatrix}
-z & & & & & -a_0 \\
1 & -z & & & & -a_1 \\
& 1 & -z & & & -a_2 \\
& & 1 & \ddots & & \vdots \\
& & & \ddots & -z & -a_{m-2} \\
& & & & 1 & (-z - a_{m-1})
\end{bmatrix}. \tag{25.2}
{{< /katex >}}

So the roots of {{< katex >}} p {{< /katex >}} are the eigenvalues of the matrix

{{< katex display >}}
A = \begin{bmatrix}
0 & & & & & -a_0 \\
1 & 0 & & & & -a_1 \\
& 1 & 0 & & & -a_2 \\
& & 1 & \ddots & & \vdots \\
& & & \ddots & 0 & -a_{m-2} \\
& & & & 1 & -a_{m-1}
\end{bmatrix}. \tag{25.3}
{{< /katex >}}

We can also reach (25.3) without (25.2): if {{< katex >}} z {{< /katex >}} is a root of {{< katex >}} p {{< /katex >}}, then by (25.1) the row vector {{< katex >}} (1, z, z^2, \ldots, z^{m-1}) {{< /katex >}} is a left eigenvector of {{< katex >}} A {{< /katex >}} with eigenvalue {{< katex >}} z {{< /katex >}}. The matrix {{< katex >}} A {{< /katex >}} is a *companion matrix* corresponding to {{< katex >}} p {{< /katex >}}.

Now the difficulty is clear. There is no formula for the roots of an arbitrary polynomial in terms of its coefficients. This is one of the major results of nineteenth-century mathematics, due to Abel, Galois, and others. Abel proved in 1824 that no analogue of the quadratic formula can exist for polynomials of degree 5 or more.

> **Theorem 25.1**
>
> For any {{< katex >}} m \ge 5 {{< /katex >}}, there is a polynomial {{< katex >}} p(z) {{< /katex >}} of degree {{< katex >}} m {{< /katex >}} with rational coefficients that has a real root {{< katex >}} p(r) = 0 {{< /katex >}} with the property that {{< katex >}} r {{< /katex >}} cannot be written using any expression involving rational numbers, addition, subtraction, multiplication, division, and {{< katex >}} k {{< /katex >}}th roots.

(The book states this without proof.) The consequence is that even in exact arithmetic, no computer program could produce the exact roots of an arbitrary polynomial in a finite number of steps. Since rootfinding is a special case of the eigenvalue problem, the same holds for computing eigenvalues of matrices.

This does not prevent us from writing a good eigenvalue solver. It does mean the solver cannot be of the same kind as our linear system solvers. Householder reflections and Gaussian elimination would solve linear systems exactly in finitely many steps if carried out in exact arithmetic. By contrast,

> **Any eigenvalue solver must be iterative.**

The goal of an eigenvalue solver is to produce *sequences of numbers that converge rapidly towards eigenvalues*. In this sense eigenvalue computations are more typical of scientific computing than the solution of linear systems is.

Having to iterate sounds discouraging, but the available algorithms converge extraordinarily fast. In most cases the number of correct digits doubles or triples at every step. So although computing eigenvalues is "unsolvable" in principle, in practice it costs only a small constant factor more than solving a linear system, typically a factor closer to 1 than to 10. In theory, the operation count depends on {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} only through terms as weak as {{< katex >}} \log(\lvert \log(\epsilon_{\text{machine}}) \rvert) {{< /katex >}}.

## Schur Factorization and Diagonalization

Most general purpose eigenvalue algorithms in use today compute the Schur factorization. We obtain {{< katex >}} A = Q T Q^* {{< /katex >}} by applying a sequence of elementary unitary similarity transformations {{< katex >}} X \mapsto Q_j^* X Q_j {{< /katex >}}, so that the product

{{< katex display >}}
\underbrace{Q_j^* \cdots Q_2^* Q_1^*}_{Q^*} \, A \, \underbrace{Q_1 Q_2 \cdots Q_j}_{Q} \tag{25.4}
{{< /katex >}}

converges to an upper-triangular matrix {{< katex >}} T {{< /katex >}} as {{< katex >}} j \to \infty {{< /katex >}}.

**Real nonsymmetric matrices.** If {{< katex >}} A {{< /katex >}} is real but not symmetric, it may have complex eigenvalues in conjugate pairs, and then its Schur form is complex. An algorithm that computes the Schur factorization must therefore be able to generate complex output from real input. That is possible (zerofinders for real polynomials do the same). The alternative is to stay in real arithmetic and compute a *real Schur factorization*, in which {{< katex >}} T {{< /katex >}} is allowed {{< katex >}} 2 \times 2 {{< /katex >}} blocks on its diagonal, one for each complex conjugate pair. This option matters in practice and is included in all the software libraries, but we do not go into it.

**Hermitian matrices.** If {{< katex >}} A {{< /katex >}} is hermitian, then {{< katex >}} Q_j^* \cdots Q_2^* Q_1^* A Q_1 Q_2 \cdots Q_j {{< /katex >}} is hermitian too. The limit of the sequence is then both triangular and hermitian, hence diagonal. So the same algorithms that unitarily triangularize a general matrix also unitarily diagonalize a hermitian one. This is essentially how the hermitian case is handled in practice, with modifications at each step to take advantage of the hermitian structure.

## Two Phases of Eigenvalue Computations

Whether or not {{< katex >}} A {{< /katex >}} is hermitian, the sequence (25.4) is usually split into two phases.

- **Phase 1** is a direct method that produces an *upper-Hessenberg* matrix {{< katex >}} H {{< /katex >}}: a matrix with zeros below the first subdiagonal.
- **Phase 2** is an iteration that generates a formally infinite sequence of Hessenberg matrices converging to a triangular form.

Schematically, for {{< katex >}} A \ne A^* {{< /katex >}}:

{{< katex display >}}
\underset{\textstyle A \ne A^*}{\begin{bmatrix}
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times
\end{bmatrix}}
\;\xrightarrow{\text{Phase 1}}\;
\underset{\textstyle H}{\begin{bmatrix}
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times \\
& \times & \times & \times & \times \\
& & \times & \times & \times \\
& & & \times & \times
\end{bmatrix}}
\;\xrightarrow{\text{Phase 2}}\;
\underset{\textstyle T}{\begin{bmatrix}
\times & \times & \times & \times & \times \\
& \times & \times & \times & \times \\
& & \times & \times & \times \\
& & & \times & \times \\
& & & & \times
\end{bmatrix}}
{{< /katex >}}

**Cost.** Phase 1 is a direct reduction requiring {{< katex >}} O(m^3) {{< /katex >}} flops. Phase 2 never terminates in principle, but in practice it reaches machine precision in {{< katex >}} O(m) {{< /katex >}} iterations. Each iteration costs {{< katex >}} O(m^2) {{< /katex >}} flops, so the total is {{< katex >}} O(m^3) {{< /katex >}} flops.

This is why Phase 1 matters. Without it, each iteration of Phase 2 would act on a full matrix and cost {{< katex >}} O(m^3) {{< /katex >}}, for a total of {{< katex >}} O(m^4) {{< /katex >}} or worse, since convergence might also take more than {{< katex >}} O(m) {{< /katex >}} iterations.

**Hermitian case.** If {{< katex >}} A {{< /katex >}} is hermitian, the two-phase approach is faster still. The intermediate matrix is hermitian Hessenberg, i.e., *tridiagonal*, and the final matrix is hermitian triangular, i.e., diagonal:

{{< katex display >}}
\underset{\textstyle A = A^*}{\begin{bmatrix}
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times \\
\times & \times & \times & \times & \times
\end{bmatrix}}
\;\xrightarrow{\text{Phase 1}}\;
\underset{\textstyle T}{\begin{bmatrix}
\times & \times & & & \\
\times & \times & \times & & \\
& \times & \times & \times & \\
& & \times & \times & \times \\
& & & \times & \times
\end{bmatrix}}
\;\xrightarrow{\text{Phase 2}}\;
\underset{\textstyle D}{\begin{bmatrix}
\times & & & & \\
& \times & & & \\
& & \times & & \\
& & & \times & \\
& & & & \times
\end{bmatrix}}
{{< /katex >}}

In this case, if only eigenvalues are wanted (not eigenvectors), each step of Phase 2 takes only {{< katex >}} O(m) {{< /katex >}} flops, so Phase 2 costs {{< katex >}} O(m^2) {{< /katex >}} flops in total. For hermitian eigenvalue problems we thus arrive at a paradox: the "infinite" part of the algorithm is in practice not just as fast as the "finite" part, but an order of magnitude faster.
