---
title: "GMRES"
weight: 350
---

# GMRES

Lecture 34 used the Arnoldi process to find eigenvalues. The same process can be used to solve systems of equations \\( Ax = b \\). The standard algorithm of this kind is GMRES, which stands for "generalized minimal residuals."

## Residual Minimization in K_n

As in Lectures 33 and 34, let {{< katex >}} A \in \mathbb{C}^{m \times m} {{< /katex >}} be a square matrix, {{< katex >}} b \in \mathbb{C}^m {{< /katex >}} a vector, and {{< katex >}} \mathcal{K}_n {{< /katex >}} the Krylov subspace {{< katex >}} \langle b, Ab, \ldots, A^{n-1} b \rangle {{< /katex >}} of (33.5). The new assumption is that \\( A \\) is nonsingular, since we want to solve \\( Ax = b \\). We write the exact solution as {{< katex >}} x_* = A^{-1} b {{< /katex >}}.

The idea of GMRES fits in one line: at step \\( n \\), approximate {{< katex >}} x_* {{< /katex >}} by the vector {{< katex >}} x_n \in \mathcal{K}_n {{< /katex >}} that minimizes the norm of the residual {{< katex >}} r_n = b - A x_n {{< /katex >}}. So {{< katex >}} x_n {{< /katex >}} is defined by a least squares problem. Figure 35.1 pictures it.

<p align="center"> <img alt="Figure 35.1: the point b, its projection A Q_n y onto the subspace A K_n, and the perpendicular residual r_n" src="/r/img/amath584/fig35-1-gmres-least-squares.svg" width="60%" /> </p>

<p align="center"><em>Figure 35.1. The least squares problem behind GMRES: {{< katex >}} A Q_n y {{< /katex >}} is the point of the subspace {{< katex >}} A\mathcal{K}_n {{< /katex >}} closest to {{< katex >}} b {{< /katex >}}, and the residual {{< katex >}} r_n = p_n(A) b {{< /katex >}} is the perpendicular segment joining them. Compare Figure 34.1.</em></p>

### The obvious formulation

Let {{< katex >}} K_n {{< /katex >}} be the \\( m \times n \\) Krylov matrix (33.6). Then

{{< katex display >}}
A K_n = \left[\begin{array}{c|c|c|c} \\ Ab & A^2 b & \cdots & A^n b \\ \\ \end{array}\right], \tag{35.1}
{{< /katex >}}

whose column space is {{< katex >}} A\mathcal{K}_n {{< /katex >}}. The problem is to find a vector {{< katex >}} c \in \mathbb{C}^n {{< /katex >}} such that

{{< katex display >}}
\| A K_n c - b \| = \text{minimum}, \tag{35.2}
{{< /katex >}}

where {{< katex >}} \|\cdot\| = \|\cdot\|_2 {{< /katex >}} as always in this part of the book. This could be solved with a QR factorization of {{< katex >}} A K_n {{< /katex >}}, in analogy to (33.7), after which we would set {{< katex >}} x_n = K_n c {{< /katex >}}.

That procedure is numerically unstable, and it also builds a factor \\( R \\) that we do not need.

### What is actually done

We use the Arnoldi iteration (Algorithm 33.1) to build the matrices {{< katex >}} Q_n {{< /katex >}} whose columns {{< katex >}} q_1, q_2, \ldots {{< /katex >}} span the successive Krylov subspaces {{< katex >}} \mathcal{K}_n {{< /katex >}}. We then write {{< katex >}} x_n = Q_n y {{< /katex >}} in place of {{< katex >}} x_n = K_n c {{< /katex >}}, and the least squares problem becomes: find {{< katex >}} y \in \mathbb{C}^n {{< /katex >}} such that

{{< katex display >}}
\| A Q_n y - b \| = \text{minimum}. \tag{35.3}
{{< /katex >}}

This looks like an \\( m \times n \\) problem, but the structure of Krylov subspaces makes it essentially \\( (n+1) \times n \\). Three steps show this.

First, apply (33.3), {{< katex >}} A Q_n = Q_{n+1} \tilde{H}_n {{< /katex >}}:

{{< katex display >}}
\| Q_{n+1} \tilde{H}_n y - b \| = \text{minimum}. \tag{35.4}
{{< /katex >}}

Second, both vectors inside the norm now lie in the column space of {{< katex >}} Q_{n+1} {{< /katex >}}, so multiplying on the left by {{< katex >}} Q_{n+1}^* {{< /katex >}} leaves the norm unchanged:

