---
title: "How Arnoldi Locates Eigenvalues"
weight: 340
---

# How Arnoldi Locates Eigenvalues

The Arnoldi iteration plays two roles: it is the basis of many of the iterative algorithms of numerical linear algebra, and it is specifically a technique for finding eigenvalues of nonhermitian matrices. Here we look at the second role, and along the way meet a connection with polynomial approximation theory that matters well beyond this lecture.

## Computing Eigenvalues by the Arnoldi Iteration

The procedure is as follows. We run the Arnoldi iteration (Algorithm 33.1). At each step \\( n \\), or at occasional steps, we compute the eigenvalues of the Hessenberg matrix {{< katex >}} H_n {{< /katex >}} by standard methods such as the QR algorithm (in practice, a call to EISPACK, LAPACK, or MATLAB). These are the "Arnoldi estimates" or "Ritz values" (33.10). Some of them are typically observed to converge rapidly, often geometrically (i.e., linearly), and when they do, we may assume with reasonable confidence that the converged values are eigenvalues of \\( A \\).

Since \\( n \ll m \\) in any feasible computation, we cannot expect to get all the eigenvalues of \\( A \\). Which ones does Arnoldi find? Typically the *extreme* eigenvalues, those near the edge of the spectrum of \\( A \\). Fortunately these are the eigenvalues of main interest in most applications.

An example is hydrodynamic stability, where we want to know whether small perturbations to a smooth fluid flow can grow unstably, in which case the flow is likely to break down into something more complicated, perhaps turbulent. The conventional approach linearizes the problem to get a Jacobian operator governing the evolution of small perturbations, then computes the rightmost eigenvalue of this operator in the complex plane (the one with maximal real part). If it lies in the right half-plane the flow is unstable; if in the left half-plane, stable.

Many variations of the Arnoldi method exist, such as acceleration devices for problems where some parts of the complex plane matter more than others. We consider only the unadorned method, and try to explain why it converges, why it tends to find extreme eigenvalues, and how quickly it finds them.

## A Note of Caution: Nonnormality

First, a warning. The physical significance of the eigenvalues of nonhermitian matrices is sometimes less than supposed. If a matrix is far from normal (its eigenvectors are far from orthogonal, which implies its eigenvalues are ill-conditioned), then the eigenvalues may have little to do with how a physical system governed by the matrix actually behaves.

Fluid flow through a circular pipe is an example. The Jacobian of the linearized equations has all its eigenvalues in the left half-plane, which suggests that the flow should be stable. In reality, high-speed pipe flows are invariably turbulent. The paradox is resolved by the fact that although the linearized problem has only decaying eigenmodes, it can still amplify certain nonmodal flow perturbations by many orders of magnitude. Such phenomena cannot occur with normal matrices or operators (e.g., symmetric, hermitian, or self-adjoint).

The principle to keep in mind:

> *If the answer is highly sensitive to perturbations, you have probably asked the wrong question.*

Anyone facing a nonhermitian eigenvalue computation with highly sensitive eigenvalues should bear this in mind. If a colleague in science or engineering hands us such a problem, we should not accept without scrutiny the assurance that the eigenvalues are what matter physically, even though their condition numbers with respect to perturbations of the matrix entries are {{< katex >}} 10^4 {{< /katex >}}. There may be situations where highly sensitive eigenvalues of nonnormal operators have real physical significance, but they are outnumbered by situations where eigenvalues are investigated by mistake and a deeper analysis is called for.

## Arnoldi and Polynomial Approximation

Let \\( x \\) be a vector in the Krylov subspace {{< katex >}} \mathcal{K}_n {{< /katex >}} of (33.5). Such an \\( x \\) is a linear combination of powers of \\( A \\) times \\( b \\):

{{< katex display >}}
x = c_0 b + c_1 A b + c_2 A^2 b + \cdots + c_{n-1} A^{n-1} b. \tag{34.1}
{{< /katex >}}

This is a *polynomial in \\( A \\)* times \\( b \\). If \\( q \\) is the polynomial {{< katex >}} q(z) = c_0 + c_1 z + \cdots + c_{n-1} z^{n-1} {{< /katex >}}, then

{{< katex display >}}
x = q(A) b. \tag{34.2}
{{< /katex >}}

Because every vector of the form (34.1) can be written as (34.2), Krylov subspace iterations can always be analyzed in terms of matrix polynomials.

One such analysis of Arnoldi goes as follows. Define

{{< katex display >}}
P^n = \{\text{monic polynomials of degree } n\}.
{{< /katex >}}

