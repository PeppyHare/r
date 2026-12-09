---
bookFlatSection: true
bookCollapseSection: true
title: "Numerical Linear Algebra"
weight: 13
---

# Numerical Linear Algebra

Course notes from AMATH 584 at the University of Washington, Seattle. The course follows _Numerical Linear Algebra_ by Lloyd N. Trefethen and David Bau, III (SIAM, 1997), and these notes are organized around the forty lectures of that book. The textbook is **EXCELLENT!** If you don't have a copy, go buy one now!

## Table of Contents

### I. Fundamentals

  - [Lecture 1: Matrix-Vector Multiplication](01-matrix-vector-multiplication.md)
  - [Lecture 2: Orthogonal Vectors and Matrices](02-orthogonal-vectors-and-matrices.md)
  - [Lecture 3: Norms](03-norms.md)
  - [Lecture 4: The Singular Value Decomposition](04-singular-value-decomposition.md)
  - [Lecture 5: More on the SVD](05-more-on-the-svd.md)

### II. QR Factorization and Least Squares

  - [Lecture 6: Projectors](06-projectors.md)
  - [Lecture 7: QR Factorization](07-qr-factorization.md)
  - [Lecture 8: Gram-Schmidt Orthogonalization](08-gram-schmidt-orthogonalization.md)
  - [Lecture 9: MATLAB](09-matlab.md)
  - [Lecture 10: Householder Triangularization](10-householder-triangularization.md)
  - [Lecture 11: Least Squares Problems](11-least-squares-problems.md)

### III. Conditioning and Stability

  - [Lecture 12: Conditioning and Condition Numbers](12-conditioning-and-condition-numbers.md)
  - [Lecture 13: Floating Point Arithmetic](13-floating-point-arithmetic.md)
  - [Lecture 14: Stability](14-stability.md)
  - [Lecture 15: More on Stability](15-more-on-stability.md)
  - [Lecture 16: Stability of Householder Triangularization](16-stability-of-householder-triangularization.md)
  - [Lecture 17: Stability of Back Substitution](17-stability-of-back-substitution.md)
  - [Lecture 18: Conditioning of Least Squares Problems](18-conditioning-of-least-squares-problems.md)
  - [Lecture 19: Stability of Least Squares Algorithms](19-stability-of-least-squares-algorithms.md)

### IV. Systems of Equations

  - [Lecture 20: Gaussian Elimination](20-gaussian-elimination.md)
  - [Lecture 21: Pivoting](21-pivoting.md)
  - [Lecture 22: Stability of Gaussian Elimination](22-stability-of-gaussian-elimination.md)
  - [Lecture 23: Cholesky Factorization](23-cholesky-factorization.md)

### V. Eigenvalues

  - [Lecture 24: Eigenvalue Problems](24-eigenvalue-problems.md)
  - [Lecture 25: Overview of Eigenvalue Algorithms](25-overview-of-eigenvalue-algorithms.md)
  - [Lecture 26: Reduction to Hessenberg or Tridiagonal Form](26-reduction-to-hessenberg-or-tridiagonal-form.md)
  - [Lecture 27: Rayleigh Quotient, Inverse Iteration](27-rayleigh-quotient-inverse-iteration.md)
  - [Lecture 28: QR Algorithm without Shifts](28-qr-algorithm-without-shifts.md)
  - [Lecture 29: QR Algorithm with Shifts](29-qr-algorithm-with-shifts.md)
  - [Lecture 30: Other Eigenvalue Algorithms](30-other-eigenvalue-algorithms.md)
  - [Lecture 31: Computing the SVD](31-computing-the-svd.md)

### VI. Iterative Methods

  - [Lecture 32: Overview of Iterative Methods](32-overview-of-iterative-methods.md)
  - [Lecture 33: The Arnoldi Iteration](33-arnoldi-iteration.md)
  - [Lecture 34: How Arnoldi Locates Eigenvalues](34-how-arnoldi-locates-eigenvalues.md)
  - [Lecture 35: GMRES](35-gmres.md)
  - [Lecture 36: The Lanczos Iteration](36-lanczos-iteration.md)
  - [Lecture 37: From Lanczos to Gauss Quadrature](37-from-lanczos-to-gauss-quadrature.md)
  - [Lecture 38: Conjugate Gradients](38-conjugate-gradients.md)
  - [Lecture 39: Biorthogonalization Methods](39-biorthogonalization-methods.md)
  - [Lecture 40: Preconditioning](40-preconditioning.md)

## Notation

The factorizations that show up throughout the course, in the notation of the text.

For square or rectangular matrices \\( A \in \mathbb{C}^{m \times n} \\), \\( m \geq n \\):

| | |
|---|---|
| QR factorization | \\( A = QR \\) |
| Reduced QR factorization | \\( A = \hat{Q} \hat{R} \\) |
| SVD | \\( A = U \Sigma V^* \\) |
| Reduced SVD | \\( A = \hat{U} \hat{\Sigma} V^* \\) |

For square matrices \\( A \in \mathbb{C}^{m \times m} \\):

| | |
|---|---|
| LU factorization | \\( PA = LU \\) |
| Cholesky factorization | \\( A = R^* R \\) |
| Eigenvalue decomposition | \\( A = X \Lambda X^{-1} \\) |
| Schur factorization | \\( A = U T U^* \\) |
| Orthogonal projector | \\( P = \hat{Q} \hat{Q}^* \\) |
| Householder reflector | \\( F = I - 2 \dfrac{v v^*}{v^* v} \\) |
| Arnoldi iteration | \\( A Q_n = Q_{n+1} \tilde{H}_n, \quad H_n = Q_n^* A Q_n \\) |
| Lanczos iteration | \\( A Q_n = Q_{n+1} \tilde{T}_n, \quad T_n = Q_n^T A Q_n \\) |