{{< katex display >}}
\| \tilde{H}_n y - Q_{n+1}^* b \| = \text{minimum}. \tag{35.5}
{{< /katex >}}

Third, by construction of the matrices {{< katex >}} \{Q_n\} {{< /katex >}} (the first column is {{< katex >}} q_1 = b/\|b\| {{< /katex >}} and the others are orthogonal to it), {{< katex >}} Q_{n+1}^* b = \|b\| e_1 {{< /katex >}}, where {{< katex >}} e_1 = (1, 0, 0, \ldots)^* {{< /katex >}}. This gives the final form of the GMRES least squares problem:

{{< katex display >}}
\| \tilde{H}_n y - \|b\| e_1 \| = \text{minimum}. \tag{35.6}
{{< /katex >}}

At step \\( n \\) of GMRES we solve this for \\( y \\) and set {{< katex >}} x_n = Q_n y {{< /katex >}}.

## Mechanics of GMRES

At a high level the algorithm is as follows.

```pseudocode
\begin{algorithm}
\caption{Algorithm 35.1: GMRES}
\begin{algorithmic}
\State $q_1 = b / \| b \|$
\For{$n = 1, 2, 3, \ldots$}
    \State $\langle \text{ step } n \text{ of Arnoldi iteration, Algorithm 33.1 } \rangle$
    \State Find $y$ to minimize $\| \tilde{H}_n y - \| b \| e_1 \| \quad ( = \| r_n \| )$
    \State $x_n = Q_n y$
\EndFor
\end{algorithmic}
\end{algorithm}
```

At each step GMRES minimizes the norm of the residual {{< katex >}} r_n = b - A x_n {{< /katex >}} over all {{< katex >}} x_n \in \mathcal{K}_n {{< /katex >}}. The value {{< katex >}} \|r_n\| {{< /katex >}} comes out of the computation of \\( y \\) (it is the minimum achieved in (35.6)), so it never has to be computed explicitly from {{< katex >}} x_n {{< /katex >}}.

**Cost of the inner step.** "Find \\( y \\)" is an \\( (n+1) \times n \\) least squares problem with Hessenberg structure. Solving it by QR factorization in the usual way (Lecture 11) costs {{< katex >}} O(n^2) {{< /katex >}} flops, thanks to the Hessenberg structure. We can do better by not factoring {{< katex >}} \tilde{H}_1, \tilde{H}_2, \ldots {{< /katex >}} independently: the QR factorization of {{< katex >}} \tilde{H}_n {{< /katex >}} can be obtained by updating that of {{< katex >}} \tilde{H}_{n-1} {{< /katex >}}, which takes a single Givens rotation and \\( O(n) \\) work.

## GMRES and Polynomial Approximation

In Lecture 34 the Arnoldi eigenvalue computation was tied to the approximation problem (34.3): find {{< katex >}} p^n \in P^n {{< /katex >}} minimizing {{< katex >}} \|p^n(A) b\| {{< /katex >}}, where {{< katex >}} P^n {{< /katex >}} is the set of monic polynomials of degree \\( n \\). GMRES solves an approximation problem too. The only difference is the space of polynomials, which is now

{{< katex display >}}
P_n = \{ \text{polynomials } p \text{ of degree} \le n \text{ with } p(0) = 1 \}. \tag{35.7}
{{< /katex >}}

In terms of coefficients, the normalization is now {{< katex >}} c_0 = 1 {{< /katex >}} instead of {{< katex >}} c_n = 1 {{< /katex >}}. The switch from a superscript ({{< katex >}} P^n {{< /katex >}}) to a subscript ({{< katex >}} P_n {{< /katex >}}) is a reminder that the normalization has moved from \\( z = \infty \\) to \\( z = 0 \\).

To see the reduction: since {{< katex >}} x_n \in \mathcal{K}_n {{< /katex >}}, the iterate can be written

{{< katex display >}}
x_n = q_n(A) b, \tag{35.8}
{{< /katex >}}

where {{< katex >}} q_n {{< /katex >}} is a polynomial of degree \\( n - 1 \\) whose coefficients are the entries of the vector \\( c \\) of (35.2). The residual is then {{< katex >}} r_n = b - A x_n = (I - A q_n(A)) b {{< /katex >}}. Defining {{< katex >}} p_n(z) = 1 - z q_n(z) {{< /katex >}}, we have

{{< katex display >}}
r_n = p_n(A) b \tag{35.9}
{{< /katex >}}