("Monic" means that the coefficient of the degree \\( n \\) term is 1.) Consider this approximation problem:

> **Arnoldi/Lanczos Approximation Problem**
>
> Find {{< katex >}} p^n \in P^n {{< /katex >}} such that
>
> {{< katex display >}}
\| p^n(A) b \| = \text{minimum}. \tag{34.3}
{{< /katex >}}

As always in this part of the book, {{< katex >}} \|\cdot\| = \|\cdot\|_2 {{< /katex >}}. The superscript on {{< katex >}} P^n {{< /katex >}} is deliberate: Lecture 35 considers degree-\\( n \\) polynomials normalized by {{< katex >}} c_0 = 1 {{< /katex >}} rather than {{< katex >}} c_n = 1 {{< /katex >}}, and that space gets a subscript.

The remarkable fact is that the Arnoldi iteration solves (34.3) exactly.

> **Theorem 34.1**
>
> As long as the Arnoldi iteration does not break down (i.e., {{< katex >}} K_n {{< /katex >}} is of full rank), (34.3) has a unique solution {{< katex >}} p^n {{< /katex >}}, namely, the characteristic polynomial of {{< katex >}} H_n {{< /katex >}}.

> **Proof**
>
> *Reduction to least squares.* If {{< katex >}} p \in P^n {{< /katex >}}, then since \\( p \\) is monic, the vector \\( p(A)b \\) is {{< katex >}} A^n b {{< /katex >}} plus a combination of {{< katex >}} b, Ab, \ldots, A^{n-1}b {{< /katex >}}, so it can be written {{< katex >}} p(A)b = A^n b - Q_n y {{< /katex >}} for some {{< katex >}} y \in \mathbb{C}^n {{< /katex >}}, where {{< katex >}} Q_n {{< /katex >}} is defined by (33.1). So (34.3) is a linear least squares problem: find the point in {{< katex >}} \mathcal{K}_n {{< /katex >}} closest to {{< katex >}} A^n b {{< /katex >}}, or in matrix terms, find \\( y \\) such that {{< katex >}} \| A^n b - Q_n y \| {{< /katex >}} is minimal. The solution is characterized by the orthogonality condition {{< katex >}} p^n(A) b \perp \mathcal{K}_n {{< /katex >}}, or equivalently, {{< katex >}} Q_n^* p^n(A) b = 0 {{< /katex >}}. Figure 34.1 illustrates this.
>
> <p align="center"> <img alt="Figure 34.1: the point A^n b, its projection Q_n y onto the Krylov subspace, and the perpendicular residual" src="/r/img/amath584/fig34-1-arnoldi-least-squares.svg" width="60%" /> </p>
>
> <p align="center"><em>Figure 34.1. The least squares problem behind the Arnoldi iteration: the residual {{< katex >}} p^n(A)b {{< /katex >}} joining {{< katex >}} Q_n y {{< /katex >}} to {{< katex >}} A^n b {{< /katex >}} is perpendicular to {{< katex >}} \mathcal{K}_n {{< /katex >}}.</em></p>
>
> *The characteristic polynomial satisfies the condition.* Consider the full factorization {{< katex >}} A = QHQ^* {{< /katex >}} from the beginning of Lecture 33. At step \\( n \\) of the Arnoldi process we have computed the first \\( n \\) columns of \\( Q \\) and \\( H \\), so a factorization of this kind exists with
>
> {{< katex display >}}
Q = \begin{bmatrix} Q_n & U \end{bmatrix}, \qquad H = \begin{bmatrix} H_n & X_1 \\ X_2 & X_3 \end{bmatrix}
{{< /katex >}}
>
> for some \\( m \times (m-n) \\) matrix \\( U \\) with orthonormal columns that are also orthogonal to the columns of {{< katex >}} Q_n {{< /katex >}}, and some matrices {{< katex >}} X_1 {{< /katex >}}, {{< katex >}} X_2 {{< /katex >}}, {{< katex >}} X_3 {{< /katex >}} of dimensions \\( n \times (m-n) \\), \\( (m-n) \times n \\), and \\( (m-n) \times (m-n) \\), with all but the upper-right entry of {{< katex >}} X_2 {{< /katex >}} equal to 0. Since {{< katex >}} p^n(A) = Q\, p^n(H)\, Q^* {{< /katex >}}, the orthogonality condition becomes
>
> {{< katex display >}}
Q_n^* Q\, p^n(H)\, Q^* b = 0.
{{< /katex >}}
>
> Here {{< katex >}} Q_n^* Q = \begin{bmatrix} I & 0 \end{bmatrix} {{< /katex >}} picks out the first \\( n \\) entries, and {{< katex >}} Q^* b = \|b\| e_1 {{< /katex >}} has only its first entry nonzero (because {{< katex >}} q_1 = b/\|b\| {{< /katex >}}). So the condition says that the first \\( n \\) entries of the first column of {{< katex >}} p^n(H) {{< /katex >}} are zero. Because of the structure of \\( H \\) (block form with {{< katex >}} X_2 {{< /katex >}} zero except in its upper-right corner), these are also the first \\( n \\) entries of the first column of {{< katex >}} p^n(H_n) {{< /katex >}}. By the Cayley-Hamilton theorem, {{< katex >}} p^n(H_n) = 0 {{< /katex >}} if {{< katex >}} p^n {{< /katex >}} is the characteristic polynomial of {{< katex >}} H_n {{< /katex >}}, so these entries are zero and the condition holds.
>
> *Uniqueness.* Suppose there were another polynomial {{< katex >}} p^n {{< /katex >}} with {{< katex >}} p^n(A) b \perp \mathcal{K}_n {{< /katex >}}. Taking the difference of the two (both monic of degree \\( n \\)) would give a nonzero polynomial \\( q \\) of degree \\( n - 1 \\) with \\( q(A) b = 0 \\), violating the assumption that {{< katex >}} K_n {{< /katex >}} is of full rank. (The difference {{< katex >}} q(A)b {{< /katex >}} lies in {{< katex >}} \mathcal{K}_n {{< /katex >}} and is also orthogonal to it, hence is zero.)

