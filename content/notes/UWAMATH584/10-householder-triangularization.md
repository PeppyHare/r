---
title: "Householder Triangularization"
weight: 100
---

# Householder Triangularization

The other principal method for computing QR factorizations is Householder triangularization. It is numerically more stable than Gram-Schmidt orthogonalization, though it lacks Gram-Schmidt's applicability as a basis for iterative methods. It is a process of "orthogonal triangularization": it makes a matrix triangular by a sequence of unitary matrix operations.

## Householder and Gram-Schmidt

As we saw in Lecture 8, the Gram-Schmidt iteration applies a succession of elementary triangular matrices {{< katex >}} R_k {{< /katex >}} on the right of \\( A \\), so that the resulting matrix

{{< katex display >}}
A \underbrace{R_1 R_2 \cdots R_n}_{\hat{R}^{-1}} = \hat{Q}
{{< /katex >}}

has orthonormal columns. The product {{< katex >}} \hat{R} = R_n^{-1} \cdots R_2^{-1} R_1^{-1} {{< /katex >}} is upper-triangular too, so {{< katex >}} A = \hat{Q}\hat{R} {{< /katex >}} is a reduced QR factorization of \\( A \\).

The Householder method instead applies a succession of elementary unitary matrices {{< katex >}} Q_k {{< /katex >}} on the left of \\( A \\), so that the resulting matrix

{{< katex display >}}
\underbrace{Q_n \cdots Q_2 Q_1}_{Q^*} A = R
{{< /katex >}}

is upper-triangular. The product {{< katex >}} Q = Q_1^* Q_2^* \cdots Q_n^* {{< /katex >}} is unitary too, so \\( A = QR \\) is a full QR factorization of \\( A \\).

In summary:

- Gram-Schmidt: triangular orthogonalization,
- Householder: orthogonal triangularization.

## Triangularizing by Introducing Zeros

The heart of the method is an idea proposed by Alston Householder in 1958: a way of designing the unitary matrices {{< katex >}} Q_k {{< /katex >}} so that {{< katex >}} Q_n \cdots Q_2 Q_1 A {{< /katex >}} is upper-triangular.

The matrix {{< katex >}} Q_k {{< /katex >}} is chosen to introduce zeros below the diagonal in the \\( k \\)th column while preserving all the zeros previously introduced. In the \\( 5 \times 3 \\) case, three operations are applied. Below, {{< katex >}} \times {{< /katex >}} is an entry that is not necessarily zero, boldface marks an entry that has just been changed, and blank entries are zero.

{{< katex display >}}
\underset{\textstyle A}{\begin{bmatrix} \times & \times & \times \\ \times & \times & \times \\ \times & \times & \times \\ \times & \times & \times \\ \times & \times & \times \end{bmatrix}}
\xrightarrow{\;Q_1\;}
\underset{\textstyle Q_1 A}{\begin{bmatrix} \boldsymbol{\times} & \boldsymbol{\times} & \boldsymbol{\times} \\ \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} \\ \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} \\ \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} \\ \mathbf{0} & \boldsymbol{\times} & \boldsymbol{\times} \end{bmatrix}}
\xrightarrow{\;Q_2\;}
\underset{\textstyle Q_2 Q_1 A}{\begin{bmatrix} \times & \times & \times \\ & \boldsymbol{\times} & \boldsymbol{\times} \\ & \mathbf{0} & \boldsymbol{\times} \\ & \mathbf{0} & \boldsymbol{\times} \\ & \mathbf{0} & \boldsymbol{\times} \end{bmatrix}}
\xrightarrow{\;Q_3\;}
\underset{\textstyle Q_3 Q_2 Q_1 A}{\begin{bmatrix} \times & \times & \times \\ & \times & \times \\ & & \boldsymbol{\times} \\ & & \mathbf{0} \\ & & \mathbf{0} \end{bmatrix}}
\tag{10.1}
{{< /katex >}}

