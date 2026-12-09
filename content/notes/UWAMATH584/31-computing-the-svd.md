---
title: "Computing the SVD"
weight: 310
---

# Computing the SVD

Computing the SVD of an arbitrary matrix can be reduced to computing the eigenvalue decomposition of a hermitian square matrix, but the most obvious reduction is not stable. The standard methods are based implicitly on a different reduction to hermitian form, and for speed they first unitarily bidiagonalize the matrix.

## SVD of \\( A \\) and Eigenvalues of \\( A^{\ast}A \\)

By Theorem 5.4, the SVD {{< katex >}} A = U \Sigma V^* {{< /katex >}} of the \\( m \times n \\) matrix \\( A \\) (\\( m \geq n \\)) is related to the eigenvalue decomposition of {{< katex >}} A^* A {{< /katex >}}:

{{< katex display >}}
A^* A = V \Sigma^* \Sigma V^* .
{{< /katex >}}

So mathematically we could compute the SVD of \\( A \\) as follows:

1. Form {{< katex >}} A^* A {{< /katex >}};
2. Compute the eigenvalue decomposition {{< katex >}} A^* A = V \Lambda V^* {{< /katex >}};
3. Let \\( \Sigma \\) be the \\( m \times n \\) nonnegative diagonal square root of \\( \Lambda \\);
4. Solve the system {{< katex >}} U \Sigma = A V {{< /katex >}} for unitary \\( U \\) (e.g., via QR factorization).

This algorithm is used often, frequently by people who have rediscovered the SVD on their own. ({{< katex >}} A^* A {{< /katex >}} is known as the *covariance matrix* of \\( A \\) and has familiar interpretations in statistics and elsewhere.) But it is unstable, because it reduces the SVD problem to an eigenvalue problem that may be much more sensitive to perturbations.

Here is the argument. When a hermitian matrix {{< katex >}} A^* A {{< /katex >}} is perturbed by \\( \delta B \\), the absolute change in each eigenvalue is bounded by the 2-norm of the perturbation:

{{< katex display >}}
|\lambda_k(A^* A + \delta B) - \lambda_k(A^* A)| \leq \| \delta B \|_2 .
{{< /katex >}}

A similar bound holds for the singular values of \\( A \\) itself (this follows from (31.2) below):

{{< katex display >}}
|\sigma_k(A + \delta A) - \sigma_k(A)| \leq \| \delta A \|_2 .
{{< /katex >}}

So a backward stable algorithm for computing singular values would produce {{< katex >}} \tilde{\sigma}_k {{< /katex >}} satisfying

{{< katex display >}}
\tilde{\sigma}_k = \sigma_k(A + \delta A), \qquad \frac{\| \delta A \|}{\| A \|} = O(\epsilon_{\text{machine}}), \tag{31.1}
{{< /katex >}}

which would imply

{{< katex display >}}
|\tilde{\sigma}_k - \sigma_k| = O(\epsilon_{\text{machine}} \| A \|) .
{{< /katex >}}

Compare this with going through {{< katex >}} \lambda_k(A^* A) {{< /katex >}}. Even if {{< katex >}} \lambda_k(A^* A) {{< /katex >}} is computed stably, we must expect errors of order

{{< katex display >}}
|\tilde{\lambda}_k - \lambda_k| = O(\epsilon_{\text{machine}} \| A^* A \|) = O(\epsilon_{\text{machine}} \| A \|^2) .
{{< /katex >}}

Taking square roots to get {{< katex >}} \sigma_k {{< /katex >}},

{{< katex display >}}
|\tilde{\sigma}_k - \sigma_k| = O\left( |\tilde{\lambda}_k - \lambda_k| / \sqrt{\lambda_k} \right) = O(\epsilon_{\text{machine}} \| A \|^2 / \sigma_k) .
{{< /katex >}}

This is worse than the backward stable result by a factor {{< katex >}} O(\| A \| / \sigma_k) {{< /katex >}}. For the dominant singular values, with {{< katex >}} \sigma_k \approx \| A \| {{< /katex >}}, that is harmless. For singular values with {{< katex >}} \sigma_k \ll \| A \| {{< /katex >}} it is a serious problem. For the smallest singular value {{< katex >}} \sigma_n {{< /katex >}}, we must expect a loss of accuracy of order \\( \kappa(A) \\): a "squaring of the condition number", just as in the use of the normal equations for least squares problems (Lecture 19).

## A Different Reduction to an Eigenvalue Problem

