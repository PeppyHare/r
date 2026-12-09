---
title: "Stability of Gaussian Elimination"
weight: 220
---

# Stability of Gaussian Elimination

Gaussian elimination with partial pivoting is explosively unstable for certain matrices, yet stable in practice. The resolution of this apparent paradox is statistical.

## Stability and the Size of \\( L \\) and \\( U \\)

For most algorithms of numerical linear algebra, and essentially all of those built on unitary operations, the stability analysis is straightforward. Gaussian elimination with partial pivoting is the exception: its analysis is complicated and has been a sore point in numerical analysis since the 1950s. That is one reason the book postpones Gaussian elimination to its second half.

In (20.9) we saw a \\( 2 \times 2 \\) matrix for which elimination without pivoting was unstable. The factor \\( L \\) there had an entry of size {{< katex >}} 10^{20} {{< /katex >}}. Solving a system with that \\( L \\) introduced rounding errors of relative order {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}}, hence absolute order {{< katex >}} \epsilon_{\text{machine}} \times 10^{20} {{< /katex >}}, and this wrecked the result.

That example is, in a sense, completely general. Instability in Gaussian elimination, with or without pivoting, can arise only if one or both of the factors \\( L \\) and \\( U \\) is large relative to the size of \\( A \\). From the stability point of view, the whole purpose of pivoting is to keep \\( L \\) and \\( U \\) from being too large. As long as all the intermediate quantities in the elimination stay of manageable size, the rounding errors they generate are very small and the algorithm is backward stable.

The following theorem makes this precise. It is stated for elimination without pivoting, but it covers pivoting too if we take \\( A \\) to be the original matrix with its rows and/or columns already suitably permuted.

> **Theorem 22.1**
>
> Let the factorization \\( A = LU \\) of a nonsingular matrix {{< katex >}} A \in \mathbb{C}^{m \times m} {{< /katex >}} be computed by Gaussian elimination without pivoting (Algorithm 20.1) on a computer satisfying the axioms (13.5) and (13.7). If \\( A \\) has an LU factorization, then for all sufficiently small {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}}, the factorization completes successfully in floating point arithmetic (no zero pivots are encountered), and the computed matrices {{< katex >}} \tilde{L} {{< /katex >}} and {{< katex >}} \tilde{U} {{< /katex >}} satisfy
>
> {{< katex display >}} \tilde{L}\tilde{U} = A + \delta A, \qquad \frac{\Vert \delta A \Vert}{\Vert L \Vert \, \Vert U \Vert} = O(\epsilon_{\text{machine}}) \tag{22.1} {{< /katex >}}
>
> for some {{< katex >}} \delta A \in \mathbb{C}^{m \times m} {{< /katex >}}.

The book states this theorem without proof. As usual, the claim is about the product: nothing is said about {{< katex >}} \tilde{L} - L {{< /katex >}} or {{< katex >}} \tilde{U} - U {{< /katex >}}, only about {{< katex >}} \tilde{L}\tilde{U} - LU {{< /katex >}}.

This looks like several earlier estimates, such as (16.3) or (17.3). What sets it apart is the denominator: it is {{< katex >}} \|L\| \|U\| {{< /katex >}}, not {{< katex >}} \|A\| {{< /katex >}}.

- If {{< katex >}} \|L\| \|U\| = O(\|A\|) {{< /katex >}}, then (22.1) says Gaussian elimination is backward stable.
- If {{< katex >}} \|L\| \|U\| \ne O(\|A\|) {{< /katex >}}, we must expect backward instability.

Without pivoting, both \\( L \\) and \\( U \\) can be unboundedly large. That algorithm is unstable by any standard, and we drop it. From here on we consider only Gaussian elimination with partial pivoting.

## Growth Factors

With partial pivoting, each pivot is a maximum over a column, so \\( L \\) has entries of absolute value {{< katex >}} \le 1 {{< /katex >}} everywhere below the diagonal. This gives {{< katex >}} \|L\| = O(1) {{< /katex >}} in any norm. So for partial pivoting, (22.1) reduces to the condition {{< katex >}} \|\delta A\| / \|U\| = O(\epsilon_{\text{machine}}) {{< /katex >}}, and the algorithm is backward stable provided {{< katex >}} \|U\| = O(\|A\|) {{< /katex >}}.

There is a standard and more vivid way of saying this. Elimination reduces the full matrix \\( A \\) to the upper-triangular matrix \\( U \\), and the key question is whether the entries get amplified along the way. Define the **growth factor** for \\( A \\) as the ratio

{{< katex display >}}
\rho = \frac{\max_{i,j} |u_{ij}|}{\max_{i,j} |a_{ij}|}. \tag{22.2}
{{< /katex >}}