for some polynomial {{< katex >}} p_n \in P_n {{< /katex >}}. GMRES chooses the coefficients of {{< katex >}} p_n {{< /katex >}} to minimize the norm of this residual. So GMRES solves the following problem successively for {{< katex >}} n = 1, 2, 3, \ldots {{< /katex >}}

> **GMRES Approximation Problem**
>
> Find {{< katex >}} p_n \in P_n {{< /katex >}} such that
>
> {{< katex display >}}
\| p_n(A) b \| = \text{minimum}. \tag{35.10}
{{< /katex >}}

Like Arnoldi, GMRES has invariance properties, and they follow easily from (35.10).

> **Theorem 35.1**
>
> Let the GMRES iteration be applied to a matrix {{< katex >}} A \in \mathbb{C}^{m \times m} {{< /katex >}} as described above.
>
> *Scale-invariance.* If \\( A \\) is changed to \\( \sigma A \\) for some {{< katex >}} \sigma \in \mathbb{C} {{< /katex >}}, and \\( b \\) is changed to \\( \sigma b \\), the residuals {{< katex >}} \{r_n\} {{< /katex >}} change to {{< katex >}} \{\sigma r_n\} {{< /katex >}}.
>
> *Invariance under unitary similarity transformations.* If \\( A \\) is changed to {{< katex >}} U A U^* {{< /katex >}} for some unitary matrix \\( U \\), and \\( b \\) is changed to \\( Ub \\), the residuals {{< katex >}} \{r_n\} {{< /katex >}} change to {{< katex >}} \{U^* r_n\} {{< /katex >}}.

GMRES is *not* invariant under translation: the normalization \\( p(0) = 1 \\) singles out the point 0, which moves under a shift. In fact the behavior of GMRES depends strongly on where the origin sits relative to the spectrum. Loosely speaking, it depends on the condition number of \\( A \\).

## Convergence of GMRES

How many steps does it take for {{< katex >}} \|r_n\| / \|b\| {{< /katex >}} to drop to a satisfactory level such as {{< katex >}} 10^{-3} {{< /katex >}} or {{< katex >}} 10^{-16} {{< /katex >}}? In practice this often becomes the question of finding a good preconditioner (Lecture 40). Mathematically, the question is which properties of \\( A \\) determine the size of {{< katex >}} \|r_n\| {{< /katex >}}.

Two observations come first.

**Monotonicity.** GMRES converges monotonically:

{{< katex display >}}
\| r_{n+1} \| \le \| r_n \|. \tag{35.11}
{{< /katex >}}

The reason is that {{< katex >}} \|r_n\| {{< /katex >}} is as small as possible over {{< katex >}} \mathcal{K}_n {{< /katex >}}, and enlarging the subspace to {{< katex >}} \mathcal{K}_{n+1} {{< /katex >}} can only decrease the minimum or leave it unchanged. (In polynomial terms, {{< katex >}} P_n \subseteq P_{n+1} {{< /katex >}}, whereas {{< katex >}} P^n \nsubseteq P^{n+1} {{< /katex >}}.)

**Finite termination.** After at most \\( m \\) steps the process must converge, at least in the absence of rounding errors:

{{< katex display >}}
\| r_m \| = 0. \tag{35.12}
{{< /katex >}}

For generic \\( A \\) and \\( b \\) this happens because {{< katex >}} \mathcal{K}_m = \mathbb{C}^m {{< /katex >}}. In special cases, if {{< katex >}} x_* {{< /katex >}} happens to lie in {{< katex >}} \mathcal{K}_n {{< /katex >}} for some \\( n < m \\), convergence occurs earlier. Equation (35.12) is a useful reminder of the mathematics but has little practical content, because GMRES is only worth using if it reaches satisfactory precision in \\( n \ll m \\) steps.

**The key inequality.** For more useful information we go back to (35.10). We know that {{< katex >}} \|r_n\| = \|p_n(A) b\| \le \|p_n(A)\| \|b\| {{< /katex >}} is minimal. Unless the right-hand side \\( b \\) has special structure related to that of \\( A \\), the factor that determines the size of this quantity is usually {{< katex >}} \|p_n(A)\| {{< /katex >}}. So the convergence rate of GMRES is generally governed by

{{< katex display >}}
\frac{\| r_n \|}{\| b \|} \le \inf_{p_n \in P_n} \| p_n(A) \|. \tag{35.13}
{{< /katex >}}