Theorem 34.1 gives a new interpretation of the Ritz values produced by the Arnoldi iteration: they are the roots of the optimal polynomial of (34.3).

## Invariance Properties

Theorem 34.1 makes some basic properties of the Arnoldi iteration easy to remember. For example, the family {{< katex >}} P^n {{< /katex >}} of monic polynomials is invariant under translations {{< katex >}} z \mapsto z + \alpha {{< /katex >}}, so the Arnoldi iteration is translation-invariant too. Unlike iterative algorithms for solving \\( Ax = b \\) such as GMRES, it does not "know where the origin is."

Each part of the following theorem is a corollary of Theorem 34.1; the book gives no proofs.

> **Theorem 34.2**
>
> Let the Arnoldi iteration be applied to a matrix {{< katex >}} A \in \mathbb{C}^{m \times m} {{< /katex >}} as described above.
>
> *Translation-invariance.* If \\( A \\) is changed to {{< katex >}} A + \sigma I {{< /katex >}} for some {{< katex >}} \sigma \in \mathbb{C} {{< /katex >}}, and \\( b \\) is left unchanged, the Ritz values {{< katex >}} \{\theta_j\} {{< /katex >}} at each step change to {{< katex >}} \{\theta_j + \sigma\} {{< /katex >}}.
>
> *Scale-invariance.* If \\( A \\) is changed to {{< katex >}} \sigma A {{< /katex >}} for some {{< katex >}} \sigma \in \mathbb{C} {{< /katex >}}, and \\( b \\) is left unchanged, the Ritz values {{< katex >}} \{\theta_j\} {{< /katex >}} change to {{< katex >}} \{\sigma\theta_j\} {{< /katex >}}.
>
> *Invariance under unitary similarity transformations.* If \\( A \\) is changed to {{< katex >}} UAU^* {{< /katex >}} for some unitary matrix \\( U \\), and \\( b \\) is changed to \\( Ub \\), the Ritz values {{< katex >}} \{\theta_j\} {{< /katex >}} do not change.
>
> In all three cases the *Ritz vectors*, namely the vectors {{< katex >}} Q_n y_j {{< /katex >}} corresponding to the eigenvectors {{< katex >}} y_j {{< /katex >}} of {{< katex >}} H_n {{< /katex >}}, do not change under the indicated transformation.

By Theorem 24.9 (the Schur factorization), every matrix \\( A \\) is unitarily similar to an upper-triangular matrix. So invariance under unitary similarity transformations means that, to understand the convergence of Arnoldi, it is enough in principle to consider upper-triangular matrices. It is *not* enough to consider diagonal matrices. In the nonhermitian (nonnormal) case, there is more to a matrix than its eigenvalues.

## How Arnoldi Locates Eigenvalues

Theorem 34.1 says that the underlying "goal" of the Arnoldi iteration is to solve a polynomial approximation problem, or equivalently a least squares problem involving a Krylov subspace. If the iteration tends to find eigenvalues, it must be as a by-product of pursuing this goal.