First, {{< katex >}} Q_1 {{< /katex >}} operates on rows {{< katex >}} 1, \ldots, 5 {{< /katex >}}, introducing zeros in positions (2,1), (3,1), (4,1), and (5,1). Next, {{< katex >}} Q_2 {{< /katex >}} operates on rows {{< katex >}} 2, \ldots, 5 {{< /katex >}}, introducing zeros in positions (3,2), (4,2), and (5,2) but not destroying the zeros introduced by {{< katex >}} Q_1 {{< /katex >}}. Finally, {{< katex >}} Q_3 {{< /katex >}} operates on rows {{< katex >}} 3, \ldots, 5 {{< /katex >}}, introducing zeros in positions (4,3) and (5,3) without destroying any of the earlier zeros.

In general, {{< katex >}} Q_k {{< /katex >}} operates on rows {{< katex >}} k, \ldots, m {{< /katex >}}. At the beginning of step \\( k \\) there is a block of zeros in the first \\( k - 1 \\) columns of these rows. Applying {{< katex >}} Q_k {{< /katex >}} forms linear combinations of these rows, and linear combinations of the zero entries remain zero. After \\( n \\) steps, all entries below the diagonal have been eliminated and {{< katex >}} Q_n \cdots Q_2 Q_1 A = R {{< /katex >}} is upper-triangular.

## Householder Reflectors

How do we construct unitary matrices {{< katex >}} Q_k {{< /katex >}} that introduce zeros as in (10.1)? The standard approach is to choose each {{< katex >}} Q_k {{< /katex >}} to be a unitary matrix of the form

{{< katex display >}}
Q_k = \begin{bmatrix} I & 0 \\ 0 & F \end{bmatrix}, \tag{10.2}
{{< /katex >}}

where \\( I \\) is the \\( (k-1) \times (k-1) \\) identity and \\( F \\) is an \\( (m-k+1) \times (m-k+1) \\) unitary matrix. Multiplication by \\( F \\) must introduce zeros into the \\( k \\)th column. The Householder algorithm chooses \\( F \\) to be a particular matrix called a *Householder reflector*.

Suppose that at the beginning of step \\( k \\), the entries {{< katex >}} k, \ldots, m {{< /katex >}} of the \\( k \\)th column are given by the vector {{< katex >}} x \in \mathbb{C}^{m-k+1} {{< /katex >}}. To introduce the right zeros, \\( F \\) should effect the map

{{< katex display >}}
x = \begin{bmatrix} \times \\ \times \\ \times \\ \vdots \\ \times \end{bmatrix}
\quad \xrightarrow{\;\;F\;\;} \quad
Fx = \begin{bmatrix} \|x\| \\ 0 \\ 0 \\ \vdots \\ 0 \end{bmatrix} = \|x\| e_1. \tag{10.3}
{{< /katex >}}

(This gets modified by a {{< katex >}} \pm {{< /katex >}} sign below.) The idea, shown in Figure 10.1, is that \\( F \\) reflects the space {{< katex >}} \mathbb{C}^{m-k+1} {{< /katex >}} across the hyperplane \\( H \\) orthogonal to {{< katex >}} v = \|x\| e_1 - x {{< /katex >}}. A *hyperplane* is the higher-dimensional generalization of a two-dimensional plane in three-space: a three-dimensional subspace of a four-dimensional space, a four-dimensional subspace of a five-dimensional space, and so on. In general a hyperplane can be characterized as the set of points orthogonal to a fixed nonzero vector, and here that vector is {{< katex >}} v = \|x\| e_1 - x {{< /katex >}}. Figure 10.1 draws \\( H \\) "edge on" as a dashed line.

<p align="center"> <img alt="Figure 10.1: x is reflected across the hyperplane H to the point norm(x) e_1 on the first axis" src="/r/img/amath584/fig10-1-householder-reflection.svg" width="65%" /> </p>

<p align="center"><em>Figure 10.1. A Householder reflection: {{< katex >}} H {{< /katex >}} is the perpendicular bisector of the segment from {{< katex >}} x {{< /katex >}} to {{< katex >}} \|x\| e_1 {{< /katex >}}.</em></p>

When the reflector is applied, every point on one side of \\( H \\) is mapped to its mirror image on the other side. In particular, \\( x \\) is mapped to {{< katex >}} \|x\| e_1 {{< /katex >}}.

