---
title: "QR Algorithm without Shifts"
weight: 280
---

# QR Algorithm without Shifts

The QR algorithm dates to the early 1960s and is the standard way to compute all the eigenvalues of a matrix. The point of this lecture is that its simplest form can be understood as a stable procedure for computing QR factorizations of the matrix powers {{< katex >}} A, A^2, A^3, \ldots {{< /katex >}}.

## The QR Algorithm

The basic version is very short.

```pseudocode
\begin{algorithm}
\caption{Algorithm 28.1: "Pure" QR Algorithm}
\begin{algorithmic}
\State $A^{(0)} = A$
\For{$k = 1, 2, \ldots$}
    \State $Q^{(k)} R^{(k)} = A^{(k-1)}$ \Comment{QR factorization of $A^{(k-1)}$}
    \State $A^{(k)} = R^{(k)} Q^{(k)}$ \Comment{Recombine factors in reverse order}
\EndFor
\end{algorithmic}
\end{algorithm}
```

We factor, multiply the factors back together in the opposite order, and repeat. Under suitable assumptions this converges to a Schur form of \\( A \\): upper-triangular for a general matrix, diagonal if \\( A \\) is hermitian. To keep things simple we assume, as in Lecture 27, that \\( A \\) is real and symmetric with real eigenvalues {{< katex >}} \lambda_j {{< /katex >}} and orthonormal eigenvectors {{< katex >}} q_j {{< /katex >}}. So what we care about is convergence of the matrices {{< katex >}} A^{(k)} {{< /katex >}} to diagonal form.

For this to say anything about eigenvalues, each step has to be a similarity transformation, and it is. The algorithm first triangularizes by forming {{< katex >}} R^{(k)} = (Q^{(k)})^T A^{(k-1)} {{< /katex >}}, and then multiplying on the right by {{< katex >}} Q^{(k)} {{< /katex >}} gives

{{< katex display >}}
A^{(k)} = (Q^{(k)})^T A^{(k-1)} Q^{(k)} .
{{< /katex >}}

This is exactly the "bad idea" of Lecture 26: triangularize from the left, then apply the same orthogonal matrix on the right and lose the zeros. As a way to reach triangular form in one step it fails, but as the basis of an iteration it is powerful.

Like Rayleigh quotient iteration, the QR algorithm for real symmetric matrices converges cubically, but only once shifts are introduced. Shifts are one of three modifications that turn Algorithm 28.1 into something practical:

1. Before iterating, \\( A \\) is reduced to tridiagonal form (Lecture 26).
2. Instead of {{< katex >}} A^{(k)} {{< /katex >}}, a shifted matrix {{< katex >}} A^{(k)} - \mu^{(k)} I {{< /katex >}} is factored at each step, where {{< katex >}} \mu^{(k)} {{< /katex >}} is some eigenvalue estimate.
3. Whenever possible, and in particular whenever an eigenvalue is found, the problem is "deflated" by breaking {{< katex >}} A^{(k)} {{< /katex >}} into submatrices.

With these modifications the outline is as follows.

```pseudocode
\begin{algorithm}
\caption{Algorithm 28.2: "Practical" QR Algorithm}
\begin{algorithmic}
\State $(Q^{(0)})^T A^{(0)} Q^{(0)} = A$ \Comment{$A^{(0)}$ is a tridiagonalization of $A$}
\For{$k = 1, 2, \ldots$}
    \State Pick a shift $\mu^{(k)}$ \Comment{e.g., choose $\mu^{(k)} = A^{(k-1)}_{mm}$}
    \State $Q^{(k)} R^{(k)} = A^{(k-1)} - \mu^{(k)} I$ \Comment{QR factorization of $A^{(k-1)} - \mu^{(k)} I$}
    \State $A^{(k)} = R^{(k)} Q^{(k)} + \mu^{(k)} I$ \Comment{Recombine factors in reverse order}
    \If{any off-diagonal element $A^{(k)}_{j,j+1}$ is sufficiently close to zero}
        \State set $A_{j,j+1} = A_{j+1,j} = 0$ to obtain a block-diagonal $A^{(k)}$ with blocks $A_1$, $A_2$
        \State and now apply the QR algorithm to $A_1$ and $A_2$
    \EndIf
\EndFor
\end{algorithmic}
\end{algorithm}
```

