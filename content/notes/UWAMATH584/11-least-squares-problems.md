---
title: "Least Squares Problems"
weight: 110
---

# Least Squares Problems

Least squares data-fitting has been an indispensable tool since Gauss and Legendre invented it around 1800. In linear algebra terms, the problem is the solution of an overdetermined system of equations \\( Ax = b \\), rectangular with more rows than columns. The least squares idea is to "solve" such a system by minimizing the 2-norm of the residual \\( b - Ax \\).

## The Problem

Consider a linear system with \\( n \\) unknowns but \\( m > n \\) equations. We want a vector {{< katex >}} x \in \mathbb{C}^n {{< /katex >}} satisfying \\( Ax = b \\), where {{< katex >}} A \in \mathbb{C}^{m \times n} {{< /katex >}} and {{< katex >}} b \in \mathbb{C}^m {{< /katex >}}. In general there is no solution. One exists only if \\( b \\) lies in {{< katex >}} \operatorname{range}(A) {{< /katex >}}, and since \\( b \\) is an \\( m \\)-vector while {{< katex >}} \operatorname{range}(A) {{< /katex >}} has dimension at most \\( n \\), that happens only for exceptional choices of \\( b \\). A rectangular system with \\( m > n \\) is called *overdetermined*. The *residual*

{{< katex display >}}
r = b - Ax \in \mathbb{C}^m \tag{11.1}
{{< /katex >}}

can perhaps be made quite small by a suitable choice of \\( x \\), but in general it cannot be made zero.

Since the residual cannot be made zero, we make it as small as possible instead. Measuring smallness means choosing a norm. With the 2-norm, the problem is:

{{< katex display >}}
\begin{gathered}
\text{Given } A \in \mathbb{C}^{m \times n},\ m \ge n,\ b \in \mathbb{C}^m, \\
\text{find } x \in \mathbb{C}^n \text{ such that } \| b - Ax \|_2 \text{ is minimized.}
\end{gathered} \tag{11.2}
{{< /katex >}}

This is the general (linear) *least squares problem*. The choice of the 2-norm can be defended by geometric and statistical arguments, and it leads to simple algorithms, ultimately because the derivative of a quadratic function, which must be set to zero for minimization, is linear.

The 2-norm is Euclidean distance, so (11.2) has a simple geometric meaning: we seek {{< katex >}} x \in \mathbb{C}^n {{< /katex >}} such that the vector {{< katex >}} Ax \in \mathbb{C}^m {{< /katex >}} is the closest point in {{< katex >}} \operatorname{range}(A) {{< /katex >}} to \\( b \\).

## Example: Polynomial Data-Fitting

We compare polynomial interpolation, which leads to a square system, with least squares polynomial fitting, where the system is rectangular.

### Example 11.1: Polynomial Interpolation

Suppose we are given \\( m \\) distinct points {{< katex >}} x_1, \ldots, x_m \in \mathbb{C} {{< /katex >}} and data {{< katex >}} y_1, \ldots, y_m \in \mathbb{C} {{< /katex >}} at these points. Then there is a unique *polynomial interpolant* to these data in these points, a polynomial of degree at most \\( m - 1 \\),

{{< katex display >}}
p(x) = c_0 + c_1 x + \cdots + c_{m-1} x^{m-1}, \tag{11.3}
{{< /katex >}}

with {{< katex >}} p(x_i) = y_i {{< /katex >}} at each {{< katex >}} x_i {{< /katex >}}. The relationship of the data {{< katex >}} \{x_i\}, \{y_i\} {{< /katex >}} to the coefficients {{< katex >}} \{c_i\} {{< /katex >}} is the square Vandermonde system of Example 1.1:

{{< katex display >}}
\begin{bmatrix}
1 & x_1 & x_1^2 & & x_1^{m-1} \\
1 & x_2 & x_2^2 & \cdots & x_2^{m-1} \\
1 & x_3 & x_3^2 & & x_3^{m-1} \\
& \vdots & & & \vdots \\
1 & x_m & x_m^2 & \cdots & x_m^{m-1}
\end{bmatrix}
\begin{bmatrix} c_0 \\ c_1 \\ c_2 \\ \vdots \\ c_{m-1} \end{bmatrix}
=
\begin{bmatrix} y_1 \\ y_2 \\ y_3 \\ \vdots \\ y_m \end{bmatrix}. \tag{11.4}
{{< /katex >}}