If \\( \rho \\) is of order 1, little growth has occurred and the elimination is stable. If \\( \rho \\) is larger, we must expect instability. Since {{< katex >}} \|L\| = O(1) {{< /katex >}} and since (22.2) implies {{< katex >}} \|U\| = O(\rho \|A\|) {{< /katex >}}, the following is a corollary of Theorem 22.1.

> **Theorem 22.2**
>
> Let the factorization \\( PA = LU \\) of a matrix {{< katex >}} A \in \mathbb{C}^{m \times m} {{< /katex >}} be computed by Gaussian elimination with partial pivoting (Algorithm 21.1) on a computer satisfying the axioms (13.5) and (13.7). Then the computed matrices {{< katex >}} \tilde{P} {{< /katex >}}, {{< katex >}} \tilde{L} {{< /katex >}}, and {{< katex >}} \tilde{U} {{< /katex >}} satisfy
>
> {{< katex display >}} \tilde{L}\tilde{U} = \tilde{P}A + \delta A, \qquad \frac{\Vert \delta A \Vert}{\Vert A \Vert} = O(\rho \, \epsilon_{\text{machine}}) \tag{22.3} {{< /katex >}}
>
> for some {{< katex >}} \delta A \in \mathbb{C}^{m \times m} {{< /katex >}}, where \\( \rho \\) is the growth factor for \\( A \\). If {{< katex >}} \lvert \ell_{ij} \rvert < 1 {{< /katex >}} for each \\( i > j \\), implying that there are no ties in the selection of pivots in exact arithmetic, then {{< katex >}} \tilde{P} = P {{< /katex >}} for all sufficiently small {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}}.

So is Gaussian elimination backward stable? By Theorem 22.2 and the definition (14.5) of backward stability, the answer is yes if \\( \rho = O(1) \\) uniformly for all matrices of a given dimension \\( m \\), and otherwise no. This is where the complications begin.

## Worst-Case Instability

For certain matrices, \\( \rho \\) is huge despite pivoting. Take

{{< katex display >}}
A = \begin{bmatrix} 1 & & & & 1 \\ -1 & 1 & & & 1 \\ -1 & -1 & 1 & & 1 \\ -1 & -1 & -1 & 1 & 1 \\ -1 & -1 & -1 & -1 & 1 \end{bmatrix}. \tag{22.4}
{{< /katex >}}

At the first step no pivoting takes place (every candidate in column 1 has magnitude 1), and adding row 1 to each later row doubles entries {{< katex >}} 2, 3, \dots, m {{< /katex >}} of the last column from 1 to 2. Each later elimination step doubles the remaining entries of the last column again. At the end,

{{< katex display >}}
U = \begin{bmatrix} 1 & & & & 1 \\ & 1 & & & 2 \\ & & 1 & & 4 \\ & & & 1 & 8 \\ & & & & 16 \end{bmatrix}. \tag{22.5}
{{< /katex >}}

The final \\( PA = LU \\) factorization (with \\( P = I \\)) is

{{< katex display >}}
\begin{bmatrix} 1 & & & & 1 \\ -1 & 1 & & & 1 \\ -1 & -1 & 1 & & 1 \\ -1 & -1 & -1 & 1 & 1 \\ -1 & -1 & -1 & -1 & 1 \end{bmatrix}
=
\begin{bmatrix} 1 & & & & \\ -1 & 1 & & & \\ -1 & -1 & 1 & & \\ -1 & -1 & -1 & 1 & \\ -1 & -1 & -1 & -1 & 1 \end{bmatrix}
\begin{bmatrix} 1 & & & & 1 \\ & 1 & & & 2 \\ & & 1 & & 4 \\ & & & 1 & 8 \\ & & & & 16 \end{bmatrix}.
{{< /katex >}}

For this \\( 5 \times 5 \\) matrix the growth factor is \\( \rho = 16 \\). For an \\( m \times m \\) matrix of the same form it is {{< katex >}} \rho = 2^{m-1} {{< /katex >}}, which is as large as \\( \rho \\) can get under partial pivoting (Exercise 22.1).

A growth factor of order {{< katex >}} 2^m {{< /katex >}} means a loss of on the order of \\( m \\) bits of precision. A typical computer represents floating point numbers with only sixty-four bits, while matrix problems with dimensions in the hundreds or thousands are routine, so losing \\( m \\) bits is catastrophic for a practical computation.

Here, for the only time in the book, the stability definitions of Lecture 14 let us down. Those definitions ask only for a bound that holds uniformly over all matrices *for each fixed dimension* \\( m \\). Uniformity with respect to \\( m \\) is not required. For each \\( m \\) we do have a uniform bound, with the constant {{< katex >}} 2^{m-1} {{< /katex >}}. So formally:

> **Theorem 22.3**
>
> According to the definitions of Lecture 14, Gaussian elimination with partial pivoting is backward stable.