The connection between polynomial approximation and eigenvalues is this: if we want a polynomial {{< katex >}} p^n {{< /katex >}} for which {{< katex >}} p^n(A) {{< /katex >}} is small, an effective strategy is to give {{< katex >}} p^n {{< /katex >}} zeros close to the eigenvalues of \\( A \\).

Consider an extreme case. Suppose \\( A \\) is diagonalizable and has only \\( n \ll m \\) distinct eigenvalues, hence a minimal polynomial of degree \\( n \\). Then by Theorem 34.1, after \\( n \\) steps all of these eigenvalues are found exactly, at least if \\( b \\) has components in the directions associated with every eigenvalue. After \\( n \\) steps the Arnoldi iteration has computed the minimal polynomial of \\( A \\) exactly.

In practical applications much the same thing happens, only approximately. The Ritz values agree with eigenvalues approximately rather than exactly, and in place of a minimal polynomial we get a "pseudo-minimal polynomial," a polynomial {{< katex >}} p^n {{< /katex >}} such that {{< katex >}} \|p^n(A)\| {{< /katex >}} is small.

## Arnoldi Lemniscates

The convergence process can be pictured by plotting lemniscates in the complex plane. A *lemniscate* is a curve or collection of curves

{{< katex display >}}
\{ z \in \mathbb{C} : |p(z)| = C \}, \tag{34.4}
{{< /katex >}}

where \\( p \\) is a polynomial and \\( C \\) is a real constant. If \\( p \\) is the Arnoldi polynomial {{< katex >}} p^n {{< /katex >}} for an Arnoldi iteration with matrix \\( A \\) at step \\( n \\), and \\( C \\) takes the value

{{< katex display >}}
C = \frac{\| p^n(A) b \|}{\| b \|}, \tag{34.5}
{{< /katex >}}

then the curves (34.4) may be called *Arnoldi lemniscates*. As \\( n \\) increases, components of these lemniscates typically appear that surround the extreme eigenvalues of \\( A \\) and then shrink rapidly to a point, namely the eigenvalue itself.

### Numerical example

Let \\( A \\) be a square matrix of dimension \\( m = 100 \\) whose entries are independent random numbers from the real normal distribution of mean 0 and standard deviation {{< katex >}} m^{-1/2} {{< /katex >}}. Since \\( A \\) is real, its eigenvalues are real numbers and complex conjugate pairs. With this choice of standard deviation they are approximately uniformly distributed in the unit disk {{< katex >}} |z| \le 1 {{< /katex >}}. We then create an outlier eigenvalue by changing the corner entry {{< katex >}} a_{11} {{< /katex >}} to 1.5.

Figure 34.2 shows the resulting spectrum for one such matrix: a cloud of eigenvalues filling the unit disk roughly uniformly, plus an outlier \\( \lambda \\) on the real axis well outside it. The outlier is close to, but not exactly, 1.5, and its position depends on the random draw: {{< katex >}} \lambda \approx 1.4852 {{< /katex >}} for the book's matrix, {{< katex >}} \lambda \approx 1.5028 {{< /katex >}} for the one used in the figures here.

<p align="center"> <img alt="Figure 34.2: eigenvalues of a 100 by 100 random matrix with one outlier" src="/r/img/amath584/fig34-2-eigenvalues-outlier.svg" width="60%" /> </p>

<p align="center"><em>Figure 34.2. Eigenvalues of a {{< katex >}} 100 \times 100 {{< /katex >}} matrix that is random except for {{< katex >}} a_{11} = 1.5 {{< /katex >}}. The circle is the unit circle.</em></p>

We apply the Arnoldi iteration starting from a random vector {{< katex >}} q_1 {{< /katex >}}. At step \\( n \\), the characteristic polynomial of {{< katex >}} H_n {{< /katex >}} reflects what the iteration currently knows about the spectrum of \\( A \\). Figure 34.3 plots the Arnoldi lemniscates at steps \\( n = 5, 6, 7, 8 \\), together with the eigenvalues of \\( A \\) and the Ritz values.

<p align="center"> <img alt="Figure 34.3: Arnoldi lemniscates at steps n = 5, 6, 7, 8" src="/r/img/amath584/fig34-3-arnoldi-lemniscates.svg" width="90%" /> </p>

<p align="center"><em>Figure 34.3. Arnoldi lemniscates (34.4)–(34.5) at four successive steps for the matrix of Figure 34.2. Small grey dots are the eigenvalues of {{< katex >}} A {{< /katex >}}; larger blue dots are the Ritz values, the eigenvalues of {{< katex >}} H_n {{< /katex >}}.</em></p>

