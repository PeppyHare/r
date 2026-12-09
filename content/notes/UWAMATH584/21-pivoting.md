---
title: "Pivoting"
weight: 210
---

# Pivoting

Pure Gaussian elimination is unstable (Lecture 20). The instability can be controlled by permuting the order of the rows of the matrix as we go, an operation called **pivoting**. Pivoting has been a standard part of Gaussian elimination computations since the 1950s.

## Pivots

At step \\( k \\) of Gaussian elimination, multiples of row \\( k \\) are subtracted from rows {{< katex >}} k+1, \dots, m {{< /katex >}} of the working matrix \\( X \\) to introduce zeros in entry \\( k \\) of those rows. Row \\( k \\), column \\( k \\), and especially the entry {{< katex >}} x_{kk} {{< /katex >}} play special roles. We call {{< katex >}} x_{kk} {{< /katex >}} the **pivot**. From every entry of the submatrix {{< katex >}} X_{k+1:m,k:m} {{< /katex >}} we subtract the product of a number in row \\( k \\) and a number in column \\( k \\), divided by {{< katex >}} x_{kk} {{< /katex >}}:

{{< katex display >}}
\begin{bmatrix} \times & \times & \times & \times & \times \\ & x_{kk} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\ & \times & \times & \times & \times \\ & \times & \times & \times & \times \\ & \times & \times & \times & \times \end{bmatrix}
\longrightarrow
\begin{bmatrix} \times & \times & \times & \times & \times \\ & x_{kk} & \times & \times & \times \\ & \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\ & \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\ & \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \end{bmatrix}.
{{< /katex >}}

Nothing forces us to use the \\( k \\)th row and column. We could just as well introduce zeros in column \\( k \\) by adding multiples of some other row \\( i \\), with \\( k < i \le m \\), to the other rows among {{< katex >}} k, \dots, m {{< /katex >}}. Then {{< katex >}} x_{ik} {{< /katex >}} is the pivot. With \\( k = 2 \\) and \\( i = 4 \\):

{{< katex display >}}
\begin{bmatrix} \times & \times & \times & \times & \times \\ & \times & \times & \times & \times \\ & \times & \times & \times & \times \\ & x_{ik} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\ & \times & \times & \times & \times \end{bmatrix}
\longrightarrow
\begin{bmatrix} \times & \times & \times & \times & \times \\ & \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\ & \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\ & x_{ik} & \times & \times & \times \\ & \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \end{bmatrix}.
{{< /katex >}}

We could also introduce the zeros in some column \\( j \\) other than column \\( k \\). With \\( k = 2 \\), \\( i = 4 \\), \\( j = 3 \\):

{{< katex display >}}
\begin{bmatrix} \times & \times & \times & \times & \times \\ & \times & \times & \times & \times \\ & \times & \times & \times & \times \\ & \boldsymbol{\times} & x_{ij} & \boldsymbol{\times} & \boldsymbol{\times} \\ & \times & \times & \times & \times \end{bmatrix}
\longrightarrow
\begin{bmatrix} \times & \times & \times & \times & \times \\ & \boldsymbol{\times} & \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} \\ & \boldsymbol{\times} & \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} \\ & \times & x_{ij} & \times & \times \\ & \boldsymbol{\times} & \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} \end{bmatrix}.
{{< /katex >}}

So any entry of {{< katex >}} X_{k:m,k:m} {{< /katex >}} can serve as the pivot, as long as it is nonzero. Since {{< katex >}} x_{kk} = 0 {{< /katex >}} can happen, some freedom in choosing the pivot is sometimes necessary even in exact arithmetic. For numerical stability we want to pivot even when {{< katex >}} x_{kk} {{< /katex >}} is nonzero, if a larger element is available. The common practice is to pick as pivot the largest number among some set of candidate entries.

If zeros are introduced in arbitrary patterns, the structure of the elimination quickly becomes confusing. To keep the triangular structure of Lecture 20, we do not think of the pivot {{< katex >}} x_{ij} {{< /katex >}} as staying where it is. Instead, at step \\( k \\) we imagine the rows and columns of the working matrix being permuted so that {{< katex >}} x_{ij} {{< /katex >}} moves into the \\( (k,k) \\) position. Then the elimination puts zeros in entries {{< katex >}} k+1, \dots, m {{< /katex >}} of column \\( k \\), exactly as without pivoting. This interchange of rows, and perhaps columns, is what is usually meant by *pivoting*.