Given the size of {{< katex >}} 2^{m-1} {{< /katex >}} for practical \\( m \\), this conclusion is absurd. For the rest of the lecture we set the formal definitions aside and use the words more informally (and in the more standard way): Gaussian elimination is explosively unstable for certain matrices, as numerical experiments with MATLAB, LINPACK, LAPACK, or any other reputable software will confirm (Exercise 22.2).

## Stability in Practice

If Gaussian elimination is unstable, why is it so widely used? The answer is not an artifact of definitions but a basic fact about the algorithm:

*Despite examples like (22.4), Gaussian elimination with partial pivoting is utterly stable in practice. Large factors \\( U \\) like (22.5) never seem to appear in real applications. In fifty years of computing, no matrix problems that excite an explosive instability are known to have arisen under natural circumstances.*

How can an algorithm that fails for some matrices be completely trustworthy in practice? Apparently the bad matrices make up such an extraordinarily small fraction of all matrices that they "never" come up, for statistical reasons.

We can learn more by looking at random matrices. Matrices from applications are not random in any ordinary sense. They have all kinds of special structure, and no particular random distribution should be expected to model them quantitatively. But the phenomenon to explain is not a quantitative one. Matrices with large growth factors are vanishingly rare in applications. If we can show they are also vanishingly rare among random matrices of some well-defined class, the mechanisms must surely be the same, and the argument does not depend on the two notions of "vanishingly" agreeing to within any particular factor.

The experiments in the book use random matrices as defined in Exercise 12.3: each entry is an independent sample from the real normal distribution with mean 0 and standard deviation {{< katex >}} m^{-1/2} {{< /katex >}}.

The figures below rerun the book's two experiments (with a different random sample, so the details differ from the book's plots).

<p align="center"> <img alt="Figure 22.1: log-log scatter plot of growth factor against dimension for 496 random matrices, with the line m^(1/2)" src="/r/img/amath584/fig22-1-growth-factors.svg" /> </p>

<p align="center"><em>Figure 22.1. Growth factors {{< katex >}} \rho {{< /katex >}} for Gaussian elimination with partial pivoting applied to 496 random matrices of dimensions {{< katex >}} m {{< /katex >}} from 3 to 1000. The dashed line is {{< katex >}} m^{1/2} {{< /katex >}}.</em></p>

In **Figure 22.1** the points cluster in a band just below the line {{< katex >}} m^{1/2} {{< /katex >}}. In the book's sample of 496 matrices only two gave a growth factor as large as {{< katex >}} m^{1/2} {{< /katex >}}, and the same happens to be true of the sample plotted here. The typical size of \\( \rho \\) is of order {{< katex >}} m^{1/2} {{< /katex >}}, far below the maximal possible value {{< katex >}} 2^{m-1} {{< /katex >}}.

<p align="center"> <img alt="Figure 22.2: probability density of the growth factor on a log scale for m = 8, 16, 32" src="/r/img/amath584/fig22-2-growth-factor-density.svg" /> </p>

<p align="center"><em>Figure 22.2. Probability density of the growth factor {{< katex >}} \rho {{< /katex >}} for random matrices of dimensions {{< katex >}} m = 8, 16, 32 {{< /katex >}}, from one million matrices of each dimension. The ragged ends of the curves are an effect of the finite sample.</em></p>

**Figure 22.2** shows the result of factoring one million matrices of each of the dimensions \\( m = 8, 16, 32 \\). The growth factors are collected in bins of width 0.2 and plotted as a probability density on a log scale. The density appears to decrease exponentially with \\( \rho \\). Among the book's three million matrices, the largest growth factor that could in principle have occurred was {{< katex >}} 2^{31} = 2{,}147{,}483{,}648 {{< /katex >}}; the largest actually encountered was 11.99 (in the rerun here, 11.09).

Other distributions, such as entries uniformly distributed in \\( [-1, 1] \\), give similar results (Exercise 22.3). If we pick a billion matrices at random, we will almost certainly not find one for which Gaussian elimination is unstable.

## Explanation

Why the bad matrices are so rare is not yet fully understood, so a complete explanation is not possible. Here is an outline of one.

If \\( PA = LU \\), then {{< katex >}} U = L^{-1} P A {{< /katex >}}. So if Gaussian elimination is unstable for \\( A \\), meaning \\( \rho \\) is large, then {{< katex >}} L^{-1} {{< /katex >}} must be large too. Now, random triangular matrices tend to have huge inverses, exponentially large as a function of the dimension \\( m \\) (Exercise 12.3(d)). In particular this holds for random triangular matrices of the kind partial pivoting delivers, with 1 on the diagonal and entries {{< katex >}} \le 1 {{< /katex >}} in absolute value below it.