There is a stable way to reduce the SVD to an eigenvalue problem. Assume \\( A \\) is square, \\( m = n \\); this is no real restriction, since we will see that rectangular singular value problems can be reduced to square ones. Consider the \\( 2m \times 2m \\) hermitian matrix

{{< katex display >}}
H = \begin{bmatrix} 0 & A^* \\ A & 0 \end{bmatrix} . \tag{31.2}
{{< /katex >}}

Since {{< katex >}} A = U \Sigma V^* {{< /katex >}} implies {{< katex >}} A V = U \Sigma {{< /katex >}} and {{< katex >}} A^* U = V \Sigma^* = V \Sigma {{< /katex >}}, we have the block \\( 2 \times 2 \\) equation

{{< katex display >}}
\begin{bmatrix} 0 & A^* \\ A & 0 \end{bmatrix}
\begin{bmatrix} V & V \\ U & -U \end{bmatrix}
=
\begin{bmatrix} V & V \\ U & -U \end{bmatrix}
\begin{bmatrix} \Sigma & 0 \\ 0 & -\Sigma \end{bmatrix}, \tag{31.3}
{{< /katex >}}

which amounts to an eigenvalue decomposition of \\( H \\). So the singular values of \\( A \\) are the absolute values of the eigenvalues of \\( H \\), and the singular vectors of \\( A \\) can be read off from the eigenvectors of \\( H \\).

One could therefore get the SVD of a square \\( A \\) by forming \\( H \\) and computing its eigenvalue decomposition. Unlike the use of {{< katex >}} A A^* {{< /katex >}} or {{< katex >}} A^* A {{< /katex >}}, this is stable: the eigenvalues of \\( H \\) are {{< katex >}} \pm \sigma_k {{< /katex >}}, not {{< katex >}} \sigma_k^2 {{< /katex >}}, and {{< katex >}} \| H \| = \| A \| {{< /katex >}}, so nothing gets squared. The standard SVD algorithms are based on this idea, but in disguise: no matrix of dimension as large as \\( m + n \\) is ever formed explicitly. The key to making the process fast is an initial unitary reduction to bidiagonal form.

## Two Phases

Hermitian eigenvalue problems are usually solved in two phases: reduce to tridiagonal form, then diagonalize the tridiagonal matrix. Since the work of Golub, Kahan, and others in the 1960s, the analogous two-phase approach has been standard for the SVD. The matrix is brought to bidiagonal form, and then the bidiagonal matrix is diagonalized:

{{< katex display >}}
\underset{\textstyle A}{\begin{bmatrix}
\times & \times & \times & \times \\
\times & \times & \times & \times \\
\times & \times & \times & \times \\
\times & \times & \times & \times \\
\times & \times & \times & \times \\
\times & \times & \times & \times
\end{bmatrix}}
\ \xrightarrow{\text{Phase 1}} \
\underset{\textstyle B}{\begin{bmatrix}
\times & \times & & \\
 & \times & \times & \\
 & & \times & \times \\
 & & & \times \\
 & & & \\
 & & &
\end{bmatrix}}
\ \xrightarrow{\text{Phase 2}} \
\underset{\textstyle \Sigma}{\begin{bmatrix}
\times & & & \\
 & \times & & \\
 & & \times & \\
 & & & \times \\
 & & & \\
 & & &
\end{bmatrix}} .
{{< /katex >}}

Phase 1 takes a finite number of operations, {{< katex >}} O(mn^2) {{< /katex >}} flops. Phase 2 in principle takes infinitely many, but the standard algorithms converge superlinearly, so only {{< katex >}} O(n \log(\lvert \log(\epsilon_{\text{machine}}) \rvert)) {{< /katex >}} iterations are needed for convergence to order {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}}. Treating {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} as a constant, convergence takes \\( O(n) \\) iterations. Because the matrix is bidiagonal, each iteration costs only \\( O(n) \\) flops, so Phase 2 costs {{< katex >}} O(n^2) {{< /katex >}} flops in all (assuming singular values but not vectors are required). So although Phase 1 is finite and Phase 2 is in principle infinite, in practice Phase 2 is much the cheaper, just as for the symmetric eigenvalue problem.

## Golub-Kahan Bidiagonalization

In Phase 1 we bring \\( A \\) to bidiagonal form by applying *distinct* unitary operations on the left and right. This is different from the eigenvalue case, where the same unitary operations had to be applied on both sides so that each step was a similarity transformation, and where as a result we could only introduce zeros below the first subdiagonal. Here we can completely triangularize and also introduce zeros above the first superdiagonal.

