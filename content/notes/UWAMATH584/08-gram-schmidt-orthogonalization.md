---
title: "Gram-Schmidt Orthogonalization"
weight: 80
---

# Gram-Schmidt Orthogonalization

The Gram-Schmidt iteration is the basis of one of the two principal numerical algorithms for computing QR factorizations. It is a process of "triangular orthogonalization": it makes the columns of a matrix orthonormal through a sequence of operations that can be read as multiplication on the right by upper-triangular matrices.

## Gram-Schmidt Projections

We start by describing the classical Gram-Schmidt iteration of Lecture 7 again, this time with orthogonal projectors.

Let {{< katex >}} A \in \mathbb{C}^{m \times n} {{< /katex >}}, {{< katex >}} m \ge n {{< /katex >}}, be a matrix of full rank with columns {{< katex >}} \{a_j\} {{< /katex >}}. Previously the iteration was given by (7.6)-(7.8). Consider instead the formulas

{{< katex display >}}
q_1 = \frac{P_1 a_1}{\| P_1 a_1 \|}, \quad q_2 = \frac{P_2 a_2}{\| P_2 a_2 \|}, \quad \ldots, \quad q_n = \frac{P_n a_n}{\| P_n a_n \|}. \tag{8.1}
{{< /katex >}}

Each {{< katex >}} P_j {{< /katex >}} is an orthogonal projector: the \\( m \times m \\) matrix of rank \\( m - (j - 1) \\) that projects {{< katex >}} \mathbb{C}^m {{< /katex >}} orthogonally onto the space orthogonal to {{< katex >}} \langle q_1, \ldots, q_{j-1} \rangle {{< /katex >}}. For \\( j = 1 \\) this reduces to the identity, {{< katex >}} P_1 = I {{< /katex >}}.

The {{< katex >}} q_j {{< /katex >}} defined by (8.1) is orthogonal to {{< katex >}} q_1, \ldots, q_{j-1} {{< /katex >}}, lies in {{< katex >}} \langle a_1, \ldots, a_j \rangle {{< /katex >}}, and has norm 1. So (8.1) is equivalent to (7.6)-(7.8), and hence to Algorithm 7.1.

The projector {{< katex >}} P_j {{< /katex >}} can be written down explicitly. Let {{< katex >}} \hat{Q}_{j-1} {{< /katex >}} be the \\( m \times (j - 1) \\) matrix containing the first \\( j - 1 \\) columns of {{< katex >}} \hat{Q} {{< /katex >}},

{{< katex display >}}
\hat{Q}_{j-1} = \left[ \begin{array}{c|c|c|c} & & & \\ q_1 & q_2 & \cdots & q_{j-1} \\ & & & \end{array} \right]. \tag{8.2}
{{< /katex >}}

Then

{{< katex display >}}
P_j = I - \hat{Q}_{j-1} \hat{Q}_{j-1}^*. \tag{8.3}
{{< /katex >}}

This is exactly the operator applied to {{< katex >}} a_j {{< /katex >}} in (7.5): the complement of the projector (6.6) onto the span of the previous \\( q \\)'s.

## Modified Gram-Schmidt Algorithm

In practice the Gram-Schmidt formulas are not applied as in Algorithm 7.1 and (8.1), because that sequence of calculations is numerically unstable. A simple modification improves things. (Numerical stability gets its first look in Lecture 9 and a systematic treatment starting in Lecture 14. For now: a stable algorithm is one that is not too sensitive to the effects of rounding errors on a computer.)

For each \\( j \\), Algorithm 7.1 computes a single orthogonal projection of rank \\( m - (j - 1) \\),

{{< katex display >}}
v_j = P_j a_j. \tag{8.4}
{{< /katex >}}

The modified Gram-Schmidt algorithm computes the same result by a sequence of \\( j - 1 \\) projections of rank \\( m - 1 \\). Recall from (6.9) that {{< katex >}} P_{\perp q} {{< /katex >}} is the rank \\( m - 1 \\) orthogonal projector onto the space orthogonal to a nonzero vector {{< katex >}} q \in \mathbb{C}^m {{< /katex >}}. From the definition of {{< katex >}} P_j {{< /katex >}},

{{< katex display >}}
P_j = P_{\perp q_{j-1}} \cdots P_{\perp q_2} P_{\perp q_1}, \tag{8.5}
{{< /katex >}}

again with {{< katex >}} P_1 = I {{< /katex >}}. So (8.4) is equivalent to

{{< katex display >}}
v_j = P_{\perp q_{j-1}} \cdots P_{\perp q_2} P_{\perp q_1} a_j. \tag{8.6}
{{< /katex >}}

Modified Gram-Schmidt is based on (8.6) in place of (8.4).