This leads to the question: given a matrix \\( A \\) and a number \\( n \\), how small can {{< katex >}} \|p_n(A)\| {{< /katex >}} be? Almost all convergence analyses of Krylov subspace iterations for systems of equations are built on this question.

## Polynomials Small on the Spectrum

The standard way to estimate how small {{< katex >}} \|p_n(A)\| {{< /katex >}} can be is to look for polynomials \\( p(z) \\) that are as small as possible on the spectrum {{< katex >}} \Lambda(A) {{< /katex >}} while still satisfying \\( p(0) = 1 \\). For a polynomial \\( p \\) and a set {{< katex >}} S \subseteq \mathbb{C} {{< /katex >}}, define the scalar

{{< katex display >}}
\| p \|_S = \sup_{z \in S} | p(z) |. \tag{35.14}
{{< /katex >}}

Suppose \\( A \\) is diagonalizable, {{< katex >}} A = V \Lambda V^{-1} {{< /katex >}} with \\( V \\) nonsingular and {{< katex >}} \Lambda {{< /katex >}} diagonal. Then {{< katex >}} p(A) = V p(\Lambda) V^{-1} {{< /katex >}}, and since {{< katex >}} p(\Lambda) {{< /katex >}} is diagonal with entries {{< katex >}} p(\lambda_j) {{< /katex >}},

{{< katex display >}}
\| p(A) \| \le \| V \| \, \| p(\Lambda) \| \, \| V^{-1} \| = \kappa(V) \, \| p \|_{\Lambda(A)}. \tag{35.15}
{{< /katex >}}

Combining this with (35.13) gives the basic convergence theorem for GMRES.

> **Theorem 35.2**
>
> At step \\( n \\) of the GMRES iteration, the residual {{< katex >}} r_n {{< /katex >}} satisfies
>
> {{< katex display >}}
\frac{\| r_n \|}{\| b \|} \le \inf_{p_n \in P_n} \| p_n(A) \| \le \kappa(V) \inf_{p_n \in P_n} \| p_n \|_{\Lambda(A)}, \tag{35.16}
{{< /katex >}}
>
> where {{< katex >}} \Lambda(A) {{< /katex >}} is the set of eigenvalues of \\( A \\), \\( V \\) is a nonsingular matrix of eigenvectors (assuming \\( A \\) is diagonalizable), and {{< katex >}} \|p_n\|_{\Lambda(A)} {{< /katex >}} is defined by (35.14).

In words: GMRES converges quickly if

- \\( A \\) is not too far from normal, in the sense that {{< katex >}} \kappa(V) {{< /katex >}} is not too large, and
- there are properly normalized degree \\( n \\) polynomials whose size on the spectrum {{< katex >}} \Lambda(A) {{< /katex >}} decreases quickly with \\( n \\).

### Example 35.1: eigenvalues clustered away from the origin

Let \\( A \\) be a \\( 200 \times 200 \\) matrix whose entries are independent samples from the real normal distribution of mean 2 and standard deviation {{< katex >}} 0.5/\sqrt{200} {{< /katex >}}. In MATLAB:

```matlab
m = 200; A = 2*eye(m) + 0.5*randn(m)/sqrt(m);    % (35.17)
```

Figure 35.2 plots the eigenvalues of \\( A \\): they are spread roughly uniformly over the disk of radius 1/2 centered at \\( z = 2 \\). Figure 35.3 shows the convergence of GMRES applied to \\( Ax = b \\) with {{< katex >}} b = (1, 1, \ldots, 1)^* {{< /katex >}}.

<p align="center"> <img alt="Figure 35.2: eigenvalues of A filling the disk of radius 1/2 about z = 2" src="/r/img/amath584/fig35-2-eigenvalues-disk.svg" width="45%" style="min-width: 0" /> <img alt="Figure 35.3: GMRES residual norms against n on a log scale, following the line 4^-n" src="/r/img/amath584/fig35-3-gmres-fast.svg" width="53%" style="min-width: 0" /> </p>

<p align="center"><em>Figures 35.2 and 35.3. Left: eigenvalues of a {{< katex >}} 200 \times 200 {{< /katex >}} matrix (35.17) in the complex plane, with the circle of radius 1/2 about {{< katex >}} z = 2 {{< /katex >}} dashed. Right: the GMRES residuals {{< katex >}} \|r_n\|/\|b\| {{< /katex >}} for this matrix, which track {{< katex >}} 4^{-n} {{< /katex >}}.</em></p>