The deflation step splits the matrix as

{{< katex display >}}
\begin{bmatrix} A_1 & 0 \\ 0 & A_2 \end{bmatrix} = A^{(k)} ,
{{< /katex >}}

after which the two blocks are independent eigenvalue problems.

The QR algorithm with well-chosen shifts has been the standard method for computing all eigenvalues of a matrix since the early 1960s. Its only serious competitor, the divide-and-conquer algorithm of Lecture 30, emerged in the 1990s. Tridiagonalization was covered in Lecture 26, shifts are the subject of Lecture 29, and the book does not discuss deflation further. For the rest of this lecture we study only the pure algorithm and explain how it finds eigenvalues.

## Unnormalized Simultaneous Iteration

The strategy is to relate the QR algorithm to *simultaneous iteration*, whose behavior is easier to see.

Simultaneous iteration (also called *block power iteration*) applies the power iteration to several vectors at once. Start with \\( n \\) linearly independent vectors {{< katex >}} v_1^{(0)}, \ldots, v_n^{(0)} {{< /katex >}}. Just as {{< katex >}} A^k v_1^{(0)} {{< /katex >}} converges (under suitable assumptions) to the eigenvector for the eigenvalue of largest absolute value, it is plausible that the space {{< katex >}} \langle A^k v_1^{(0)}, \ldots, A^k v_n^{(0)} \rangle {{< /katex >}} converges to the space {{< katex >}} \langle q_1, \ldots, q_n \rangle {{< /katex >}} spanned by the eigenvectors for the \\( n \\) eigenvalues largest in absolute value.

In matrix notation, define the \\( m \times n \\) initial matrix

{{< katex display >}}
V^{(0)} = \left[ \begin{array}{c|c|c} & & \\ v_1^{(0)} & \cdots & v_n^{(0)} \\ & & \end{array} \right], \tag{28.1}
{{< /katex >}}

and let {{< katex >}} V^{(k)} {{< /katex >}} be the result of \\( k \\) applications of \\( A \\):

{{< katex display >}}
V^{(k)} = A^k V^{(0)} = \left[ \begin{array}{c|c|c} & & \\ v_1^{(k)} & \cdots & v_n^{(k)} \\ & & \end{array} \right]. \tag{28.2}
{{< /katex >}}

We want the column space of {{< katex >}} V^{(k)} {{< /katex >}}, so we extract a well-behaved basis for it with a reduced QR factorization:

{{< katex display >}}
\hat{Q}^{(k)} \hat{R}^{(k)} = V^{(k)} . \tag{28.3}
{{< /katex >}}

Here {{< katex >}} \hat{Q}^{(k)} {{< /katex >}} is \\( m \times n \\) and {{< katex >}} \hat{R}^{(k)} {{< /katex >}} is \\( n \times n \\). We expect that as \\( k \to \infty \\) the successive columns of {{< katex >}} \hat{Q}^{(k)} {{< /katex >}} converge to the eigenvectors {{< katex >}} \pm q_1, \pm q_2, \ldots, \pm q_n {{< /katex >}}.

The justification follows the analysis of power iteration in Lecture 27. Expanding in eigenvectors,

{{< katex display >}}
\begin{aligned}
v_j^{(0)} &= a_{1j} q_1 + \cdots + a_{mj} q_m, \\
v_j^{(k)} &= \lambda_1^k a_{1j} q_1 + \cdots + \lambda_m^k a_{mj} q_m .
\end{aligned}
{{< /katex >}}