To find the coefficients we solve this system, which is guaranteed to be nonsingular as long as the points {{< katex >}} \{x_i\} {{< /katex >}} are distinct (Exercise 37.3).

Figure 11.1 shows an example: eleven equally spaced data points in the form of a discrete square wave (three points in the middle at one level, the other eight at zero), and the degree 10 interpolant \\( p(x) \\) through them.

<p align="center"> <img alt="Figure 11.1: degree 10 interpolant through eleven square-wave data points, with large oscillations near both ends" src="/r/img/amath584/fig11-1-interpolant.svg" width="70%" /> </p>

<p align="center"><em>Figure 11.1. The degree 10 polynomial interpolant of eleven equispaced data points (crosses). Axis scales are omitted; they do not affect the shape.</em></p>

The curve passes through the data, as it must, but the fit is not pleasing. Near the ends of the interval, \\( p(x) \\) has large oscillations, several times the height of the data, that are an artifact of the interpolation process and not a reasonable reflection of the data.

This is typical of polynomial interpolation. The fits it produces are often bad, and they tend to get worse, not better, as more data are used. Even when the fit is good, the interpolation process may be ill-conditioned, i.e. sensitive to perturbations of the data (Lecture 12). One fix is to use a nonuniform set of interpolation points such as Chebyshev points in \\( [-1, 1] \\), but in applications we cannot always choose the interpolation points.

### Example 11.2: Polynomial Least Squares Fitting

Without changing the data points, we can do better by reducing the degree of the polynomial. Given {{< katex >}} x_1, \ldots, x_m {{< /katex >}} and {{< katex >}} y_1, \ldots, y_m {{< /katex >}} again, consider a degree \\( n - 1 \\) polynomial

{{< katex display >}}
p(x) = c_0 + c_1 x + \cdots + c_{n-1} x^{n-1} \tag{11.5}
{{< /katex >}}

for some \\( n < m \\). Such a polynomial is a least squares fit to the data if it minimizes the sum of the squares of the deviation from the data,

{{< katex display >}}
\sum_{i=1}^{m} | p(x_i) - y_i |^2. \tag{11.6}
{{< /katex >}}

This sum of squares equals the square of the norm of the residual, {{< katex >}} \|r\|_2^2 {{< /katex >}}, for the rectangular Vandermonde system

{{< katex display >}}
\begin{bmatrix}
1 & x_1 & & x_1^{n-1} \\
1 & x_2 & \cdots & x_2^{n-1} \\
1 & x_3 & & x_3^{n-1} \\
& \vdots & & \vdots \\
1 & x_m & \cdots & x_m^{n-1}
\end{bmatrix}
\begin{bmatrix} c_0 \\ c_1 \\ \vdots \\ c_{n-1} \end{bmatrix}
\approx
\begin{bmatrix} y_1 \\ y_2 \\ y_3 \\ \vdots \\ y_m \end{bmatrix}. \tag{11.7}
{{< /katex >}}

Figure 11.2 shows the result of fitting the same eleven data points with a polynomial of degree 7.

<p align="center"> <img alt="Figure 11.2: degree 7 least squares fit to the same eleven data points, without the large end oscillations" src="/r/img/amath584/fig11-2-least-squares-fit.svg" width="70%" /> </p>

<p align="center"><em>Figure 11.2. The degree 7 least squares fit to the same data, drawn to the same scale as Figure 11.1.</em></p>

The new polynomial does not interpolate the data, but it captures their overall behavior much better than the interpolant of Example 11.1: the wild end oscillations are gone. It is also less sensitive to perturbations, though the figure cannot show that.

## Orthogonal Projection and the Normal Equations

How are least squares problems solved? The key is orthogonal projection.

<p align="center"> <img alt="Figure 11.3: b is projected orthogonally onto range(A) at y = Ax = Pb; the residual r = b - Ax is perpendicular to range(A)" src="/r/img/amath584/fig11-3-orthogonal-projection.svg" width="65%" /> </p>

<p align="center"><em>Figure 11.3. Least squares as orthogonal projection: the closest point to {{< katex >}} b {{< /katex >}} in {{< katex >}} \operatorname{range}(A) {{< /katex >}} is {{< katex >}} y = Pb {{< /katex >}}.</em></p>