The convergence is extraordinarily steady at a rate of about {{< katex >}} 4^{-n} {{< /katex >}}, reaching about {{< katex >}} 10^{-6} {{< /katex >}} at \\( n = 10 \\).

The rate is easy to explain. Because the spectrum approximately fills the disk, {{< katex >}} \|p(A)\| {{< /katex >}} is approximately minimized by the choice {{< katex >}} p(z) = (1 - z/2)^n {{< /katex >}}. The matrix \\( I - A/2 \\) is a random matrix scaled so that its spectrum approximately fills the disk of radius 1/4 about 0, and so {{< katex >}} \|p(A)\| = \|(I - A/2)^n\| \approx 4^{-n} {{< /katex >}}. This matrix is well-conditioned, with {{< katex >}} \kappa(A) \approx 2.03 {{< /katex >}}, and its departure from normality is modest, with {{< katex >}} \kappa(V) \approx 141 {{< /katex >}}.

This is how matrix iterations behave under favorable circumstances, when \\( A \\) is well behaved (which often means a good preconditioner has been applied). Counting work:

- Six-digit accuracy is reached after ten iterations. Each step is dominated by the matrix-vector product, so the cost is about {{< katex >}} 10 \times 2m^2 = 8.0 \times 10^5 {{< /katex >}} flops.
- Gaussian elimination on the same system would need {{< katex >}} \tfrac{2}{3} m^3 \approx 5.3 \times 10^6 {{< /katex >}} flops.

That is an improvement by a factor close to 7, even though \\( A \\) has no sparsity to exploit and \\( m = 200 \\) is not large. For the same example with \\( m = 2000 \\), GMRES would win by a factor more like 70. For a \\( 2000 \times 2000 \\) matrix with similar spectral properties but 90% or 99% sparsity, the factor would be on the order of 700 or 7000 respectively, and the storage needed by GMRES would also drop dramatically.

### Example 35.2: eigenvalues surrounding the origin

If the eigenvalues "surround the origin," such rapid convergence cannot be expected. Take {{< katex >}} A' = A + D {{< /katex >}}, where \\( A \\) is the matrix of (35.17) and \\( D \\) is the diagonal matrix with complex entries

{{< katex display >}}
d_k = (-2 + 2 \sin\theta_k) + i \cos\theta_k, \qquad \theta_k = \frac{k\pi}{m-1}, \quad 0 \le k \le m - 1.
{{< /katex >}}

Figure 35.4 shows that the eigenvalues now lie in a semicircular cloud that bends around the origin on one side (a "C" shape opening to the left, with its tips at about \\( \pm i \\)). Figure 35.5 shows the GMRES convergence curve.

<p align="center"> <img alt="Figure 35.4: eigenvalues of the modified matrix lying along an arc that bends around the origin" src="/r/img/amath584/fig35-4-eigenvalues-arc.svg" width="45%" style="min-width: 0" /> <img alt="Figure 35.5: GMRES residual norms for the modified matrix, decreasing slowly" src="/r/img/amath584/fig35-5-gmres-slow.svg" width="53%" style="min-width: 0" /> </p>

<p align="center"><em>Figures 35.4 and 35.5. Left: eigenvalues of {{< katex >}} A' = A + D {{< /katex >}}, which now wrap partway around the origin. Right: the GMRES residuals for this matrix, with the {{< katex >}} 4^{-n} {{< /katex >}} rate of the previous example shown for comparison.</em></p>

The convergence is far slower than before. In the book's Figure 35.5 the curve is nearly flat, with {{< katex >}} \|r_n\|/\|b\| {{< /katex >}} still around 0.5 after 12 steps, so that the iteration is no better than Gaussian elimination for this problem. The rerun shown here, which follows the formula for {{< katex >}} d_k {{< /katex >}} as printed, stagnates less severely (the residual is about 0.05 after 12 steps, a reduction by a factor of roughly 0.8 per step instead of 0.25), but the conclusion is the same. In the book's Figure 35.4 the tips of the arc extend somewhat further left, to real part about \\( -0.4 \\), than the printed formula gives, and a longer arc slows convergence further.

The book reports condition numbers {{< katex >}} \kappa(A) \approx 4.32 {{< /katex >}} and {{< katex >}} \kappa(V) \approx 54.0 {{< /katex >}} for this matrix, so conditioning alone does not explain the deterioration. The trouble is caused by the *locations* of the eigenvalues, not their magnitudes (or those of the singular values). If the arc extended further around the origin, convergence would be worse still. When an iterative method stagnates like this, it is time to look for a better preconditioner.
