---
title: "The Arnoldi Iteration"
weight: 330
---

# The Arnoldi Iteration

Krylov subspace iterations go by many names and acronyms, but they all rest on a few fundamental ideas. There are several ways to describe this common foundation. Ours is the Arnoldi process, a Gram-Schmidt-style iteration for transforming a matrix to Hessenberg form.

## The Arnoldi/Gram-Schmidt Analogy

Suppose we set ourselves the problem of reducing a nonhermitian matrix to Hessenberg form by orthogonal similarity transformations, proceeding column by column from a prescribed first column {{< katex >}} q_1 {{< /katex >}}. The problem is not hard, and the method one arrives at is the *Arnoldi iteration*. If \\( A \\) is hermitian, the Hessenberg matrix becomes tridiagonal, an \\( n \\)-term recurrence relation becomes a three-term recurrence relation, and the name changes to the *Lanczos iteration* (Lecture 36).

The analogy is with QR factorization. For computing \\( A = QR \\) we have two methods:

- Householder reflections, which triangularize \\( A \\) by a succession of orthogonal operations;
- Gram-Schmidt orthogonalization, which orthogonalizes \\( A \\) by a succession of triangular operations.

Householder gives a more nearly orthogonal \\( Q \\) in the presence of rounding errors, but Gram-Schmidt has the advantage that it can be stopped part-way, leaving a reduced QR factorization of the first \\( n \\) columns of \\( A \\).

Computing a Hessenberg reduction {{< katex >}} A = QHQ^* {{< /katex >}} is exactly analogous. Again there are two standard methods: Householder reflections (now applied on two sides of \\( A \\) rather than one) and the Arnoldi iteration. Arnoldi is the analogue of Gram-Schmidt for similarity transformations to Hessenberg form rather than QR factorization. Like Gram-Schmidt, it can be stopped part-way, leaving a partial reduction to Hessenberg form, and that partial reduction is what iterative algorithms for eigenvalues and systems of equations exploit.

So this lecture is to Lecture 26 as Lecture 8 is to Lecture 10. The four algorithms fit in a table:

| | {{< katex >}} A = QR {{< /katex >}} | {{< katex >}} A = QHQ^* {{< /katex >}} |
|---|---|---|
| orthogonal structuring | Householder | Householder |
| structured orthogonalization | Gram-Schmidt | Arnoldi |

**Conventions for the rest of the book.** \\( m \\) and \\( n < m \\) are positive integers, \\( A \\) is a real or complex \\( m \times m \\) matrix, and {{< katex >}} \|\cdot\| = \|\cdot\|_2 {{< /katex >}}. There is also an \\( m \\)-vector \\( b \\), which the Arnoldi process needs in order to get started. For eigenvalue problems we typically assume \\( b \\) is random. For systems of equations (later lectures) it is the right-hand side, or more generally the initial residual.

## Mechanics of the Arnoldi Iteration

A complete reduction of \\( A \\) to Hessenberg form by an orthogonal similarity transformation can be written {{< katex >}} A = QHQ^* {{< /katex >}}, or \\( AQ = QH \\). For iterative methods, though, we regard \\( m \\) as huge or infinite, so the full reduction is out of the question. Instead we look at the first \\( n \\) columns of \\( AQ = QH \\). Let {{< katex >}} Q_n {{< /katex >}} be the \\( m \times n \\) matrix whose columns are the first \\( n \\) columns of \\( Q \\):

{{< katex display >}}
Q_n = \left[\begin{array}{c|c|c|c} & & & \\ q_1 & q_2 & \cdots & q_n \\ & & & \end{array}\right]. \tag{33.1}
{{< /katex >}}

(Consistency with earlier lectures would call for hats on {{< katex >}} Q_n {{< /katex >}}, since these matrices are rectangular, but from here on we omit them to keep the formulas uncluttered.)

Let {{< katex >}} \tilde{H}_n {{< /katex >}} be the \\( (n+1) \times n \\) upper-left section of \\( H \\), which is also a Hessenberg matrix:

{{< katex display >}}
\tilde{H}_n = \begin{bmatrix}
h_{11} & & \cdots & h_{1n} \\
h_{21} & h_{22} & & \\
 & \ddots & \ddots & \vdots \\
 & & h_{n,n-1} & h_{nn} \\
 & & & h_{n+1,n}
\end{bmatrix}. \tag{33.2}
{{< /katex >}}

Then

{{< katex display >}}
A Q_n = Q_{n+1} \tilde{H}_n, \tag{33.3}
{{< /katex >}}

that is,

{{< katex display >}}
\begin{bmatrix} \\ \quad A \quad \\ \\ \end{bmatrix}
\left[\begin{array}{c|c|c} & & \\ q_1 & \cdots & q_n \\ & & \end{array}\right]
=
\left[\begin{array}{c|c|c} & & \\ q_1 & \cdots & q_{n+1} \\ & & \end{array}\right]
\begin{bmatrix}
h_{11} & \cdots & h_{1n} \\
h_{21} & & \vdots \\
 & \ddots & \\
 & & h_{n+1,n}