Figure 11.3 shows the idea. Our goal is to find the closest point \\( Ax \\) in {{< katex >}} \operatorname{range}(A) {{< /katex >}} to \\( b \\), so that the norm of the residual is minimized. Geometrically, this happens when \\( Ax = Pb \\), where {{< katex >}} P \in \mathbb{C}^{m \times m} {{< /katex >}} is the orthogonal projector (Lecture 6) that maps {{< katex >}} \mathbb{C}^m {{< /katex >}} onto {{< katex >}} \operatorname{range}(A) {{< /katex >}}. In other words, the residual \\( r = b - Ax \\) must be orthogonal to {{< katex >}} \operatorname{range}(A) {{< /katex >}}.

> **Theorem 11.1**
>
> Let {{< katex >}} A \in \mathbb{C}^{m \times n} {{< /katex >}} ({{< katex >}} m \ge n {{< /katex >}}) and {{< katex >}} b \in \mathbb{C}^m {{< /katex >}} be given. A vector {{< katex >}} x \in \mathbb{C}^n {{< /katex >}} minimizes the residual norm {{< katex >}} \|r\|_2 = \|b - Ax\|_2 {{< /katex >}}, thereby solving the least squares problem (11.2), if and only if {{< katex >}} r \perp \operatorname{range}(A) {{< /katex >}}, that is,
>
> {{< katex display >}}
A^* r = 0, \tag{11.8}
{{< /katex >}}
>
> or equivalently,
>
> {{< katex display >}}
A^* A x = A^* b, \tag{11.9}
{{< /katex >}}
>
> or again equivalently,
>
> {{< katex display >}}
Pb = Ax, \tag{11.10}
{{< /katex >}}
>
> where {{< katex >}} P \in \mathbb{C}^{m \times m} {{< /katex >}} is the orthogonal projector onto {{< katex >}} \operatorname{range}(A) {{< /katex >}}. The \\( n \times n \\) system of equations (11.9), known as the *normal equations*, is nonsingular if and only if \\( A \\) has full rank. Consequently the solution \\( x \\) is unique if and only if \\( A \\) has full rank.

> **Proof**
>
> The equivalence of (11.8) and (11.10) follows from the properties of orthogonal projectors in Lecture 6, and the equivalence of (11.8) and (11.9) follows from the definition of \\( r \\).
>
> To show that \\( y = Pb \\) is the unique point in {{< katex >}} \operatorname{range}(A) {{< /katex >}} that minimizes {{< katex >}} \|b - y\|_2 {{< /katex >}}, suppose \\( z \ne y \\) is another point in {{< katex >}} \operatorname{range}(A) {{< /katex >}}. Since \\( z - y \\) is orthogonal to \\( b - y \\), the Pythagorean theorem (Exercise 2.2) gives
>
> {{< katex display >}}
\|b - z\|_2^2 = \|b - y\|_2^2 + \|y - z\|_2^2 > \|b - y\|_2^2,
{{< /katex >}}
>
> as required.
>
> Finally, if {{< katex >}} A^* A {{< /katex >}} is singular, then {{< katex >}} A^* A x = 0 {{< /katex >}} for some nonzero \\( x \\), implying {{< katex >}} x^* A^* A x = 0 {{< /katex >}} (see Exercise 6.3). Thus \\( Ax = 0 \\), which implies that \\( A \\) is rank-deficient. Conversely, if \\( A \\) is rank-deficient, then \\( Ax = 0 \\) for some nonzero \\( x \\), implying {{< katex >}} A^* A x = 0 {{< /katex >}} also, so {{< katex >}} A^* A {{< /katex >}} is singular. By (11.9), this characterization of nonsingular matrices {{< katex >}} A^* A {{< /katex >}} implies the statement about the uniqueness of \\( x \\).

## Pseudoinverse

If \\( A \\) has full rank, then the solution \\( x \\) to the least squares problem (11.2) is unique and is given by {{< katex >}} x = (A^* A)^{-1} A^* b {{< /katex >}}. The matrix {{< katex >}} (A^* A)^{-1} A^* {{< /katex >}} is the *pseudoinverse* of \\( A \\), denoted {{< katex >}} A^+ {{< /katex >}}:

{{< katex display >}}
A^+ = (A^* A)^{-1} A^* \in \mathbb{C}^{n \times m}. \tag{11.11}
{{< /katex >}}

It maps vectors {{< katex >}} b \in \mathbb{C}^m {{< /katex >}} to vectors {{< katex >}} x \in \mathbb{C}^n {{< /katex >}}, which is why it is \\( n \times m \\), with more columns than rows.