Simple convergence results hold under two assumptions. The first is that the leading \\( n + 1 \\) eigenvalues are distinct in absolute value:

{{< katex display >}}
|\lambda_1| > |\lambda_2| > \cdots > |\lambda_n| > |\lambda_{n+1}| \geq |\lambda_{n+2}| \geq \cdots \geq |\lambda_m| . \tag{28.4}
{{< /katex >}}

The second is that the expansion coefficients {{< katex >}} a_{ij} {{< /katex >}} are, in an appropriate sense, nonsingular. Let {{< katex >}} \hat{Q} {{< /katex >}} be the \\( m \times n \\) matrix whose columns are the eigenvectors {{< katex >}} q_1, q_2, \ldots, q_n {{< /katex >}}. (This {{< katex >}} \hat{Q} {{< /katex >}}, a matrix of eigenvectors, is not the same thing as the QR factor {{< katex >}} \hat{Q}^{(k)} {{< /katex >}}.) We assume:

{{< katex display >}}
\text{All the leading principal submatrices of } \hat{Q}^T V^{(0)} \text{ are nonsingular.} \tag{28.5}
{{< /katex >}}

The leading principal submatrices are the upper-left square blocks of dimensions {{< katex >}} 1 \times 1, 2 \times 2, \ldots, n \times n {{< /katex >}}. Condition (28.5) is equivalent to {{< katex >}} \hat{Q}^T V^{(0)} {{< /katex >}} having an LU factorization.

> **Theorem 28.1**
>
> Suppose that the iteration (28.1)-(28.3) is carried out and that assumptions (28.4) and (28.5) are satisfied. Then as \\( k \to \infty \\), the columns of the matrices {{< katex >}} \hat{Q}^{(k)} {{< /katex >}} converge linearly to the eigenvectors of \\( A \\):
>
> {{< katex display >}} \| q_j^{(k)} - \pm q_j \| = O(C^k) \tag{28.6} {{< /katex >}}
>
> for each \\( j \\) with {{< katex >}} 1 \leq j \leq n {{< /katex >}}, where \\( C < 1 \\) is the constant {{< katex >}} \max_{1 \leq k \leq n} |\lambda_{k+1}| / |\lambda_k| {{< /katex >}}. As in the theorems of Lecture 27, the \\( \pm \\) sign means that at each step \\( k \\), one or the other choice of sign is to be taken, and then the indicated bound holds.

> **Proof**
>
> Extend {{< katex >}} \hat{Q} {{< /katex >}} to a full \\( m \times m \\) orthogonal matrix \\( Q \\) of eigenvectors of \\( A \\), and let \\( \Lambda \\) be the corresponding diagonal matrix of eigenvalues, so {{< katex >}} A = Q \Lambda Q^T {{< /katex >}}. Just as {{< katex >}} \hat{Q} {{< /katex >}} is the leading \\( m \times n \\) section of \\( Q \\), let {{< katex >}} \hat{\Lambda} {{< /katex >}} (still diagonal) be the leading \\( n \times n \\) section of \\( \Lambda \\). Then
>
> {{< katex display >}} V^{(k)} = A^k V^{(0)} = Q \Lambda^k Q^T V^{(0)} = \hat{Q} \hat{\Lambda}^k \hat{Q}^T V^{(0)} + O(|\lambda_{n+1}|^k) {{< /katex >}}
>
> as \\( k \to \infty \\). If (28.5) holds, then in particular {{< katex >}} \hat{Q}^T V^{(0)} {{< /katex >}} is nonsingular, so we may multiply the {{< katex >}} O(|\lambda_{n+1}|^k) {{< /katex >}} term on the right by {{< katex >}} (\hat{Q}^T V^{(0)})^{-1} \hat{Q}^T V^{(0)} {{< /katex >}} and factor:
>
> {{< katex display >}} V^{(k)} = \left( \hat{Q} \hat{\Lambda}^k + O(|\lambda_{n+1}|^k) \right) \hat{Q}^T V^{(0)} . {{< /katex >}}
>
> Since {{< katex >}} \hat{Q}^T V^{(0)} {{< /katex >}} is nonsingular, the column space of this matrix is the same as the column space of
>
> {{< katex display >}} \hat{Q} \hat{\Lambda}^k + O(|\lambda_{n+1}|^k) . {{< /katex >}}
>
> From the form of {{< katex >}} \hat{Q} \hat{\Lambda}^k {{< /katex >}} and assumption (28.4), this column space converges linearly to that of {{< katex >}} \hat{Q} {{< /katex >}}. (This can be quantified, for example with angles between subspaces; the details are omitted.)
>
> We assumed more than nonsingularity of {{< katex >}} \hat{Q}^T V^{(0)} {{< /katex >}}: all its leading principal submatrices are nonsingular too. So the same argument applies to leading subsets of the columns of {{< katex >}} V^{(k)} {{< /katex >}} and {{< katex >}} \hat{Q} {{< /katex >}}: the first column, the first two columns, the first three, and so on. In each case the space spanned by those columns of {{< katex >}} V^{(k)} {{< /katex >}} converges linearly to the space spanned by the corresponding columns of {{< katex >}} \hat{Q} {{< /katex >}}. Convergence of all these nested column spaces, together with the definition of the QR factorization (28.3), gives (28.6).