To derive the formula for this reflection, recall from (6.11) that for any {{< katex >}} y \in \mathbb{C}^m {{< /katex >}}, the vector

{{< katex display >}}
Py = \left( I - \frac{v v^*}{v^* v} \right) y = y - v \left( \frac{v^* y}{v^* v} \right)
{{< /katex >}}

is the orthogonal projection of \\( y \\) onto the space \\( H \\). To reflect \\( y \\) across \\( H \\) we must not stop at this point; we must go exactly twice as far in the same direction. The reflection \\( Fy \\) should therefore be

{{< katex display >}}
Fy = \left( I - 2 \frac{v v^*}{v^* v} \right) y = y - 2 v \left( \frac{v^* y}{v^* v} \right).
{{< /katex >}}

Hence the matrix \\( F \\) is

{{< katex display >}}
F = I - 2 \frac{v v^*}{v^* v}. \tag{10.4}
{{< /katex >}}

The projector \\( P \\) (rank \\( m - 1 \\)) and the reflector \\( F \\) (full rank, unitary) differ only by a factor of 2.

## The Better of Two Reflectors

(10.3) and Figure 10.1 simplify matters. In fact there are many Householder reflections that introduce the needed zeros. The vector \\( x \\) can be reflected to {{< katex >}} z \|x\| e_1 {{< /katex >}}, where \\( z \\) is any scalar with {{< katex >}} |z| = 1 {{< /katex >}}. In the complex case there is a circle of possible reflections. Even in the real case there are two alternatives, reflections across two different hyperplanes {{< katex >}} H^+ {{< /katex >}} and {{< katex >}} H^- {{< /katex >}} (Figure 10.2): one sends \\( x \\) to {{< katex >}} +\|x\| e_1 {{< /katex >}} using {{< katex >}} v = +\|x\| e_1 - x {{< /katex >}}, the other sends \\( x \\) to {{< katex >}} -\|x\| e_1 {{< /katex >}} using {{< katex >}} v = -\|x\| e_1 - x {{< /katex >}}.

<p align="center"> <img alt="Figure 10.2: x can be reflected across H+ to +norm(x) e_1 or across H- to -norm(x) e_1" src="/r/img/amath584/fig10-2-two-reflections.svg" width="65%" /> </p>

<p align="center"><em>Figure 10.2. The two real reflections of {{< katex >}} x {{< /katex >}} onto the {{< katex >}} e_1 {{< /katex >}} axis. Here {{< katex >}} x_1 > 0 {{< /katex >}}, so the stable choice is the longer move, across {{< katex >}} H^- {{< /katex >}}.</em></p>

Mathematically either choice of sign is fine. Numerically, stability (insensitivity to rounding errors) dictates one choice: we should reflect \\( x \\) to the vector {{< katex >}} z \|x\| e_1 {{< /katex >}} that is *not too close to* \\( x \\) *itself*, that is, pick the reflection that moves \\( x \\) the larger distance. To achieve this, choose {{< katex >}} z = -\operatorname{sign}(x_1) {{< /katex >}}, where {{< katex >}} x_1 {{< /katex >}} is the first component of \\( x \\), so that the reflection vector is {{< katex >}} v = -\operatorname{sign}(x_1) \|x\| e_1 - x {{< /katex >}}, or, clearing the factors of \\( -1 \\) (which do not change \\( F \\)),

{{< katex display >}}
v = \operatorname{sign}(x_1) \|x\| e_1 + x. \tag{10.5}
{{< /katex >}}

To make this a complete prescription, we adopt the convention that {{< katex >}} \operatorname{sign}(x_1) = 1 {{< /katex >}} if {{< katex >}} x_1 = 0 {{< /katex >}}.

Why the sign matters: suppose in Figure 10.2 the angle between {{< katex >}} H^+ {{< /katex >}} and the {{< katex >}} e_1 {{< /katex >}} axis is very small. Then {{< katex >}} v = \|x\| e_1 - x {{< /katex >}} is much smaller than \\( x \\) or {{< katex >}} \|x\| e_1 {{< /katex >}}, so computing \\( v \\) is a subtraction of nearby quantities and will tend to suffer from cancellation errors. Choosing the sign as in (10.5) avoids this by ensuring that {{< katex >}} \|v\| {{< /katex >}} is never smaller than {{< katex >}} \|x\| {{< /katex >}}.