The full-rank linear least squares problem (11.2) can now be summarized: compute one or both of the vectors

{{< katex display >}}
x = A^+ b, \qquad y = Pb, \tag{11.12}
{{< /katex >}}

where {{< katex >}} A^+ {{< /katex >}} is the pseudoinverse of \\( A \\) and \\( P \\) is the orthogonal projector onto {{< katex >}} \operatorname{range}(A) {{< /katex >}}. There are three leading algorithms for doing this.

## Normal Equations

The classical way to solve least squares problems is to solve the normal equations (11.9). If \\( A \\) has full rank, this is a square, hermitian positive definite system of dimension \\( n \\). The standard method for such a system is *Cholesky factorization* (Lecture 23), which constructs a factorization {{< katex >}} A^* A = R^* R {{< /katex >}} with \\( R \\) upper-triangular, reducing (11.9) to

{{< katex display >}}
R^* R x = A^* b. \tag{11.13}
{{< /katex >}}

```pseudocode
\begin{algorithm}
\caption{Algorithm 11.1: Least Squares via Normal Equations}
\begin{algorithmic}
\State 1. Form the matrix $A^*A$ and the vector $A^*b$.
\State 2. Compute the Cholesky factorization $A^*A = R^*R$.
\State 3. Solve the lower-triangular system $R^*w = A^*b$ for $w$.
\State 4. Solve the upper-triangular system $Rx = w$ for $x$.
\end{algorithmic}
\end{algorithm}
```

The first two steps dominate the work (for steps 3 and 4, see Lecture 17). Because of symmetry, computing {{< katex >}} A^* A {{< /katex >}} requires only {{< katex >}} mn^2 {{< /katex >}} flops, half what it would cost if \\( A \\) and {{< katex >}} A^* {{< /katex >}} were arbitrary matrices of the same dimensions. Cholesky factorization, which also exploits symmetry, requires {{< katex >}} n^3/3 {{< /katex >}} flops. In total:

{{< katex display >}}
\text{Work for Algorithm 11.1:} \quad \sim mn^2 + \frac{1}{3} n^3 \text{ flops}. \tag{11.14}
{{< /katex >}}

## QR Factorization

The "modern classical" method, popular since the 1960s, is based on reduced QR factorization. By Gram-Schmidt orthogonalization or, more usually, Householder triangularization, we construct a factorization {{< katex >}} A = \hat{Q}\hat{R} {{< /katex >}}. The orthogonal projector \\( P \\) can then be written {{< katex >}} P = \hat{Q}\hat{Q}^* {{< /katex >}} (6.6), so

{{< katex display >}}
y = Pb = \hat{Q}\hat{Q}^* b. \tag{11.15}
{{< /katex >}}

Since {{< katex >}} y \in \operatorname{range}(A) {{< /katex >}}, the system \\( Ax = y \\) has an exact solution. Combining the QR factorization and (11.15) gives

{{< katex display >}}
\hat{Q}\hat{R} x = \hat{Q}\hat{Q}^* b, \tag{11.16}
{{< /katex >}}

and left-multiplication by {{< katex >}} \hat{Q}^* {{< /katex >}} results in

{{< katex display >}}
\hat{R} x = \hat{Q}^* b. \tag{11.17}
{{< /katex >}}

(Multiplying by {{< katex >}} \hat{R}^{-1} {{< /katex >}} now gives the formula {{< katex >}} A^+ = \hat{R}^{-1}\hat{Q}^* {{< /katex >}} for the pseudoinverse.) Equation (11.17) is an upper-triangular system, nonsingular if \\( A \\) has full rank, and it is readily solved by back substitution (Lecture 17).

```pseudocode
\begin{algorithm}
\caption{Algorithm 11.2: Least Squares via QR Factorization}
\begin{algorithmic}
\State 1. Compute the reduced QR factorization $A = \hat{Q}\hat{R}$.
\State 2. Compute the vector $\hat{Q}^*b$.
\State 3. Solve the upper-triangular system $\hat{R}x = \hat{Q}^*b$ for $x$.
\end{algorithmic}
\end{algorithm}
```

(11.17) can also be derived from the normal equations. If {{< katex >}} A^* A x = A^* b {{< /katex >}}, then {{< katex >}} \hat{R}^* \hat{Q}^* \hat{Q} \hat{R} x = \hat{R}^* \hat{Q}^* b {{< /katex >}}, which implies {{< katex >}} \hat{R} x = \hat{Q}^* b {{< /katex >}}.