The role of the leading-principal-submatrix condition is worth isolating: QR factorization produces nested orthonormal bases, so column \\( j \\) of {{< katex >}} \hat{Q}^{(k)} {{< /katex >}} is determined by the spans of the first \\( j - 1 \\) and first \\( j \\) columns of {{< katex >}} V^{(k)} {{< /katex >}}. Convergence of each nested span is what pins down each individual column.

## Simultaneous Iteration

As \\( k \to \infty \\), the vectors {{< katex >}} v_1^{(k)}, \ldots, v_n^{(k)} {{< /katex >}} in (28.1)-(28.3) all converge to multiples of the same dominant eigenvector {{< katex >}} q_1 {{< /katex >}}. The space they span converges to something useful, but the vectors themselves form a highly ill-conditioned basis for it. In floating point arithmetic the information we want would quickly be lost to rounding errors.

The fix is to orthonormalize at every step instead of once at the end. We do not build {{< katex >}} V^{(k)} {{< /katex >}} at all, but a different sequence of matrices {{< katex >}} Z^{(k)} {{< /katex >}} with the same column spaces.

```pseudocode
\begin{algorithm}
\caption{Algorithm 28.3: Simultaneous Iteration}
\begin{algorithmic}
\State Pick $\hat{Q}^{(0)} \in \mathbb{R}^{m \times n}$ with orthonormal columns.
\For{$k = 1, 2, \ldots$}
    \State $Z = A \hat{Q}^{(k-1)}$
    \State $\hat{Q}^{(k)} \hat{R}^{(k)} = Z$ \Comment{reduced QR factorization of $Z$}
\EndFor
\end{algorithmic}
\end{algorithm}
```

The column spaces of {{< katex >}} \hat{Q}^{(k)} {{< /katex >}} and {{< katex >}} Z^{(k)} {{< /katex >}} are the same, both equal to the column space of {{< katex >}} A^k \hat{Q}^{(0)} {{< /katex >}}. Mathematically, then, the new formulation converges under the same conditions as the old one.

> **Theorem 28.2**
>
> Algorithm 28.3 generates the same matrices {{< katex >}} \hat{Q}^{(k)} {{< /katex >}} as the iteration (28.1)-(28.3) considered in Theorem 28.1 (assuming that the initial matrices {{< katex >}} \hat{Q}^{(0)} {{< /katex >}} are the same), and under the same assumptions (28.4) and (28.5), it converges as described in that theorem.

## Simultaneous Iteration ⟺ QR Algorithm