Mathematically (8.6) and (8.4) are the same. The sequences of arithmetic operations they imply are different. The modified algorithm computes {{< katex >}} v_j {{< /katex >}} by evaluating, in order,

{{< katex display >}}
\begin{aligned}
v_j^{(1)} &= a_j, \\
v_j^{(2)} &= P_{\perp q_1} v_j^{(1)} &&= v_j^{(1)} - q_1 q_1^* v_j^{(1)}, \\
v_j^{(3)} &= P_{\perp q_2} v_j^{(2)} &&= v_j^{(2)} - q_2 q_2^* v_j^{(2)}, \\
&\;\;\vdots &&\;\;\vdots \\
v_j = v_j^{(j)} &= P_{\perp q_{j-1}} v_j^{(j-1)} &&= v_j^{(j-1)} - q_{j-1} q_{j-1}^* v_j^{(j-1)}.
\end{aligned} \tag{8.7}
{{< /katex >}}

The key difference from the classical version: each inner product is taken against the *current, partially orthogonalized* vector {{< katex >}} v_j^{(i)} {{< /katex >}}, not against the original {{< katex >}} a_j {{< /katex >}}. In finite precision arithmetic, (8.7) introduces smaller errors than (8.4).

In an implementation, the projector {{< katex >}} P_{\perp q_i} {{< /katex >}} can conveniently be applied to {{< katex >}} v_j^{(i)} {{< /katex >}} for every \\( j > i \\) as soon as {{< katex >}} q_i {{< /katex >}} is known. That is how the algorithm is written below.

```pseudocode
\begin{algorithm}
\caption{Algorithm 8.1: Modified Gram-Schmidt}
\begin{algorithmic}
\For{$i = 1$ \To $n$}
    \State $v_i = a_i$
\EndFor
\For{$i = 1$ \To $n$}
    \State $r_{ii} = \| v_i \|$
    \State $q_i = v_i / r_{ii}$
    \For{$j = i+1$ \To $n$}
        \State $r_{ij} = q_i^* v_j$
        \State $v_j = v_j - r_{ij} q_i$
    \EndFor
\EndFor
\end{algorithmic}
\end{algorithm}
```

In practice it is common to let {{< katex >}} v_i {{< /katex >}} overwrite {{< katex >}} a_i {{< /katex >}} and {{< katex >}} q_i {{< /katex >}} overwrite {{< katex >}} v_i {{< /katex >}} to save storage.

It is worth comparing Algorithms 7.1 and 8.1 line by line until their equivalence is clear. Classical loops over columns \\( j \\) and, for each, subtracts off the components along all earlier \\( q \\)'s using inner products with {{< katex >}} a_j {{< /katex >}}. Modified loops over \\( q \\)'s and, as soon as {{< katex >}} q_i {{< /katex >}} exists, removes its component from every later column using inner products with the updated {{< katex >}} v_j {{< /katex >}}.

## Operation Count

Gram-Schmidt is the first algorithm in the book, so this is where the book sets its conventions for measuring cost. We count *flops*, floating point operations: each addition, subtraction, multiplication, division, or square root counts as one flop. Real and complex arithmetic are not distinguished, although on most computers the difference is sizable.

There is more to the cost of an algorithm than operation counts. On a single processor, execution time depends on how data moves through the memory hierarchy and on competing jobs; on multiprocessor machines, communication between processors can matter far more than the arithmetic. The book ignores these considerations and sticks to the classical count.

> **Theorem 8.1**
>
> Algorithms 7.1 and 8.1 require {{< katex >}} \sim 2mn^2 {{< /katex >}} flops to compute a QR factorization of an \\( m \times n \\) matrix.

The theorem gives only the leading term. The symbol "{{< katex >}} \sim {{< /katex >}}" has its usual asymptotic meaning:

{{< katex display >}}
\lim_{m, n \to \infty} \frac{\text{number of flops}}{2mn^2} = 1.
{{< /katex >}}

Discarding lower-order terms is standard for operation counts, since they matter little unless \\( m \\) and \\( n \\) are small.

> **Proof**
>
> Take the modified algorithm, Algorithm 8.1. When \\( m \\) and \\( n \\) are large, the work is dominated by the innermost loop:
>
> {{< katex display >}}
\begin{aligned}
r_{ij} &= q_i^* v_j, \\
v_j &= v_j - r_{ij} q_i.
\end{aligned}
{{< /katex >}}
>
> The first line is an inner product, requiring \\( m \\) multiplications and \\( m - 1 \\) additions. The second requires \\( m \\) multiplications and \\( m \\) subtractions. So one inner iteration costs {{< katex >}} \sim 4m {{< /katex >}} flops, or 4 flops per column vector element. Altogether the number of flops is asymptotic to
>
> {{< katex display >}}
\sum_{i=1}^{n} \sum_{j=i+1}^{n} 4m \sim \sum_{i=1}^{n} (i) 4m \sim 2mn^2. \tag{8.8}
{{< /katex >}}