But the factors \\( L \\) that come from applying Gaussian elimination to random matrices \\( A \\) are anything but random. Correlations appear among the signs of the entries of \\( L \\) that make these matrices extraordinarily well-conditioned. A typical entry of {{< katex >}} L^{-1} {{< /katex >}}, far from being exponentially large, is usually less than 1 in absolute value.

**Figure 22.3** shows this for a single typical random matrix with \\( m = 128 \\) and factorization \\( PA = LU \\).

<p align="center"> <img alt="Figure 22.3: positions of the entries of magnitude at least 1 in the inverse of L and in the inverse of L with randomized signs" src="/r/img/amath584/fig22-3-inverse-of-l.svg" /> </p>

<p align="center"><em>Figure 22.3. Left: the entries of {{< katex >}} L^{-1} {{< /katex >}} with magnitude {{< katex >}} \ge 1 {{< /katex >}}, for a random {{< katex >}} 128 \times 128 {{< /katex >}} matrix with {{< katex >}} PA = LU {{< /katex >}}. Right: the same for {{< katex >}} \tilde{L}^{-1} {{< /katex >}}, where {{< katex >}} \tilde{L} {{< /katex >}} is {{< katex >}} L {{< /katex >}} with the signs of its subdiagonal entries randomized.</em></p>

In the left panel the large entries of {{< katex >}} L^{-1} {{< /katex >}} are sparse, and none is much bigger than 1: the book's matrix had {{< katex >}} \max_{i,j} \lvert (L^{-1})_{ij} \rvert = 2.67 {{< /katex >}}. In the right panel most of the lower triangle is filled in, and the entries are enormous: the book reports {{< katex >}} \max_{i,j} \lvert (\tilde{L}^{-1})_{ij} \rvert = 2.27 \times 10^4 {{< /katex >}}. (The maxima for the matrix drawn here are printed under each panel.)

So the question becomes: why do the matrices \\( L \\) produced by Gaussian elimination almost never have large inverses?

The answer lies in column spaces. Since \\( U \\) is upper-triangular and \\( PA = LU \\), the column spaces of \\( PA \\) and \\( L \\) are the same, in the nested sense: the first column of \\( PA \\) spans the same space as the first column of \\( L \\), the first two columns of \\( PA \\) span the same space as the first two columns of \\( L \\), and so on. If \\( A \\) is random, its column spaces are randomly oriented, and so the same must be true of the column spaces of {{< katex >}} P^{-1} L {{< /katex >}}. This is incompatible with {{< katex >}} L^{-1} {{< /katex >}} being large. It can be shown that if {{< katex >}} L^{-1} {{< /katex >}} is large, then the column spaces of \\( L \\), or of any permutation {{< katex >}} P^{-1} L {{< /katex >}}, must be skewed in a way that is very far from random.

**Figure 22.4** illustrates this with a *Q portrait* of each of the same two matrices, a device that shows "where the energy is" in the successive column spaces. It is defined by the MATLAB commands

```matlab
[Q,R] = qr(A),    spy( abs(Q) > 1/sqrt(m) ).    % (22.6)
```

These compute a QR factorization and then plot a dot at each position of \\( Q \\) where the entry is larger than the standard deviation {{< katex >}} m^{-1/2} {{< /katex >}}.

<p align="center"> <img alt="Figure 22.4: Q portraits of the random matrix PA and of the sign-randomized L" src="/r/img/amath584/fig22-4-q-portraits.svg" /> </p>

<p align="center"><em>Figure 22.4. Q portraits (22.6) of the same two matrices as in Figure 22.3. Left: the random matrix after permutation to {{< katex >}} PA {{< /katex >}} (equivalently, the factor {{< katex >}} L {{< /katex >}}). Right: the sign-randomized {{< katex >}} \tilde{L} {{< /katex >}}.</em></p>

For the random matrix \\( A \\), after row interchanges to the form \\( PA \\), the dots are spread evenly over the whole square: the column spaces are oriented nearly randomly. For the sign-randomized {{< katex >}} \tilde{L} {{< /katex >}}, which gives a large growth factor, the dots show clear structure, with a nearly empty wedge in the upper part of the picture: the orientations are very far from random.

It is likely that this argument can be quantified to prove that growth factors larger than order {{< katex >}} m^{1/2} {{< /katex >}} are exponentially rare among random matrices, in the sense that for any \\( \alpha > 1/2 \\) and \\( M > 0 \\), the probability of the event {{< katex >}} \rho > m^{\alpha} {{< /katex >}} is smaller than {{< katex >}} m^{-M} {{< /katex >}} for all sufficiently large \\( m \\). At the time the book was written, no such theorem had been proved.

### Summary

Gaussian elimination with partial pivoting is highly unstable for certain matrices \\( A \\). For instability to occur, though, the column spaces of \\( A \\) must be skewed in a very special way, one that is exponentially rare in at least one class of random matrices. Decades of computational experience suggest that matrices whose column spaces are skewed like this arise very rarely in applications.