\end{bmatrix}.
{{< /katex >}}

The \\( n \\)th column of this equation reads

{{< katex display >}}
A q_n = h_{1n} q_1 + \cdots + h_{nn} q_n + h_{n+1,n} q_{n+1}. \tag{33.4}
{{< /katex >}}

In words, {{< katex >}} q_{n+1} {{< /katex >}} satisfies an \\( (n+1) \\)-term recurrence relation involving itself and the previous Krylov vectors.

The Arnoldi iteration is simply the modified Gram-Schmidt iteration that implements (33.4). Compare it with Algorithm 8.1.

```pseudocode
\begin{algorithm}
\caption{Algorithm 33.1: Arnoldi Iteration}
\begin{algorithmic}
\State $b = \text{arbitrary}, \quad q_1 = b / \| b \|$
\For{$n = 1, 2, 3, \ldots$}
    \State $v = A q_n$
    \For{$j = 1$ \To $n$}
        \State $h_{jn} = q_j^* v$
        \State $v = v - h_{jn} q_j$
    \EndFor
    \State $h_{n+1,n} = \| v \|$
    \State $q_{n+1} = v / h_{n+1,n}$
\EndFor
\end{algorithmic}
\end{algorithm}
```

Each step takes the newest basis vector, multiplies it by \\( A \\), orthogonalizes the result against all the previous {{< katex >}} q_j {{< /katex >}} (recording the coefficients as the new column of \\( H \\)), and normalizes what is left to get the next basis vector.

The process is very simple; in a high-level language such as MATLAB it takes fewer than a dozen lines. The matrix \\( A \\) appears only in the product {{< katex >}} A q_n {{< /katex >}}, which can be computed by a black box procedure as described in Lecture 32.

**Breakdown.** If at some step {{< katex >}} h_{n+1,n} = 0 {{< /katex >}}, the division in the last line fails. This is called a *breakdown* of the Arnoldi iteration (the book treats it in Exercise 33.2). It is a benign sort of breakdown: it means that {{< katex >}} \mathcal{K}_n {{< /katex >}} is an invariant subspace of \\( A \\), so the eigenvalues of {{< katex >}} H_n {{< /katex >}} are eigenvalues of \\( A \\), and if \\( A \\) is nonsingular the solution of \\( Ax = b \\) lies in {{< katex >}} \mathcal{K}_n {{< /katex >}}. So for eigenvalue computations (Lecture 34) or systems of equations (Lecture 35), a breakdown usually means that convergence has occurred and the iteration can stop. Alternatively, a new orthonormal vector {{< katex >}} q_{n+1} {{< /katex >}} can be chosen at random and the iteration continued.

## QR Factorization of a Krylov Matrix

The power of the Arnoldi process lies in the several interpretations it admits and the algorithms they suggest. For the first, look at the recurrence (33.4). It shows that the vectors {{< katex >}} \{q_j\} {{< /katex >}} form bases of the successive *Krylov subspaces* generated by \\( A \\) and \\( b \\), defined by

{{< katex display >}}
\mathcal{K}_n = \langle b, Ab, \ldots, A^{n-1} b \rangle = \langle q_1, q_2, \ldots, q_n \rangle \subseteq \mathbb{C}^m. \tag{33.5}
{{< /katex >}}

Since the {{< katex >}} q_j {{< /katex >}} are orthonormal, these are orthonormal bases. So the Arnoldi process can be described as the systematic construction of orthonormal bases for successive Krylov subspaces.

In matrix form: define {{< katex >}} K_n {{< /katex >}} to be the \\( m \times n \\) *Krylov matrix*

{{< katex display >}}
K_n = \left[\begin{array}{c|c|c|c} & & & \\ b & Ab & \cdots & A^{n-1} b \\ & & & \end{array}\right]. \tag{33.6}
{{< /katex >}}

Then {{< katex >}} K_n {{< /katex >}} must have a reduced QR factorization

{{< katex display >}}
K_n = Q_n R_n, \tag{33.7}
{{< /katex >}}

where {{< katex >}} Q_n {{< /katex >}} is the same matrix as above.

In the Arnoldi process neither {{< katex >}} K_n {{< /katex >}} nor {{< katex >}} R_n {{< /katex >}} is formed explicitly. Doing so would be unstable: these are exceedingly ill-conditioned matrices in general, because the columns of {{< katex >}} K_n {{< /katex >}} all tend to approximate the same dominant eigenvector of \\( A \\). Still, (33.6) and (33.7) give an intuitive explanation of why Arnoldi leads to effective methods for finding certain eigenvalues. We expect {{< katex >}} K_n {{< /katex >}} to contain good information about the eigenvalues of \\( A \\) of largest modulus, and we expect the QR factorization to reveal that information by peeling off one approximate eigenvector after another, starting with the dominant one.