Conceptually the interchange is indispensable. Whether to interchange physically in computer memory is a separate question. Some implementations really swap the data at each pivot step. Others get the same effect by indirect addressing with permuted index vectors. Which is better depends on the machine and many other factors.

## Partial Pivoting

If every entry of {{< katex >}} X_{k:m,k:m} {{< /katex >}} is a pivot candidate at step \\( k \\), we must examine {{< katex >}} O((m-k)^2) {{< /katex >}} entries to find the largest. Over \\( m \\) steps the pivot search costs \\( O(m^3) \\) operations, which adds significantly to the cost of Gaussian elimination, quite apart from the difficulty of communicating globally across all the entries of the matrix in an unpredictable pattern. This expensive strategy is **complete pivoting**.

In practice, equally good pivots are found by looking at far fewer entries. The standard method is **partial pivoting**, in which only rows are interchanged. The pivot at step \\( k \\) is the largest of the \\( m - k + 1 \\) entries on or below the diagonal in column \\( k \\). Selecting it costs \\( O(m-k) \\) operations per step, hence \\( O(m^2) \\) overall. No columns are permuted: to bring the pivot to the \\( (k,k) \\) position we swap row \\( k \\) with the row containing the pivot. One step thus consists of pivot selection, row interchange, and elimination:

{{< katex display >}}
\underset{\text{Pivot selection}}{\begin{bmatrix} \times & \times & \times & \times & \times \\ & \times & \times & \times & \times \\ & \times & \times & \times & \times \\ & x_{ik} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\ & \times & \times & \times & \times \end{bmatrix}}
\xrightarrow{\;P_1\;}
\underset{\text{Row interchange}}{\begin{bmatrix} \times & \times & \times & \times & \times \\ & x_{ik} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\ & \times & \times & \times & \times \\ & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\ & \times & \times & \times & \times \end{bmatrix}}
\xrightarrow{\;L_1\;}
\underset{\text{Elimination}}{\begin{bmatrix} \times & \times & \times & \times & \times \\ & x_{ik} & \times & \times & \times \\ & \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\ & \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\ & \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \end{bmatrix}}.
{{< /katex >}}

As a matrix product: an elimination step is a left-multiplication by an elementary lower-triangular matrix {{< katex >}} L_k {{< /katex >}}, and with partial pivoting each one is preceded by a left-multiplication by a permutation matrix {{< katex >}} P_k {{< /katex >}}. (A *permutation matrix* has a single 1 in each row and column and zeros elsewhere; it is the identity with its rows or columns permuted.) After \\( m - 1 \\) steps \\( A \\) becomes upper-triangular:

{{< katex display >}}
L_{m-1} P_{m-1} \cdots L_2 P_2 L_1 P_1 A = U. \tag{21.1}
{{< /katex >}}

## Example

Return to the matrix (20.3) of Lecture 20,

{{< katex display >}}
A = \begin{bmatrix} 2 & 1 & 1 & 0 \\ 4 & 3 & 3 & 1 \\ 8 & 7 & 9 & 5 \\ 6 & 7 & 9 & 8 \end{bmatrix}. \tag{21.2}
{{< /katex >}}

The largest entry of column 1 is the 8 in row 3, so we first interchange rows 1 and 3 (left-multiplication by {{< katex >}} P_1 {{< /katex >}}):

{{< katex display >}}
\begin{bmatrix} & & 1 & \\ & 1 & & \\ 1 & & & \\ & & & 1 \end{bmatrix}
\begin{bmatrix} 2 & 1 & 1 & 0 \\ 4 & 3 & 3 & 1 \\ 8 & 7 & 9 & 5 \\ 6 & 7 & 9 & 8 \end{bmatrix}
= \begin{bmatrix} 8 & 7 & 9 & 5 \\ 4 & 3 & 3 & 1 \\ 2 & 1 & 1 & 0 \\ 6 & 7 & 9 & 8 \end{bmatrix}.
{{< /katex >}}

First elimination step (left-multiplication by {{< katex >}} L_1 {{< /katex >}}):