The QR algorithm is equivalent to simultaneous iteration applied to a full set of \\( n = m \\) initial vectors, namely the identity, {{< katex >}} \hat{Q}^{(0)} = I {{< /katex >}}. The matrices are now square, so the QR factorizations are full and we drop the hats. We write {{< katex >}} R^{(k)} {{< /katex >}} for {{< katex >}} \hat{R}^{(k)} {{< /katex >}}, but {{< katex >}} \underline{Q}^{(k)} {{< /katex >}} (underlined) for {{< katex >}} \hat{Q}^{(k)} {{< /katex >}}, to distinguish the \\( Q \\) matrices of simultaneous iteration from those of the QR algorithm.

Simultaneous iteration with {{< katex >}} \underline{Q}^{(0)} = I {{< /katex >}} is defined by three formulas; we add a fourth as the *definition* of an \\( m \times m \\) matrix {{< katex >}} A^{(k)} {{< /katex >}}.

*Simultaneous Iteration:*

{{< katex display >}}
\underline{Q}^{(0)} = I, \tag{28.7}
{{< /katex >}}

{{< katex display >}}
Z = A \underline{Q}^{(k-1)}, \tag{28.8}
{{< /katex >}}

{{< katex display >}}
Z = \underline{Q}^{(k)} R^{(k)}, \tag{28.9}
{{< /katex >}}

{{< katex display >}}
A^{(k)} = (\underline{Q}^{(k)})^T A \underline{Q}^{(k)} . \tag{28.10}
{{< /katex >}}

The pure QR algorithm is likewise defined by three formulas; we add a fourth as the *definition* of an \\( m \times m \\) matrix {{< katex >}} \underline{Q}^{(k)} {{< /katex >}}.

*Unshifted QR Algorithm:*

{{< katex display >}}
A^{(0)} = A, \tag{28.11}
{{< /katex >}}

{{< katex display >}}
A^{(k-1)} = Q^{(k)} R^{(k)}, \tag{28.12}
{{< /katex >}}

{{< katex display >}}
A^{(k)} = R^{(k)} Q^{(k)}, \tag{28.13}
{{< /katex >}}

{{< katex display >}}
\underline{Q}^{(k)} = Q^{(1)} Q^{(2)} \cdots Q^{(k)} . \tag{28.14}
{{< /katex >}}

For both algorithms we define one more \\( m \times m \\) matrix,

{{< katex display >}}
\underline{R}^{(k)} = R^{(k)} R^{(k-1)} \cdots R^{(1)} . \tag{28.15}
{{< /katex >}}

> **Theorem 28.3**
>
> The processes (28.7)-(28.10) and (28.11)-(28.14) generate identical sequences of matrices {{< katex >}} \underline{R}^{(k)} {{< /katex >}}, {{< katex >}} \underline{Q}^{(k)} {{< /katex >}}, and {{< katex >}} A^{(k)} {{< /katex >}}, namely, those defined by the QR factorization of the \\( k \\)th power of \\( A \\),
>
> {{< katex display >}} A^k = \underline{Q}^{(k)} \underline{R}^{(k)}, \tag{28.16} {{< /katex >}}
>
> together with the projection
>
> {{< katex display >}} A^{(k)} = (\underline{Q}^{(k)})^T A \underline{Q}^{(k)} . \tag{28.17} {{< /katex >}}

