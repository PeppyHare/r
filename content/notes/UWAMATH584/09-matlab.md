---
title: "MATLAB"
weight: 90
---

# MATLAB

Learning numerical linear algebra requires a habit of experimenting on the computer. This lecture runs three MATLAB experiments, and along the way makes the first observations about the stability of Gram-Schmidt orthogonalization.

## MATLAB

MATLAB is a language for mathematical computation whose fundamental data types are vectors and matrices. Compared with Fortran or C it works at a higher mathematical level: hundreds of operations such as matrix inversion, the singular value decomposition, and the fast Fourier transform are built-in commands. It is also a problem-solving environment, with an interpreter in place of a compiler and in-line 2D and 3D graphics.

Since the 1980s it has become a widespread tool among numerical analysts and engineers, and for small- and medium-scale experimentation in numerical linear algebra it is the language of choice. The book uses it for a limited number of experiments and some exercises, and does not describe the language systematically; a reading knowledge is enough.

## Experiment 1: Discrete Legendre Polynomials

In Lecture 7 we looked at the Vandermonde "matrix" whose "columns" are the monomials {{< katex >}} 1, x, x^2, x^3 {{< /katex >}} on \\( [-1, 1] \\). We now make it a true Vandermonde matrix by discretizing \\( [-1, 1] \\) with 257 equally spaced points, and compute its reduced QR factorization.

```matlab
x = (-128:128)'/128;         % Set x to a discretization of [-1,1].
A = [x.^0 x.^1 x.^2 x.^3];   % Construct Vandermonde matrix.
[Q,R] = qr(A,0);             % Find its reduced QR factorization.
```

Notes on the commands:

- In the first line, the prime `'` converts `(-128:128)` from a row to a column vector.
- In the second line, `.^` denotes *entrywise* powers.
- In the third line, `qr` is the built-in function for QR factorizations, and the argument `0` asks for a reduced factorization instead of a full one. The method behind it is Householder triangularization (Lecture 10), not Gram-Schmidt, but that makes no difference here.
- The semicolons suppress the printed output (`x`, `A`, `Q`, and `R`).

The columns of \\( Q \\) are essentially the first four Legendre polynomials of Figure 7.1. They differ slightly, by amounts close to plotting accuracy, because the continuous inner product on \\( [-1, 1] \\) has been replaced by a discrete analogue. They also differ in normalization, since a Legendre polynomial should satisfy {{< katex >}} P_k(1) = 1 {{< /katex >}}. We fix the normalization by dividing each column of \\( Q \\) by its final entry, which is a right-multiplication by a \\( 4 \times 4 \\) diagonal matrix:

```matlab
scale = Q(257,:);            % Select last row of Q.
Q = Q*diag(1 ./scale);       % Rescale columns by these numbers.
plot(Q)                      % Plot columns of rescaled Q.
```

The resulting plot looks just like Figure 7.1:

<p align="center"> <img alt="The four rescaled columns of Q plotted against x: discrete Legendre polynomials of degrees 0 to 3" src="/r/img/amath584/lec09-discrete-legendre.svg" width="75%" /> </p>

<p align="center"><em>The four rescaled columns of {{< katex >}} Q {{< /katex >}} from Experiment 1, plotted against the grid {{< katex >}} x {{< /katex >}}. To plotting accuracy they are the Legendre polynomials {{< katex >}} P_0, \ldots, P_3 {{< /katex >}}.</em></p>

In Fortran or C this would have taken dozens of lines with loops and nested loops. In these six lines of MATLAB there is no explicit loop at all, though every line contains at least one implicit loop.

## Experiment 2: Classical vs. Modified Gram-Schmidt

The second experiment explores the difference in numerical stability between the classical and modified Gram-Schmidt algorithms.

First we build a square matrix \\( A \\) with random singular vectors and widely varying singular values, spaced by factors of 2 between {{< katex >}} 2^{-1} {{< /katex >}} and {{< katex >}} 2^{-80} {{< /katex >}}.

```matlab
[U,X] = qr(randn(80));       % Set U to a random orthogonal matrix.
[V,X] = qr(randn(80));       % Set V to a random orthogonal matrix.
S = diag(2.^(-1:-1:-80));    % Set S to a diagonal matrix with
                             %   exponentially graded entries.
A = U*S*V;                   % Set A to a matrix with these entries
                             %   as singular values.
```