The simplest method is *Golub-Kahan bidiagonalization*. Householder reflectors are applied alternately on the left and the right. Each left reflection introduces a column of zeros below the diagonal. The right reflection that follows introduces a row of zeros to the right of the first superdiagonal, leaving intact the zeros just introduced in the column. For a \\( 6 \times 4 \\) matrix, the first two pairs of reflections look like this (blank entries are zeros already established; explicit zeros are the ones just created):

{{< katex display >}}
\underset{\textstyle A}{\begin{bmatrix}
\times & \times & \times & \times \\
\times & \times & \times & \times \\
\times & \times & \times & \times \\
\times & \times & \times & \times \\
\times & \times & \times & \times \\
\times & \times & \times & \times
\end{bmatrix}}
\ \xrightarrow{U_1^* \cdot} \
\underset{\textstyle U_1^* A}{\begin{bmatrix}
\times & \times & \times & \times \\
0 & \times & \times & \times \\
0 & \times & \times & \times \\
0 & \times & \times & \times \\
0 & \times & \times & \times \\
0 & \times & \times & \times
\end{bmatrix}}
\ \xrightarrow{\cdot V_1} \
\underset{\textstyle U_1^* A V_1}{\begin{bmatrix}
\times & \times & 0 & 0 \\
 & \times & \times & \times \\
 & \times & \times & \times \\
 & \times & \times & \times \\
 & \times & \times & \times \\
 & \times & \times & \times
\end{bmatrix}}
{{< /katex >}}

{{< katex display >}}
\xrightarrow{U_2^* \cdot} \
\underset{\textstyle U_2^* U_1^* A V_1}{\begin{bmatrix}
\times & \times & & \\
 & \times & \times & \times \\
 & 0 & \times & \times \\
 & 0 & \times & \times \\
 & 0 & \times & \times \\
 & 0 & \times & \times
\end{bmatrix}}
\ \xrightarrow{\cdot V_2} \
\underset{\textstyle U_2^* U_1^* A V_1 V_2}{\begin{bmatrix}
\times & \times & & \\
 & \times & \times & 0 \\
 & & \times & \times \\
 & & \times & \times \\
 & & \times & \times \\
 & & \times & \times
\end{bmatrix}} .
{{< /katex >}}

Left-multiplication by {{< katex >}} U_1^* {{< /katex >}} modifies rows 1 to \\( m \\), introducing zeros in column 1 below the diagonal. Right-multiplication by {{< katex >}} V_1 {{< /katex >}} modifies columns 2 to \\( n \\), introducing zeros in row 1 without destroying the zeros in column 1 (it does not touch column 1 at all). The process continues with operations on rows 2 to \\( m \\), then columns 3 to \\( n \\), and so on.

At the end, \\( n \\) reflectors have been applied on the left and \\( n - 2 \\) on the right. The pattern of floating point operations resembles two Householder QR factorizations interleaved with each other, one operating on the \\( m \times n \\) matrix \\( A \\) and the other on the \\( n \times m \\) matrix {{< katex >}} A^* {{< /katex >}}. The total operation count is therefore twice that of a QR factorization (10.9):

{{< katex display >}}
\text{Work for Golub-Kahan bidiagonalization:} \quad \sim 4mn^2 - \frac{4}{3} n^3 \text{ flops.} \tag{31.4}
{{< /katex >}}

## Faster Methods for Phase 1

For \\( m \gg n \\), this count is unnecessarily large. A single QR factorization would introduce zeros everywhere below the diagonal, and for \\( m \gg n \\) those are the great majority of the zeros needed. Yet Golub-Kahan costs twice as much as a QR factorization.

### LHC bidiagonalization

This suggests a different method for \\( m \gg n \\), first proposed by Lawson and Hanson and later developed by Chan: *LHC (Lawson-Hanson-Chan) bidiagonalization*. Schematically:

<p align="center"> <img alt="Lawson-Hanson-Chan bidiagonalization: full matrix, then upper-triangular, then bidiagonal" src="/r/img/amath584/lec31-lhc-bidiagonalization.svg" width="60%" /> </p>

<p align="center"><em>LHC bidiagonalization. A QR factorization leaves only the top {{< katex >}} n \times n {{< /katex >}} triangle nonzero; Golub-Kahan is then applied to that square block (dashed).</em></p>