## Counting Operations Geometrically

Operation counts can always be done algebraically as in (8.8). It is also useful to get the same answer geometrically.

At the first step of the outer loop, Algorithm 8.1 operates on the whole matrix, subtracting a multiple of column 1 from the other columns. At the second step it operates on a submatrix, subtracting a multiple of column 2 from columns {{< katex >}} 3, \ldots, n {{< /katex >}}. At each step the column dimension shrinks by 1, until at the last step only column \\( n \\) is modified.

The book's figure stacks these steps into a solid. The axes are the row index (length \\( m \\)), the column index (length \\( n \\)), and the outer loop index (height \\( n \\)). The bottom layer is an \\( m \times n \\) rectangle for the first pass through the outer loop, the layer above it is an \\( m \times (n - 1) \\) rectangle for the second pass, and so on, giving a staircase.

To leading order as {{< katex >}} m, n \to \infty {{< /katex >}}, the operation count is proportional to the volume of this solid. The constant of proportionality is four flops, because the two steps of the inner loop amount to four operations at each matrix location. As {{< katex >}} m, n \to \infty {{< /katex >}} the staircase converges to a right triangular prism with volume {{< katex >}} mn^2/2 {{< /katex >}}. Multiplying by four flops per unit volume gives, again,

{{< katex display >}}
\text{Work for Gram-Schmidt orthogonalization:} \quad \sim 2mn^2 \text{ flops}. \tag{8.9}
{{< /katex >}}

From here on the book generally records operation counts in the format (8.9) without stating them as theorems, and often derives them from pictures like this one. A picture of this kind is a route to the count and also a reminder of the structure of the algorithm. (The book points ahead to two more such pictures for algorithms with different structures: the one for Householder triangularization in Lecture 10, and one on p. 176.)

## Gram-Schmidt as Triangular Orthogonalization

Each outer step of modified Gram-Schmidt can be read as right-multiplication by a square upper-triangular matrix. Starting from \\( A \\), the first iteration multiplies the first column {{< katex >}} a_1 {{< /katex >}} by {{< katex >}} 1/r_{11} {{< /katex >}} and then subtracts {{< katex >}} r_{1j} {{< /katex >}} times the result from each remaining column {{< katex >}} a_j {{< /katex >}}. That is right-multiplication by a matrix {{< katex >}} R_1 {{< /katex >}}:

{{< katex display >}}
\left[ \begin{array}{c|c|c|c} & & & \\ v_1 & v_2 & \cdots & v_n \\ & & & \end{array} \right]
\begin{bmatrix} \dfrac{1}{r_{11}} & \dfrac{-r_{12}}{r_{11}} & \dfrac{-r_{13}}{r_{11}} & \cdots \\ & 1 & & \\ & & 1 & \\ & & & \ddots \end{bmatrix}
=
\left[ \begin{array}{c|c|c|c} & & & \\ q_1 & v_2^{(2)} & \cdots & v_n^{(2)} \\ & & & \end{array} \right].
{{< /katex >}}

In general, step \\( i \\) of Algorithm 8.1 subtracts {{< katex >}} r_{ij}/r_{ii} {{< /katex >}} times column \\( i \\) of the current \\( A \\) from columns \\( j > i \\) and replaces column \\( i \\) by {{< katex >}} 1/r_{ii} {{< /katex >}} times itself. This is multiplication by an upper-triangular matrix {{< katex >}} R_i {{< /katex >}}:

{{< katex display >}}
R_2 = \begin{bmatrix} 1 & & & \\ & \dfrac{1}{r_{22}} & \dfrac{-r_{23}}{r_{22}} & \cdots \\ & & 1 & \\ & & & \ddots \end{bmatrix}, \qquad
R_3 = \begin{bmatrix} 1 & & & \\ & 1 & & \\ & & \dfrac{1}{r_{33}} & \cdots \\ & & & \ddots \end{bmatrix}, \quad \ldots.
{{< /katex >}}

At the end of the iteration we have

{{< katex display >}}
A \underbrace{R_1 R_2 \cdots R_n}_{\hat{R}^{-1}} = \hat{Q}. \tag{8.10}
{{< /katex >}}

This is what makes Gram-Schmidt a method of *triangular orthogonalization*: it applies triangular operations on the right of a matrix to reduce it to a matrix with orthonormal columns. We never actually form the matrices {{< katex >}} R_i {{< /katex >}} and multiply them together. They are there to expose the structure of the algorithm, which closely resembles the structure of Gaussian elimination (Lecture 20).