## The Algorithm

To state the full algorithm we use a MATLAB-style notation. If \\( A \\) is a matrix, {{< katex >}} A_{i:i',j:j'} {{< /katex >}} is the {{< katex >}} (i'-i+1) \times (j'-j+1) {{< /katex >}} submatrix of \\( A \\) with upper-left corner {{< katex >}} a_{ij} {{< /katex >}} and lower-right corner {{< katex >}} a_{i'j'} {{< /katex >}}. When the submatrix reduces to a subvector of a single row or column, we write {{< katex >}} A_{i,j:j'} {{< /katex >}} or {{< katex >}} A_{i:i',j} {{< /katex >}}, respectively.

The following algorithm computes the factor \\( R \\) of a QR factorization of an \\( m \times n \\) matrix \\( A \\) with {{< katex >}} m \ge n {{< /katex >}}, leaving the result in place of \\( A \\). Along the way, \\( n \\) reflection vectors {{< katex >}} v_1, \ldots, v_n {{< /katex >}} are stored for later use.

```pseudocode
\begin{algorithm}
\caption{Algorithm 10.1: Householder QR Factorization}
\begin{algorithmic}
\For{$k = 1$ \To $n$}
    \State $x = A_{k:m,k}$
    \State $v_k = \mathrm{sign}(x_1) \| x \|_2 e_1 + x$
    \State $v_k = v_k / \| v_k \|_2$
    \State $A_{k:m,k:n} = A_{k:m,k:n} - 2 v_k (v_k^* A_{k:m,k:n})$
\EndFor
\end{algorithmic}
\end{algorithm}
```

Since {{< katex >}} v_k {{< /katex >}} is normalized in the third line, the update in the fourth line is (10.4) with {{< katex >}} v^* v = 1 {{< /katex >}}. Note the order of operations: we form the row vector {{< katex >}} v_k^* A_{k:m,k:n} {{< /katex >}} first and then an outer product; the matrix \\( F \\) is never formed.

## Applying or Forming Q

When Algorithm 10.1 finishes, \\( A \\) has been reduced to upper-triangular form: this is the \\( R \\) in \\( A = QR \\). The unitary matrix \\( Q \\) has not been constructed, nor has its \\( n \\)-column submatrix {{< katex >}} \hat{Q} {{< /katex >}} for the reduced factorization. This is deliberate. Constructing \\( Q \\) or {{< katex >}} \hat{Q} {{< /katex >}} takes extra work, and in many applications we can avoid it by working directly with the formula

{{< katex display >}}
Q^* = Q_n \cdots Q_2 Q_1 \tag{10.6}
{{< /katex >}}

or its conjugate

{{< katex display >}}
Q = Q_1 Q_2 \cdots Q_n. \tag{10.7}
{{< /katex >}}

(No asterisks are missing here: each {{< katex >}} Q_j {{< /katex >}} is hermitian.)

For example, in Lecture 7 we saw that a square system \\( Ax = b \\) can be solved via QR factorization of \\( A \\), and the only use of \\( Q \\) there was to compute the product {{< katex >}} Q^* b {{< /katex >}}. By (10.6), we can calculate {{< katex >}} Q^* b {{< /katex >}} by a sequence of \\( n \\) operations applied to \\( b \\), the same operations that were applied to \\( A \\) to make it triangular.

```pseudocode
\begin{algorithm}
\caption{Algorithm 10.2: Implicit Calculation of a Product $Q^*b$}
\begin{algorithmic}
\For{$k = 1$ \To $n$}
    \State $b_{k:m} = b_{k:m} - 2 v_k (v_k^* b_{k:m})$
\EndFor
\end{algorithmic}
\end{algorithm}
```

Similarly, a product \\( Qx \\) can be computed by the same process executed in reverse order.

```pseudocode
\begin{algorithm}
\caption{Algorithm 10.3: Implicit Calculation of a Product $Qx$}
\begin{algorithmic}
\For{$k = n \text{ downto } 1$}
    \State $x_{k:m} = x_{k:m} - 2 v_k (v_k^* x_{k:m})$
\EndFor
\end{algorithmic}
\end{algorithm}
```