{{< katex display >}}
\begin{bmatrix} 1 & & & \\ -\frac{1}{2} & 1 & & \\ -\frac{1}{4} & & 1 & \\ -\frac{3}{4} & & & 1 \end{bmatrix}
\begin{bmatrix} 8 & 7 & 9 & 5 \\ 4 & 3 & 3 & 1 \\ 2 & 1 & 1 & 0 \\ 6 & 7 & 9 & 8 \end{bmatrix}
= \begin{bmatrix} 8 & 7 & 9 & 5 \\ & -\frac{1}{2} & -\frac{3}{2} & -\frac{3}{2} \\ & -\frac{3}{4} & -\frac{5}{4} & -\frac{5}{4} \\ & \frac{7}{4} & \frac{9}{4} & \frac{17}{4} \end{bmatrix}.
{{< /katex >}}

The largest candidate in column 2 is {{< katex >}} \tfrac{7}{4} {{< /katex >}} in row 4, so we interchange rows 2 and 4 (multiplication by {{< katex >}} P_2 {{< /katex >}}):

{{< katex display >}}
\begin{bmatrix} 1 & & & \\ & & & 1 \\ & & 1 & \\ & 1 & & \end{bmatrix}
\begin{bmatrix} 8 & 7 & 9 & 5 \\ & -\frac{1}{2} & -\frac{3}{2} & -\frac{3}{2} \\ & -\frac{3}{4} & -\frac{5}{4} & -\frac{5}{4} \\ & \frac{7}{4} & \frac{9}{4} & \frac{17}{4} \end{bmatrix}
= \begin{bmatrix} 8 & 7 & 9 & 5 \\ & \frac{7}{4} & \frac{9}{4} & \frac{17}{4} \\ & -\frac{3}{4} & -\frac{5}{4} & -\frac{5}{4} \\ & -\frac{1}{2} & -\frac{3}{2} & -\frac{3}{2} \end{bmatrix}.
{{< /katex >}}

Second elimination step (multiplication by {{< katex >}} L_2 {{< /katex >}}):

{{< katex display >}}
\begin{bmatrix} 1 & & & \\ & 1 & & \\ & \frac{3}{7} & 1 & \\ & \frac{2}{7} & & 1 \end{bmatrix}
\begin{bmatrix} 8 & 7 & 9 & 5 \\ & \frac{7}{4} & \frac{9}{4} & \frac{17}{4} \\ & -\frac{3}{4} & -\frac{5}{4} & -\frac{5}{4} \\ & -\frac{1}{2} & -\frac{3}{2} & -\frac{3}{2} \end{bmatrix}
= \begin{bmatrix} 8 & 7 & 9 & 5 \\ & \frac{7}{4} & \frac{9}{4} & \frac{17}{4} \\ & & -\frac{2}{7} & \frac{4}{7} \\ & & -\frac{6}{7} & -\frac{2}{7} \end{bmatrix}.
{{< /katex >}}

Now {{< katex >}} -\tfrac{6}{7} {{< /katex >}} is larger in magnitude than {{< katex >}} -\tfrac{2}{7} {{< /katex >}}, so rows 3 and 4 are interchanged (multiplication by {{< katex >}} P_3 {{< /katex >}}):

{{< katex display >}}
\begin{bmatrix} 1 & & & \\ & 1 & & \\ & & & 1 \\ & & 1 & \end{bmatrix}
\begin{bmatrix} 8 & 7 & 9 & 5 \\ & \frac{7}{4} & \frac{9}{4} & \frac{17}{4} \\ & & -\frac{2}{7} & \frac{4}{7} \\ & & -\frac{6}{7} & -\frac{2}{7} \end{bmatrix}
= \begin{bmatrix} 8 & 7 & 9 & 5 \\ & \frac{7}{4} & \frac{9}{4} & \frac{17}{4} \\ & & -\frac{6}{7} & -\frac{2}{7} \\ & & -\frac{2}{7} & \frac{4}{7} \end{bmatrix}.
{{< /katex >}}

Final elimination step (multiplication by {{< katex >}} L_3 {{< /katex >}}):

{{< katex display >}}
\begin{bmatrix} 1 & & & \\ & 1 & & \\ & & 1 & \\ & & -\frac{1}{3} & 1 \end{bmatrix}
\begin{bmatrix} 8 & 7 & 9 & 5 \\ & \frac{7}{4} & \frac{9}{4} & \frac{17}{4} \\ & & -\frac{6}{7} & -\frac{2}{7} \\ & & -\frac{2}{7} & \frac{4}{7} \end{bmatrix}
= \begin{bmatrix} 8 & 7 & 9 & 5 \\ & \frac{7}{4} & \frac{9}{4} & \frac{17}{4} \\ & & -\frac{6}{7} & -\frac{2}{7} \\ & & & \frac{2}{3} \end{bmatrix}.
{{< /katex >}}