> **Proof**
>
> Induction on \\( k \\). For \\( k = 0 \\), both sets of equations (28.7)-(28.15) give {{< katex >}} A^0 = \underline{Q}^{(0)} = \underline{R}^{(0)} = I {{< /katex >}} and {{< katex >}} A^{(0)} = A {{< /katex >}}, so (28.16) and (28.17) hold trivially.
>
> *Simultaneous iteration,* \\( k \geq 1 \\). Formula (28.17) is the definition (28.10), so only (28.16) needs checking:
>
> {{< katex display >}} A^k = A \underline{Q}^{(k-1)} \underline{R}^{(k-1)} = \underline{Q}^{(k)} R^{(k)} \underline{R}^{(k-1)} = \underline{Q}^{(k)} \underline{R}^{(k)} . {{< /katex >}}
>
> The first equality is the inductive hypothesis on (28.16), the second uses (28.8) and (28.9), and the third uses (28.15).
>
> *QR algorithm,* \\( k \geq 1 \\). We verify (28.16) by
>
> {{< katex display >}} A^k = A \underline{Q}^{(k-1)} \underline{R}^{(k-1)} = \underline{Q}^{(k-1)} A^{(k-1)} \underline{R}^{(k-1)} = \underline{Q}^{(k)} \underline{R}^{(k)} . {{< /katex >}}
>
> The first equality is the inductive hypothesis on (28.16), the second is the inductive hypothesis on (28.17), and the third follows from (28.12) together with (28.14) and (28.15). Finally we verify (28.17) by
>
> {{< katex display >}} A^{(k)} = (Q^{(k)})^T A^{(k-1)} Q^{(k)} = (\underline{Q}^{(k)})^T A \underline{Q}^{(k)} . {{< /katex >}}
>
> The first equality follows from (28.12) and (28.13), and the second from the inductive hypothesis on (28.17).

Since the two processes produce matrices satisfying the same characterization (the QR factorization of {{< katex >}} A^k {{< /katex >}}, plus the projection), they produce the same matrices.

## Convergence of the QR Algorithm

Equations (28.16) and (28.17) are the key to the unshifted QR algorithm; everything important follows from them.

**Qualitatively.** Equation (28.16) explains why the QR algorithm finds eigenvectors: it constructs orthonormal bases for the successive powers {{< katex >}} A^k {{< /katex >}}. Equation (28.17) explains why it finds eigenvalues:

- The diagonal elements of {{< katex >}} A^{(k)} {{< /katex >}} are Rayleigh quotients of \\( A \\) corresponding to the columns of {{< katex >}} \underline{Q}^{(k)} {{< /katex >}}. As those columns converge to eigenvectors, the Rayleigh quotients converge to the corresponding eigenvalues, and twice as fast, by (27.3).
- The off-diagonal elements of {{< katex >}} A^{(k)} {{< /katex >}} are generalized Rayleigh quotients, with approximations to *distinct* eigenvectors of \\( A \\) on the left and the right. These approximations become orthogonal as they converge to distinct eigenvectors, so the off-diagonal elements must converge to zero.

**Quantitatively.** We get the following consequence of Theorem 28.2.

> **Theorem 28.4**
>
> Let the pure QR algorithm (Algorithm 28.1) be applied to a real symmetric matrix \\( A \\) whose eigenvalues satisfy {{< katex >}} |\lambda_1| > |\lambda_2| > \cdots > |\lambda_m| {{< /katex >}} and whose corresponding eigenvector matrix \\( Q \\) has all nonsingular leading principal submatrices. Then as \\( k \to \infty \\), {{< katex >}} A^{(k)} {{< /katex >}} converges linearly with constant {{< katex >}} \max_j |\lambda_{j+1}| / |\lambda_j| {{< /katex >}} to {{< katex >}} \operatorname{diag}(\lambda_1, \ldots, \lambda_m) {{< /katex >}}, and {{< katex >}} \underline{Q}^{(k)} {{< /katex >}} (with the signs of its columns adjusted as necessary) converges at the same rate to \\( Q \\).

The hypotheses are just (28.4) and (28.5) specialized to \\( n = m \\) and {{< katex >}} V^{(0)} = I {{< /katex >}}, where {{< katex >}} \hat{Q}^T V^{(0)} = Q^T {{< /katex >}}. The convergence is only linear, with a rate set by the worst ratio of adjacent eigenvalues, which is why shifts (Lecture 29) are needed in practice.