The work involved in either of these algorithms is \\( O(mn) \\), not {{< katex >}} O(mn^2) {{< /katex >}} as in Algorithm 10.1.

Sometimes we do want the matrix \\( Q \\) explicitly. There are several ways to get it:

- Construct \\( QI \\) via Algorithm 10.3 by computing its columns {{< katex >}} Qe_1, Qe_2, \ldots, Qe_m {{< /katex >}}.
- Construct {{< katex >}} Q^* I {{< /katex >}} via Algorithm 10.2 and then conjugate the result.
- A variant of the second idea: conjugate each step instead of the final product, that is, construct \\( IQ \\) by computing its rows {{< katex >}} e_1^* Q, e_2^* Q, \ldots, e_m^* Q {{< /katex >}} as suggested by (10.7).

The best of these is the first, based on Algorithm 10.3. It begins with operations involving {{< katex >}} Q_n {{< /katex >}}, {{< katex >}} Q_{n-1} {{< /katex >}}, and so on, which modify only a small part of the vector they are applied to; if we take advantage of this sparsity, we get a speed-up.

If only {{< katex >}} \hat{Q} {{< /katex >}} is needed, it is enough to compute the columns {{< katex >}} Qe_1, Qe_2, \ldots, Qe_n {{< /katex >}}.

## Operation Count

The work in Algorithm 10.1 is dominated by the innermost loop,

{{< katex display >}}
A_{k:m,j} - 2 v_k (v_k^* A_{k:m,j}). \tag{10.8}
{{< /katex >}}

If the vector length is \\( l = m - k + 1 \\), this takes {{< katex >}} 4l - 1 \sim 4l {{< /katex >}} scalar operations: \\( l \\) for the subtraction, \\( l \\) for the scalar multiplication, and \\( 2l - 1 \\) for the dot product. This is {{< katex >}} \sim 4 {{< /katex >}} flops for each entry operated on.

We add up these four flops per entry geometrically, as in Lecture 8. Each successive step of the outer loop operates on fewer rows, because during step \\( k \\), rows {{< katex >}} 1, \ldots, k-1 {{< /katex >}} are not changed. Each step also operates on fewer columns, because columns {{< katex >}} 1, \ldots, k-1 {{< /katex >}} of the rows operated on are zero and are skipped. So step \\( k \\) touches an \\( (m - k + 1) \times (n - k + 1) \\) block. Stacking these blocks as layers gives a solid like the Gram-Schmidt staircase, except that the layers now shrink in both the row and the column direction.

The total number of operations is four times the volume of the solid. The book finds the volume by cutting the solid into two pieces:

- A ziggurat with an \\( n \times n \\) base and height \\( n \\), which converges to a pyramid as {{< katex >}} n \to \infty {{< /katex >}}, with volume {{< katex >}} \tfrac{1}{3} n^3 {{< /katex >}}.
- A staircase with an \\( (m - n) \times n \\) base and height \\( n \\), which converges to a prism as {{< katex >}} m, n \to \infty {{< /katex >}}, with volume {{< katex >}} \tfrac{1}{2} (m - n) n^2 {{< /katex >}}.

Combined, the volume is {{< katex >}} \sim \tfrac{1}{2} m n^2 - \tfrac{1}{6} n^3 {{< /katex >}}. Multiplying by four flops per unit volume,

{{< katex display >}}
\text{Work for Householder orthogonalization:} \quad \sim 2mn^2 - \frac{2}{3} n^3 \text{ flops}. \tag{10.9}
{{< /katex >}}

For comparison, Gram-Schmidt costs {{< katex >}} \sim 2mn^2 {{< /katex >}} flops (8.9), so Householder is somewhat cheaper, and for \\( m = n \\) the count is {{< katex >}} \tfrac{4}{3} n^3 {{< /katex >}} against {{< katex >}} 2n^3 {{< /katex >}}. Keep in mind that (10.9) is the cost of computing \\( R \\) and the vectors {{< katex >}} v_k {{< /katex >}} only; \\( Q \\) is not formed.