## \\( PA = LU \\) Factorization and a Third Stroke of Luck

We have not quite computed an LU factorization of \\( A \\). What we have is an LU factorization of \\( PA \\), where \\( P \\) is a permutation matrix:

{{< katex display >}}
\underset{\displaystyle P}{\begin{bmatrix} & & 1 & \\ & & & 1 \\ & 1 & & \\ 1 & & & \end{bmatrix}}
\underset{\displaystyle A}{\begin{bmatrix} 2 & 1 & 1 & 0 \\ 4 & 3 & 3 & 1 \\ 8 & 7 & 9 & 5 \\ 6 & 7 & 9 & 8 \end{bmatrix}}
=
\underset{\displaystyle L}{\begin{bmatrix} 1 & & & \\ \frac{3}{4} & 1 & & \\ \frac{1}{2} & -\frac{2}{7} & 1 & \\ \frac{1}{4} & -\frac{3}{7} & \frac{1}{3} & 1 \end{bmatrix}}
\underset{\displaystyle U}{\begin{bmatrix} 8 & 7 & 9 & 5 \\ & \frac{7}{4} & \frac{9}{4} & \frac{17}{4} \\ & & -\frac{6}{7} & -\frac{2}{7} \\ & & & \frac{2}{3} \end{bmatrix}}. \tag{21.3}
{{< /katex >}}

Compare this with (20.5). That (20.5) has integers and (21.3) has fractions is just an artifact of how \\( A \\) was chosen. The difference that matters is that in (21.3) all subdiagonal entries of \\( L \\) are {{< katex >}} \le 1 {{< /katex >}} in magnitude. This follows from the property {{< katex >}} \lvert x_{kk} \rvert = \max_j \lvert x_{jk} \rvert {{< /katex >}} in (20.6) that pivoting enforces.

Where does (21.3) come from? The elimination took the form

{{< katex display >}}
L_3 P_3 L_2 P_2 L_1 P_1 A = U,
{{< /katex >}}

which does not look lower-triangular times permutation at all. A third stroke of luck rescues us. The six elementary operations can be reordered as

{{< katex display >}}
L_3 P_3 L_2 P_2 L_1 P_1 = L_3' L_2' L_1' P_3 P_2 P_1, \tag{21.4}
{{< /katex >}}

where {{< katex >}} L_k' {{< /katex >}} is equal to {{< katex >}} L_k {{< /katex >}} but with the subdiagonal entries permuted. Precisely, define

{{< katex display >}}
L_3' = L_3, \qquad L_2' = P_3 L_2 P_3^{-1}, \qquad L_1' = P_3 P_2 L_1 P_2^{-1} P_3^{-1}.
{{< /katex >}}

Each definition applies to {{< katex >}} L_k {{< /katex >}} only permutations {{< katex >}} P_j {{< /katex >}} with \\( j > k \\). Such a permutation only touches rows and columns with index greater than \\( k \\), so conjugating by it leaves the unit diagonal intact and just reorders the subdiagonal entries of column \\( k \\). Hence {{< katex >}} L_k' {{< /katex >}} has the same structure as {{< katex >}} L_k {{< /katex >}}. Multiplying out, the inserted permutations cancel in pairs:

{{< katex display >}}
L_3' L_2' L_1' P_3 P_2 P_1 = L_3 (P_3 L_2 P_3^{-1})(P_3 P_2 L_1 P_2^{-1} P_3^{-1}) P_3 P_2 P_1 = L_3 P_3 L_2 P_2 L_1 P_1,
{{< /katex >}}

as claimed in (21.4).

In general, for an \\( m \times m \\) matrix, the factorization (21.1) produced by Gaussian elimination with partial pivoting can be written