Then we compute QR factorizations of \\( A \\) with Algorithms 7.1 and 8.1. Here `clgs` and `mgs` are MATLAB implementations of those two algorithms (not listed in the book).

```matlab
[QC,RC] = clgs(A);           % Factorization Q^(c) R^(c) by classical Gram-Schmidt.
[QM,RM] = mgs(A);            % Factorization Q^(m) R^(m) by modified Gram-Schmidt.
```

Finally we plot the diagonal elements {{< katex >}} r_{jj} {{< /katex >}} from both computations on a logarithmic scale. Since {{< katex >}} r_{jj} = \| P_j a_j \| {{< /katex >}}, this shows the size of the projection at each step.

<p align="center"> <img alt="Figure 9.1: computed diagonal entries r_jj against j on a log scale for classical and modified Gram-Schmidt" src="/r/img/amath584/fig09-1-cgs-vs-mgs.svg" /> </p>

<p align="center"><em>Figure 9.1. Computed {{< katex >}} r_{jj} {{< /katex >}} against {{< katex >}} j {{< /katex >}} for a matrix with singular values {{< katex >}} 2^{-1}, \ldots, 2^{-80} {{< /katex >}}, in IEEE double precision (about 16 digits). Circles: classical Gram-Schmidt. Crosses: modified Gram-Schmidt. The dashed line is {{< katex >}} 2^{-j} {{< /katex >}}. (Rerun with a different random matrix from the book's.)</em></p>

### What Figure 9.1 shows

**A steady decrease following {{< katex >}} 2^{-j} {{< /katex >}}.** Both sets of {{< katex >}} r_{jj} {{< /katex >}} initially fall along the line {{< katex >}} 2^{-j} {{< /katex >}}. So {{< katex >}} r_{jj} {{< /katex >}} is not exactly the \\( j \\)th singular value of \\( A \\), but it is a reasonably good approximation. A rough explanation: write the SVD of \\( A \\) in the form (5.3),

{{< katex display >}}
A = 2^{-1} u_1 v_1^* + 2^{-2} u_2 v_2^* + 2^{-3} u_3 v_3^* + \cdots + 2^{-80} u_{80} v_{80}^*,
{{< /katex >}}

where {{< katex >}} \{u_j\} {{< /katex >}} and {{< katex >}} \{v_j\} {{< /katex >}} are the left and right singular vectors of \\( A \\). The \\( j \\)th column of \\( A \\) is then

{{< katex display >}}
a_j = 2^{-1} \overline{v}_{j1} u_1 + 2^{-2} \overline{v}_{j2} u_2 + 2^{-3} \overline{v}_{j3} u_3 + \cdots + 2^{-80} \overline{v}_{j,80} u_{80}.
{{< /katex >}}

Because the singular vectors are random, the numbers {{< katex >}} \overline{v}_{ji} {{< /katex >}} should all have similar magnitude, on the order of {{< katex >}} 80^{-1/2} \approx 0.1 {{< /katex >}}. Each column is therefore dominated by its {{< katex >}} u_1 {{< /katex >}} component, so the first vector {{< katex >}} q_1 {{< /katex >}} is likely to be approximately {{< katex >}} u_1 {{< /katex >}}, with {{< katex >}} r_{11} {{< /katex >}} on the order of {{< katex >}} 2^{-1} \times 80^{-1/2} {{< /katex >}}. Orthogonalizing at the next step removes the {{< katex >}} u_1 {{< /katex >}} direction, giving {{< katex >}} q_2 {{< /katex >}} approximately equal to {{< katex >}} u_2 {{< /katex >}} with {{< katex >}} r_{22} {{< /katex >}} on the order of {{< katex >}} 2^{-2} \times 80^{-1/2} {{< /katex >}}, and so on.

**The decrease stops.** The geometric decrease of {{< katex >}} r_{jj} {{< /katex >}} does not continue all the way to \\( j = 80 \\). This is a consequence of rounding errors, and the two algorithms behave differently:

| Algorithm | Where the computed {{< katex >}} r_{jj} {{< /katex >}} level off |
|---|---|
| Classical Gram-Schmidt (circles) | about {{< katex >}} 10^{-8} {{< /katex >}}, the level of {{< katex >}} \sqrt{\epsilon_{\text{machine}}} {{< /katex >}} |
| Modified Gram-Schmidt (crosses) | about {{< katex >}} 10^{-16} {{< /katex >}}, the level of {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} |

In the book's run the classical numbers never get smaller than about {{< katex >}} 10^{-8} {{< /katex >}}. The modified numbers shrink eight orders of magnitude further, down to the order of {{< katex >}} 10^{-16} {{< /katex >}}, which is *machine epsilon* for the computer used. (Machine epsilon is defined in Lecture 13.) The exact plateau heights depend on the random matrix: in the rerun plotted above, the classical values level off somewhat above the {{< katex >}} \sqrt{\epsilon_{\text{machine}}} {{< /katex >}} line, around {{< katex >}} 10^{-6} {{< /katex >}}, and the modified values a little below the {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} line. The gap of many orders of magnitude between the two algorithms is the point.

Some algorithms are more stable than others, and classical Gram-Schmidt is one of the unstable ones. It is rarely used, except sometimes on parallel computers where advantages related to communication can outweigh the instability.

## Experiment 3: Numerical Loss of Orthogonality

There is a second, different kind of instability, and this one affects both the modified and the classical Gram-Schmidt algorithms: in floating point arithmetic they can produce vectors {{< katex >}} q_j {{< /katex >}} that are far from orthogonal. The loss of orthogonality occurs when \\( A \\) is close to rank-deficient, and like most instabilities it can show up even in low dimensions.

### On paper

Consider the matrix

{{< katex display >}}
A = \begin{bmatrix} 0.70000 & 0.70711 \\ 0.70001 & 0.70711 \end{bmatrix} \tag{9.1}
{{< /katex >}}

on a computer that rounds all computed results to five digits of relative accuracy (Lecture 13). The classical and modified algorithms are identical in the \\( 2 \times 2 \\) case.

At step \\( j = 1 \\) the first column is normalized, giving in five-digit arithmetic

{{< katex display >}}
r_{11} = 0.98996, \qquad q_1 = a_1 / r_{11} = \begin{bmatrix} 0.70000/0.98996 \\ 0.70001/0.98996 \end{bmatrix} = \begin{bmatrix} 0.70710 \\ 0.70711 \end{bmatrix}.
{{< /katex >}}

At step \\( j = 2 \\) the component of {{< katex >}} a_2 {{< /katex >}} in the direction of {{< katex >}} q_1 {{< /katex >}} is computed and subtracted out, again rounding to five digits:

{{< katex display >}}
r_{12} = q_1^* a_2 = 0.70710 \times 0.70711 + 0.70711 \times 0.70711 = 1.0000,
{{< /katex >}}

{{< katex display >}}
v_2 = a_2 - r_{12} q_1 = \begin{bmatrix} 0.70711 \\ 0.70711 \end{bmatrix} - \begin{bmatrix} 0.70710 \\ 0.70711 \end{bmatrix} = \begin{bmatrix} 0.00001 \\ 0.00000 \end{bmatrix}.
{{< /katex >}}

This computed {{< katex >}} v_2 {{< /katex >}} is dominated by errors: it is the difference of two nearly equal vectors, and all that survives is rounding noise in the last digit. Normalizing it gives the final computed \\( Q \\),

{{< katex display >}}
Q = \begin{bmatrix} 0.70710 & 1.0000 \\ 0.70711 & 0.0000 \end{bmatrix},
{{< /katex >}}

which is not close to any orthogonal matrix.

### In MATLAB

On a computer with sixteen-digit precision we still lose about five digits of orthogonality when modified Gram-Schmidt is applied to (9.1). The function `eye` generates the identity of the given dimension.

```matlab
A = [.70000 .70711
     .70001 .70711];         % Define A.
[Q,R] = qr(A);               % Compute factor Q by Householder.
norm(Q'*Q-eye(2))            %   Test orthogonality of Q.
[Q,R] = mgs(A);              % Compute factor Q by modified G-S.
norm(Q'*Q-eye(2))            %   Test orthogonality of Q.
```

The two lines without semicolons print

```
ans = 2.3515e-16,     ans = 2.3014e-11.
```

So {{< katex >}} \| Q^* Q - I \| {{< /katex >}} is at the level of machine precision for Householder, but about {{< katex >}} 10^{-11} {{< /katex >}} for modified Gram-Schmidt: five digits of orthogonality are gone.