- At \\( n = 1 \\) (not shown) the lemniscate is an exact circle, little affected by the outlying eigenvalue.
- By \\( n = 5 \\) the curve has begun to bulge in the direction of \\( \lambda \\), with one Ritz value sitting in the bulge.
- At \\( n = 6 \\) the bulge has stretched into a neck that reaches out and encloses \\( \lambda \\).
- At \\( n = 7 \\) the neck has pinched off, leaving a new component of the lemniscate: a small loop around \\( \lambda \\).
- At \\( n = 8 \\) this component has shrunk further, and it continues to shrink with each iteration.

(The exact step at which the pinch-off happens depends on the random matrix and starting vector; in the book's run the loop has already separated at \\( n = 6 \\).)

One component of the lemniscate first "swallows" the outlier, then shrinks to a point at a geometric rate. Meanwhile the main component remains a large blob containing the rest of the spectrum, with the other Ritz values scattered inside it and not yet matching any particular eigenvalues.

## Geometric Convergence

Under certain circumstances the convergence of some of the Arnoldi eigenvalue estimates to eigenvalues of \\( A \\) is geometric. This is incompletely understood, and the book cites no theoretical results. Instead we examine the convergence in the example above and give a partial explanation.

Figure 34.3 cannot show the rate of convergence beyond a digit or two. Figure 34.4 does: it plots {{< katex >}} |\lambda^{(n)} - \lambda| {{< /katex >}} against \\( n \\) for the same example, where {{< katex >}} \lambda^{(n)} {{< /katex >}} is the Arnoldi eigenvalue estimate closest to the outlier \\( \lambda \\) at step \\( n \\).

<p align="center"> <img alt="Figure 34.4: error of the rightmost Ritz value against n on a log scale, with the line (2/3)^n" src="/r/img/amath584/fig34-4-ritz-convergence.svg" width="75%" /> </p>

<p align="center"><em>Figure 34.4. Convergence of the Arnoldi eigenvalue estimate nearest the outlier, compared with {{< katex >}} (2/3)^n {{< /katex >}}.</em></p>

The convergence is clearly geometric: the error falls from about {{< katex >}} 10^0 {{< /katex >}} to about {{< katex >}} 10^{-12} {{< /katex >}} over fifty iterations. So fifty iterations give twelve digits of precision, and the plot would look much the same if \\( A \\) had dimension 1000 instead of 100.

More quantitatively, for the first few dozen iterations at least, the convergence approximates the rate

{{< katex display >}}
|\lambda^{(n)} - \lambda| \approx \left( \frac{2}{3} \right)^n. \tag{34.6}
{{< /katex >}}

**Why 2/3.** To minimize (34.3), {{< katex >}} p^n {{< /katex >}} must take a roughly minimal value at each of the eigenvalues of \\( A \\). Consider the candidate polynomial {{< katex >}} p(z) = z^{n-1}(z - \tilde\lambda) {{< /katex >}}, where {{< katex >}} \tilde\lambda {{< /katex >}} is some number close to \\( \lambda \\). At each eigenvalue of \\( A \\) in the unit disk, {{< katex >}} |p(z)| {{< /katex >}} is of order 1 or smaller. At \\( z = \lambda \\), however, it has magnitude

{{< katex display >}}
|p(\lambda)| \approx \left( \frac{3}{2} \right)^n |\tilde\lambda - \lambda|
{{< /katex >}}

(this would be an equality if \\( \lambda \\) were exactly 3/2). For large \\( n \\), {{< katex >}} (3/2)^n {{< /katex >}} is huge. For {{< katex >}} |p(\lambda)| {{< /katex >}} also to be of order 1, {{< katex >}} |\tilde\lambda - \lambda| {{< /katex >}} must be small enough to balance it, that is, of order {{< katex >}} (2/3)^n {{< /katex >}}, as in (34.6).

**Acceleration.** Figure 34.4 shows one more feature. After the first few dozen steps the convergence begins to accelerate, with the error curve dropping below the {{< katex >}} (2/3)^n {{< /katex >}} line. This is common in Krylov subspace iterations. What is happening is that the iteration is beginning to resolve some of the other outer eigenvalues of \\( A \\), near the unit circle. If the dimension had been \\( m = 300 \\), the cloud of eigenvalues would have filled the unit disk densely enough that no such acceleration would be visible in the fifty steps shown.