{{< katex display >}}
(L_{m-1}' \cdots L_2' L_1')(P_{m-1} \cdots P_2 P_1) A = U, \tag{21.5}
{{< /katex >}}

where

{{< katex display >}}
L_k' = P_{m-1} \cdots P_{k+1} L_k P_{k+1}^{-1} \cdots P_{m-1}^{-1}. \tag{21.6}
{{< /katex >}}

The product of the matrices {{< katex >}} L_k' {{< /katex >}} is unit lower-triangular and is inverted by negating its subdiagonal entries, just as in Gaussian elimination without pivoting. Writing {{< katex >}} L = (L_{m-1}' \cdots L_2' L_1')^{-1} {{< /katex >}} and {{< katex >}} P = P_{m-1} \cdots P_2 P_1 {{< /katex >}}, we have

{{< katex display >}}
PA = LU. \tag{21.7}
{{< /katex >}}

Any square matrix \\( A \\), singular or nonsingular, has a factorization (21.7), where \\( P \\) is a permutation matrix, \\( L \\) is unit lower-triangular with lower-triangular entries {{< katex >}} \le 1 {{< /katex >}} in magnitude, and \\( U \\) is upper-triangular. Partial pivoting is so universal that (21.7) is usually just called an *LU factorization* of \\( A \\).

Formula (21.7) has a simple interpretation. Gaussian elimination with partial pivoting is equivalent to:

1. Permute the rows of \\( A \\) according to \\( P \\).
2. Apply Gaussian elimination without pivoting to \\( PA \\).

Of course it is not carried out this way, because \\( P \\) is not known ahead of time.

```pseudocode
\begin{algorithm}
\caption{Algorithm 21.1: Gaussian Elimination with Partial Pivoting}
\begin{algorithmic}
\State $U = A$, $L = I$, $P = I$
\For{$k = 1$ \To $m-1$}
    \State Select $i \ge k$ to maximize $|u_{ik}|$
    \State $u_{k,k:m} \leftrightarrow u_{i,k:m}$ \Comment{interchange two rows}
    \State $\ell_{k,1:k-1} \leftrightarrow \ell_{i,1:k-1}$
    \State $p_{k,:} \leftrightarrow p_{i,:}$
    \For{$j = k+1$ \To $m$}
        \State $\ell_{jk} = u_{jk} / u_{kk}$
        \State $u_{j,k:m} = u_{j,k:m} - \ell_{jk} u_{k,k:m}$
    \EndFor
\EndFor
\end{algorithmic}
\end{algorithm}
```

The swap of the already-computed part of rows \\( k \\) and \\( i \\) of \\( L \\) is exactly the permutation of subdiagonal entries that turns {{< katex >}} L_k {{< /katex >}} into {{< katex >}} L_k' {{< /katex >}}.

To leading order this algorithm needs the same number of flops (20.8) as Gaussian elimination without pivoting, namely {{< katex >}} \tfrac{2}{3} m^3 {{< /katex >}}. As with Algorithm 20.1, memory can be saved by overwriting \\( U \\) and \\( L \\) into the array that holds \\( A \\).

In practice \\( P \\) is not stored as a matrix. Either the rows are swapped at each step, or the same effect is obtained with a permutation vector, as discussed above.

## Complete Pivoting

In complete pivoting the pivot selection takes a significant amount of time. It is rarely done in practice, because the improvement in stability is marginal. Still, the algebra is worth recording.

In matrix form, each elimination step is now preceded by a row permutation {{< katex >}} P_k {{< /katex >}} applied on the left and a column permutation {{< katex >}} Q_k {{< /katex >}} applied on the right:

{{< katex display >}}
L_{m-1} P_{m-1} \cdots L_2 P_2 L_1 P_1 \, A \, Q_1 Q_2 \cdots Q_{m-1} = U. \tag{21.8}
{{< /katex >}}

Again this is not quite an LU factorization of \\( A \\), but it is close. Define {{< katex >}} L_k' {{< /katex >}} as in (21.6); the column permutations are not involved. Then

{{< katex display >}}
(L_{m-1}' \cdots L_2' L_1')(P_{m-1} \cdots P_2 P_1) \, A \, (Q_1 Q_2 \cdots Q_{m-1}) = U. \tag{21.9}
{{< /katex >}}

Setting {{< katex >}} L = (L_{m-1}' \cdots L_2' L_1')^{-1} {{< /katex >}}, {{< katex >}} P = P_{m-1} \cdots P_2 P_1 {{< /katex >}}, and {{< katex >}} Q = Q_1 Q_2 \cdots Q_{m-1} {{< /katex >}}, we obtain

{{< katex display >}}
PAQ = LU. \tag{21.10}
{{< /katex >}}