This is reminiscent of an earlier discussion. The relationship between (33.6)-(33.7) and the Arnoldi algorithm is analogous to that between simultaneous iteration and the QR algorithm for computing eigenvalues (Lecture 28). In each pair, one is easy to understand but unstable, and the other is subtler but stabler. The difference is in the matrix being factored: Arnoldi is based on the QR factorization (33.7) of the matrix whose columns are {{< katex >}} b, Ab, \ldots, A^{n-1} b {{< /katex >}}, whereas simultaneous iteration and the QR algorithm are based on the QR factorization (28.16) of the matrix whose columns are {{< katex >}} A^n e_1, \ldots, A^n e_m {{< /katex >}}. In a table:

| | quasi-direct | iterative |
|---|---|---|
| straightforward but unstable | simultaneous iteration | (33.6)-(33.7) |
| subtle but stable | QR algorithm | Arnoldi |

## Projection onto Krylov Subspaces

A second view of the Arnoldi process is as a computation of projections onto successive Krylov subspaces. The product {{< katex >}} Q_n^* Q_{n+1} {{< /katex >}} is the \\( n \times (n+1) \\) identity, i.e., the \\( n \times (n+1) \\) matrix with 1 on the main diagonal and 0 elsewhere. Therefore {{< katex >}} Q_n^* Q_{n+1} \tilde{H}_n {{< /katex >}} is the \\( n \times n \\) Hessenberg matrix obtained by removing the last row of {{< katex >}} \tilde{H}_n {{< /katex >}}:

{{< katex display >}}
H_n = \begin{bmatrix}
h_{11} & & \cdots & h_{1n} \\
h_{21} & h_{22} & & \\
 & \ddots & \ddots & \vdots \\
 & & h_{n,n-1} & h_{nn}
\end{bmatrix}. \tag{33.8}
{{< /katex >}}

Multiplying (33.3) on the left by {{< katex >}} Q_n^* {{< /katex >}} accordingly gives

{{< katex display >}}
H_n = Q_n^* A Q_n. \tag{33.9}
{{< /katex >}}

This matrix can be interpreted as the representation in the basis {{< katex >}} \{q_1, \ldots, q_n\} {{< /katex >}} of the orthogonal projection of \\( A \\) onto {{< katex >}} \mathcal{K}_n {{< /katex >}}. To make that precise, consider the linear operator {{< katex >}} \mathcal{K}_n \to \mathcal{K}_n {{< /katex >}} defined as follows: given {{< katex >}} v \in \mathcal{K}_n {{< /katex >}}, apply \\( A \\) to it, then orthogonally project \\( Av \\) back into {{< katex >}} \mathcal{K}_n {{< /katex >}}. The orthogonal projector of {{< katex >}} \mathbb{C}^m {{< /katex >}} onto {{< katex >}} \mathcal{K}_n {{< /katex >}} is {{< katex >}} Q_n Q_n^* {{< /katex >}}, so with respect to the standard basis of {{< katex >}} \mathbb{C}^m {{< /katex >}} this operator is {{< katex >}} Q_n Q_n^* A {{< /katex >}}. With respect to the basis of columns of {{< katex >}} Q_n {{< /katex >}}, it is therefore {{< katex >}} Q_n^* A Q_n {{< /katex >}}.

This kind of projection appears throughout applied and numerical mathematics. In another context it is known as the *Rayleigh-Ritz procedure*; not coincidentally, the diagonal elements of {{< katex >}} H_n {{< /katex >}} are the Rayleigh quotients of \\( A \\) with respect to the vectors {{< katex >}} q_j {{< /katex >}}. The same projection idea underlies finite element methods for partial differential equations, as well as their younger relatives, spectral methods.

Since {{< katex >}} H_n {{< /katex >}} is a projection of \\( A \\), we might hope that its eigenvalues are usefully related to those of \\( A \\). These \\( n \\) numbers,

{{< katex display >}}
\{\theta_j\} = \{\text{eigenvalues of } H_n\}, \tag{33.10}
{{< /katex >}}

are called the *Arnoldi eigenvalue estimates* (at step \\( n \\)) or *Ritz values* (with respect to {{< katex >}} \mathcal{K}_n {{< /katex >}}) of \\( A \\). Lecture 34 shows that some of them may be extraordinarily accurate approximations to some of the eigenvalues of \\( A \\), even for \\( n \ll m \\).

## Summary

The following theorem collects the results of this lecture. Compare it with Theorem 28.3.

> **Theorem 33.1**
>
> The matrices {{< katex >}} Q_n {{< /katex >}} generated by the Arnoldi iteration are reduced QR factors of the Krylov matrix (33.6):
>
> {{< katex display >}}
K_n = Q_n R_n. \tag{33.11}
{{< /katex >}}
>
> The Hessenberg matrices {{< katex >}} H_n {{< /katex >}} are the corresponding projections
>
> {{< katex display >}}
H_n = Q_n^* A Q_n, \tag{33.12}
{{< /katex >}}
>
> and the successive iterates are related by the formula
>
> {{< katex display >}}
A Q_n = Q_{n+1} \tilde{H}_n. \tag{33.13}
{{< /katex >}}

The book gives no separate proof; the three statements are (33.7), (33.9), and (33.3), each established above.