We begin by computing the QR factorization \\( A = QR \\). Then we compute the Golub-Kahan bidiagonalization {{< katex >}} B = U^* R V {{< /katex >}} of \\( R \\). The QR factorization requires {{< katex >}} 2mn^2 - \frac{2}{3} n^3 {{< /katex >}} flops (10.9), and the Golub-Kahan procedure, which now only has to operate on the upper \\( n \times n \\) submatrix, requires {{< katex >}} \frac{8}{3} n^3 {{< /katex >}} flops. The total is

{{< katex display >}}
\text{Work for LHC bidiagonalization:} \quad \sim 2mn^2 + 2n^3 \text{ flops.} \tag{31.5}
{{< /katex >}}

This is cheaper than Golub-Kahan bidiagonalization for {{< katex >}} m > \frac{5}{3} n {{< /katex >}}. (Setting (31.4) equal to (31.5) gives {{< katex >}} 2mn^2 = \frac{10}{3} n^3 {{< /katex >}}.) Curiously, the LHC procedure creates zeros and then destroys them again (in the lower triangle of the upper \\( n \times n \\) square of \\( A \\)), but there is a net gain.

### Three-step bidiagonalization

LHC is advantageous only when {{< katex >}} m > \frac{5}{3} n {{< /katex >}}, but the idea generalizes to give a saving for any \\( m > n \\). The trick is to apply the QR factorization not at the beginning of the computation but at a suitable point in the middle. This helps because in the Golub-Kahan process, a matrix with \\( m > n \\) becomes skinnier as the bidiagonalization proceeds. If the initial aspect ratio is, say, \\( m/n = 3/2 \\), it steadily grows to \\( 5/3 \\) and \\( 2 \\) and beyond. After step \\( k \\), the aspect ratio of the remaining matrix is {{< katex >}} (m-k)/(n-k) {{< /katex >}}, and when this gets sufficiently large it makes sense to perform a QR factorization to reduce the problem to a square matrix. Schematically:

<p align="center"> <img alt="Three-step bidiagonalization: partial Golub-Kahan, then QR of the remaining block, then Golub-Kahan on the triangle" src="/r/img/amath584/lec31-three-step-bidiagonalization.svg" width="80%" /> </p>

<p align="center"><em>Three-step bidiagonalization. Golub-Kahan steps bidiagonalize the first {{< katex >}} k {{< /katex >}} rows and columns, leaving a tall full block (dashed); a QR factorization makes that block upper-triangular; Golub-Kahan on the resulting square triangle finishes the job.</em></p>

When should the QR factorization be performed? If the only aim is to minimize the operation count, the answer is: when the aspect ratio reaches {{< katex >}} (m-k)/(n-k) = 2 {{< /katex >}}. This choice leads to

{{< katex display >}}
\text{Work for three-step bidiagonalization:} \quad \sim 4mn^2 - \frac{4}{3} n^3 - \frac{2}{3} (m-n)^3 \text{ flops,} \tag{31.6}
{{< /katex >}}

a modest improvement over the other two methods for \\( n < m < 2n \\).

Figure 31.1 plots the three operation counts (31.4), (31.5), and (31.6) against the aspect ratio \\( m/n \\).

<p align="center"> <img alt="Figure 31.1: flops over n cubed against m over n for one-step, two-step, and three-step bidiagonalization" src="/r/img/amath584/fig31-1-bidiagonalization-flops.svg" width="80%" /> </p>

<p align="center"><em>Figure 31.1. Operation counts of the three bidiagonalization methods as a function of {{< katex >}} m/n {{< /katex >}}. Beyond {{< katex >}} m/n = 2 {{< /katex >}} the three-step method reduces to LHC.</em></p>

The one-step (Golub-Kahan) line starts at \\( 8/3 \\) at \\( m/n = 1 \\) and crosses the two-step (LHC) line, which starts at \\( 4 \\), at \\( m/n = 5/3 \\). The three-step curve agrees with Golub-Kahan at \\( m/n = 1 \\) and with LHC at \\( m/n = 2 \\) (where both equal \\( 6 \\)), and lies slightly below both in between, a smooth interpolant between the two. The improvement is small enough that in practice, considerations other than the flop count may determine which method is best on a real machine.

## Phase 2

In Phase 2 the SVD of the bidiagonal matrix \\( B \\) is determined. From the 1960s to the 1990s the standard algorithm for this was a variant of the QR algorithm. More recently divide-and-conquer algorithms have also become competitive, and are likely to become the standard. The book gives no details.