The work for Algorithm 11.2 is dominated by the cost of the QR factorization. If Householder reflections are used for this step, then from (10.9)

{{< katex display >}}
\text{Work for Algorithm 11.2:} \quad \sim 2mn^2 - \frac{2}{3} n^3 \text{ flops}. \tag{11.18}
{{< /katex >}}

## SVD

Lecture 31 describes an algorithm for computing the reduced singular value decomposition {{< katex >}} A = \hat{U}\hat{\Sigma}V^* {{< /katex >}}. This suggests a third method. Now \\( P \\) is represented in the form {{< katex >}} P = \hat{U}\hat{U}^* {{< /katex >}}, giving

{{< katex display >}}
y = Pb = \hat{U}\hat{U}^* b, \tag{11.19}
{{< /katex >}}

and the analogues of (11.16) and (11.17) are

{{< katex display >}}
\hat{U}\hat{\Sigma}V^* x = \hat{U}\hat{U}^* b \tag{11.20}
{{< /katex >}}

and

{{< katex display >}}
\hat{\Sigma}V^* x = \hat{U}^* b. \tag{11.21}
{{< /katex >}}

(Multiplying by {{< katex >}} V\hat{\Sigma}^{-1} {{< /katex >}} gives {{< katex >}} A^+ = V\hat{\Sigma}^{-1}\hat{U}^* {{< /katex >}}.)

```pseudocode
\begin{algorithm}
\caption{Algorithm 11.3: Least Squares via SVD}
\begin{algorithmic}
\State 1. Compute the reduced SVD $A = \hat{U}\hat{\Sigma}V^*$.
\State 2. Compute the vector $\hat{U}^*b$.
\State 3. Solve the diagonal system $\hat{\Sigma}w = \hat{U}^*b$ for $w$.
\State 4. Set $x = Vw$.
\end{algorithmic}
\end{algorithm}
```

Where QR factorization reduces the least squares problem to a triangular system, the SVD reduces it to a diagonal system, which is trivially solved. If \\( A \\) has full rank, the diagonal system is nonsingular.

As before, (11.21) can be derived from the normal equations. If {{< katex >}} A^* A x = A^* b {{< /katex >}}, then {{< katex >}} V\hat{\Sigma}^*\hat{U}^*\hat{U}\hat{\Sigma}V^* x = V\hat{\Sigma}^*\hat{U}^* b {{< /katex >}}, implying {{< katex >}} \hat{\Sigma}V^* x = \hat{U}^* b {{< /katex >}}.

The operation count for Algorithm 11.3 is dominated by the computation of the SVD. For {{< katex >}} m \gg n {{< /katex >}} this cost is approximately the same as for QR factorization, but for {{< katex >}} m \approx n {{< /katex >}} the SVD is more expensive. A typical estimate is

{{< katex display >}}
\text{Work for Algorithm 11.3:} \quad \sim 2mn^2 + 11 n^3 \text{ flops}, \tag{11.22}
{{< /katex >}}

subject to the qualifications in Lecture 31.

## Comparison of Algorithms

Each method has its place.

| Algorithm | Work (flops) | When to use |
|---|---|---|
| 11.1 Normal equations (Cholesky) | {{< katex >}} \sim mn^2 + \tfrac{1}{3} n^3 {{< /katex >}} | May be the best when speed is the only consideration; not always stable in the presence of rounding errors |
| 11.2 QR factorization (Householder) | {{< katex >}} \sim 2mn^2 - \tfrac{2}{3} n^3 {{< /katex >}} | The standard method, recommended for "daily use" |
| 11.3 SVD | {{< katex >}} \sim 2mn^2 + 11 n^3 {{< /katex >}} | When \\( A \\) is close to rank-deficient, where Algorithm 11.2 itself has less-than-ideal stability properties |

Solving the normal equations is not always stable in the presence of rounding errors, so for many years numerical analysts have recommended Algorithm 11.2 as the standard method for least squares problems. It is a natural and elegant algorithm. If \\( A \\) is close to rank-deficient, however, Algorithm 11.2 itself has less-than-ideal stability properties, and there are good reasons to turn to Algorithm 11.3.

What these stability considerations are, and why one algorithm is better in some circumstances and not others, is the subject of the next part of the book. Least squares algorithms come back in Lectures 18 and 19.
