---
title: "Projectors"
weight: 60
---

# Projectors

This lecture opens the second part of the book, whose theme is orthogonality. The basic tool is the projection matrix, or projector, which comes in orthogonal and nonorthogonal varieties.

## Projectors

A *projector* is a square matrix \\( P \\) that satisfies

{{< katex display >}}
P^2 = P. \tag{6.1}
{{< /katex >}}

Such a matrix is also called *idempotent*. The definition covers both orthogonal projectors (below) and nonorthogonal ones; the nonorthogonal kind is sometimes called an *oblique projector* to keep them apart.

The physical picture: shine a light onto the subspace {{< katex >}} \operatorname{range}(P) {{< /katex >}} from the right direction, and \\( Pv \\) is the shadow cast by \\( v \\).

A vector already in {{< katex >}} \operatorname{range}(P) {{< /katex >}} is its own shadow. If {{< katex >}} v \in \operatorname{range}(P) {{< /katex >}} then \\( v = Px \\) for some \\( x \\), and

{{< katex display >}}
Pv = P^2 x = Px = v.
{{< /katex >}}

When \\( v \neq Pv \\), from what direction does the light shine? The direction is the line from \\( v \\) to \\( Pv \\), that is, the vector \\( Pv - v \\):

<p align="center"> <img alt="Figure 6.1: an oblique projection of v onto range(P)" src="/r/img/amath584/fig06-1-oblique-projection.svg" width="65%" /> </p>

<p align="center"><em>Figure 6.1. An oblique projection: {{< katex >}} v {{< /katex >}} lands on {{< katex >}} \operatorname{range}(P) {{< /katex >}} at a slant.</em></p>

Applying the projector to this vector gives zero:

{{< katex display >}}
P(Pv - v) = P^2 v - Pv = 0.
{{< /katex >}}

So {{< katex >}} Pv - v \in \operatorname{null}(P) {{< /katex >}}. The direction of the light can depend on \\( v \\), but it is always a vector in {{< katex >}} \operatorname{null}(P) {{< /katex >}}.

## Complementary Projectors

If \\( P \\) is a projector, so is \\( I - P \\), since it is also idempotent:

{{< katex display >}}
(I - P)^2 = I - 2P + P^2 = I - P.
{{< /katex >}}

\\( I - P \\) is the *complementary projector* to \\( P \\).

The complementary projector projects onto the nullspace of \\( P \\). In one direction, {{< katex >}} \operatorname{range}(I - P) \supseteq \operatorname{null}(P) {{< /katex >}}, because \\( Pv = 0 \\) implies \\( (I - P)v = v \\). In the other, {{< katex >}} \operatorname{range}(I - P) \subseteq \operatorname{null}(P) {{< /katex >}}, because for any \\( v \\) we have {{< katex >}} (I - P)v = v - Pv \in \operatorname{null}(P) {{< /katex >}}. Therefore, for any projector \\( P \\),

{{< katex display >}}
\operatorname{range}(I - P) = \operatorname{null}(P). \tag{6.2}
{{< /katex >}}

Applying this to \\( I - P \\) in place of \\( P \\) (write \\( P = I - (I - P) \\)) gives the complementary fact

{{< katex display >}}
\operatorname{null}(I - P) = \operatorname{range}(P). \tag{6.3}
{{< /katex >}}

Also {{< katex >}} \operatorname{null}(I - P) \cap \operatorname{null}(P) = \{0\} {{< /katex >}}: a vector \\( v \\) in both sets satisfies \\( v = v - Pv = (I - P)v = 0 \\). By (6.3) this is the same as

{{< katex display >}}
\operatorname{range}(P) \cap \operatorname{null}(P) = \{0\}. \tag{6.4}
{{< /katex >}}

So a projector separates {{< katex >}} \mathbb{C}^m {{< /katex >}} into two spaces. The converse also holds. Let {{< katex >}} S_1 {{< /katex >}} and {{< katex >}} S_2 {{< /katex >}} be subspaces of {{< katex >}} \mathbb{C}^m {{< /katex >}} with {{< katex >}} S_1 \cap S_2 = \{0\} {{< /katex >}} and {{< katex >}} S_1 + S_2 = \mathbb{C}^m {{< /katex >}}, where {{< katex >}} S_1 + S_2 {{< /katex >}} is the span of the two, i.e. the set of all {{< katex >}} s_1 + s_2 {{< /katex >}} with {{< katex >}} s_1 \in S_1 {{< /katex >}}, {{< katex >}} s_2 \in S_2 {{< /katex >}}. Such a pair are called *complementary subspaces*. Then there is a projector \\( P \\) with {{< katex >}} \operatorname{range}(P) = S_1 {{< /katex >}} and {{< katex >}} \operatorname{null}(P) = S_2 {{< /katex >}}. We say \\( P \\) is the projector *onto* {{< katex >}} S_1 {{< /katex >}} *along* {{< katex >}} S_2 {{< /katex >}}.

This projector and its complement are the unique solution to the problem:

> Given \\( v \\), find vectors {{< katex >}} v_1 \in S_1 {{< /katex >}} and {{< katex >}} v_2 \in S_2 {{< /katex >}} such that {{< katex >}} v_1 + v_2 = v {{< /katex >}}.

\\( Pv \\) gives {{< katex >}} v_1 {{< /katex >}} and \\( (I - P)v \\) gives {{< katex >}} v_2 {{< /katex >}}. They are unique because any solution has the form

{{< katex display >}}
(Pv + v_3) + ((I - P)v - v_3) = v,
{{< /katex >}}

and {{< katex >}} v_3 {{< /katex >}} would have to lie in both {{< katex >}} S_1 {{< /katex >}} and {{< katex >}} S_2 {{< /katex >}}, so {{< katex >}} v_3 = 0 {{< /katex >}}.

A familiar place this shows up: suppose an \\( m \times m \\) matrix \\( A \\) has a complete set of eigenvectors {{< katex >}} \{v_j\} {{< /katex >}}, as in (5.1), so that {{< katex >}} \{v_j\} {{< /katex >}} is a basis of {{< katex >}} \mathbb{C}^m {{< /katex >}}. Given {{< katex >}} x \in \mathbb{C}^m {{< /katex >}}, the component of \\( x \\) in the direction of a particular eigenvector \\( v \\) is \\( Px \\) for a certain rank-one projector \\( P \\). The book leaves the details there and moves on to the class of projectors that matters most for us.

## Orthogonal Projectors

An *orthogonal projector* projects onto a subspace {{< katex >}} S_1 {{< /katex >}} along a space {{< katex >}} S_2 {{< /katex >}}, where {{< katex >}} S_1 {{< /katex >}} and {{< katex >}} S_2 {{< /katex >}} are orthogonal.

<p align="center"> <img alt="Figure 6.2: an orthogonal projection of v onto range(P)" src="/r/img/amath584/fig06-2-orthogonal-projection.svg" width="65%" /> </p>

<p align="center"><em>Figure 6.2. An orthogonal projection: the same {{< katex >}} v {{< /katex >}} and {{< katex >}} \operatorname{range}(P) {{< /katex >}} as in Figure 6.1, but now the segment from {{< katex >}} v {{< /katex >}} to {{< katex >}} Pv {{< /katex >}} meets {{< katex >}} \operatorname{range}(P) {{< /katex >}} at a right angle.</em></p>

Warning: orthogonal projectors are *not* orthogonal matrices.

There is also an algebraic definition: an orthogonal projector is a projector that is hermitian, {{< katex >}} P^* = P {{< /katex >}} in addition to (6.1). The two definitions are equivalent.

> **Theorem 6.1**
>
> A projector \\( P \\) is orthogonal if and only if {{< katex >}} P = P^* {{< /katex >}}.

> **Proof**
>
> *If.* Suppose {{< katex >}} P = P^* {{< /katex >}}. The inner product between a vector {{< katex >}} Px \in S_1 {{< /katex >}} and a vector {{< katex >}} (I - P)y \in S_2 {{< /katex >}} is
>
> {{< katex display >}}
x^* P^* (I - P) y = x^* (P - P^2) y = 0,
{{< /katex >}}
>
> so the projector is orthogonal.
>
> *Only if.* We use the SVD. Suppose \\( P \\) projects onto {{< katex >}} S_1 {{< /katex >}} along {{< katex >}} S_2 {{< /katex >}}, where {{< katex >}} S_1 \perp S_2 {{< /katex >}} and {{< katex >}} S_1 {{< /katex >}} has dimension \\( n \\). Let {{< katex >}} \{q_1, q_2, \ldots, q_m\} {{< /katex >}} be an orthonormal basis for {{< katex >}} \mathbb{C}^m {{< /katex >}} in which {{< katex >}} \{q_1, \ldots, q_n\} {{< /katex >}} is a basis for {{< katex >}} S_1 {{< /katex >}} and {{< katex >}} \{q_{n+1}, \ldots, q_m\} {{< /katex >}} is a basis for {{< katex >}} S_2 {{< /katex >}}. For {{< katex >}} j \le n {{< /katex >}} we have {{< katex >}} P q_j = q_j {{< /katex >}}, and for {{< katex >}} j > n {{< /katex >}} we have {{< katex >}} P q_j = 0 {{< /katex >}}. Let \\( Q \\) be the unitary matrix whose \\( j \\)th column is {{< katex >}} q_j {{< /katex >}}. Then
>
> {{< katex display >}}
PQ = \left[ \begin{array}{c|c|c|c|c} & & & & \\ q_1 & \cdots & q_n & 0 & \cdots \\ & & & & \end{array} \right],
{{< /katex >}}
>
> so that
>
> {{< katex display >}}
Q^* P Q = \begin{bmatrix} 1 & & & & \\ & \ddots & & & \\ & & 1 & & \\ & & & 0 & \\ & & & & \ddots \end{bmatrix} = \Sigma,
{{< /katex >}}
>
> a diagonal matrix with ones in the first \\( n \\) entries and zeros elsewhere. This is a singular value decomposition of \\( P \\):
>
> {{< katex display >}}
P = Q \Sigma Q^*. \tag{6.5}
{{< /katex >}}
>
> (It is also an eigenvalue decomposition (5.1).) From here \\( P \\) is hermitian, since {{< katex >}} P^* = (Q \Sigma Q^*)^* = Q \Sigma^* Q^* = Q \Sigma Q^* = P {{< /katex >}}.

## Projection with an Orthonormal Basis

An orthogonal projector has some singular values equal to zero (unless \\( P = I \\)), so we may as well drop the silent columns of \\( Q \\) in (6.5) and use the reduced SVD in place of the full one. The result is

{{< katex display >}}
P = \hat{Q} \hat{Q}^*, \tag{6.6}
{{< /katex >}}

where the columns of {{< katex >}} \hat{Q} {{< /katex >}} are orthonormal.

The matrix {{< katex >}} \hat{Q} {{< /katex >}} in (6.6) does not have to come from an SVD. Let {{< katex >}} \{q_1, \ldots, q_n\} {{< /katex >}} be *any* set of \\( n \\) orthonormal vectors in {{< katex >}} \mathbb{C}^m {{< /katex >}} and let {{< katex >}} \hat{Q} {{< /katex >}} be the corresponding \\( m \times n \\) matrix. From (2.7),

{{< katex display >}}
v = r + \sum_{i=1}^{n} (q_i q_i^*) v
{{< /katex >}}

decomposes {{< katex >}} v \in \mathbb{C}^m {{< /katex >}} into a component in the column space of {{< katex >}} \hat{Q} {{< /katex >}} plus a component \\( r \\) in the orthogonal space. So the map

{{< katex display >}}
v \mapsto \sum_{i=1}^{n} (q_i q_i^*) v \tag{6.7}
{{< /katex >}}

is an orthogonal projector onto {{< katex >}} \operatorname{range}(\hat{Q}) {{< /katex >}}, and in matrix form it is {{< katex >}} y = \hat{Q} \hat{Q}^* v {{< /katex >}}.

<p align="center"> <img alt="Block shapes of the products y = Q-hat Q-hat* v and v = Q Q* v" src="/r/img/amath584/lec06-projector-blocks.svg" /> </p>

<p align="center"><em>Left: the projection {{< katex >}} y = \hat{Q} \hat{Q}^* v {{< /katex >}}, a tall {{< katex >}} m \times n {{< /katex >}} matrix times a wide {{< katex >}} n \times m {{< /katex >}} matrix times {{< katex >}} v {{< /katex >}}. Right: the full factorization {{< katex >}} v = Q Q^* v {{< /katex >}} of the identity, with square unitary {{< katex >}} Q {{< /katex >}}.</em></p>

The upshot: any product {{< katex >}} \hat{Q} \hat{Q}^* {{< /katex >}} is a projector onto the column space of {{< katex >}} \hat{Q} {{< /katex >}}, however {{< katex >}} \hat{Q} {{< /katex >}} was obtained, as long as its columns are orthonormal. It might have come from dropping columns and rows from a full factorization {{< katex >}} v = Q Q^* v {{< /katex >}} of the identity, or it might not.

The complement of an orthogonal projector is also an orthogonal projector, because {{< katex >}} I - \hat{Q} \hat{Q}^* {{< /katex >}} is hermitian. It projects onto the space orthogonal to {{< katex >}} \operatorname{range}(\hat{Q}) {{< /katex >}}.

### Rank-one orthogonal projectors

An important special case is the rank-one orthogonal projector that isolates the component in a single direction \\( q \\):

{{< katex display >}}
P_q = q q^*. \tag{6.8}
{{< /katex >}}

These are the pieces from which higher-rank projectors are assembled, as in (6.7). Their complements are the rank \\( m - 1 \\) orthogonal projectors that eliminate the component in the direction of \\( q \\):

{{< katex display >}}
P_{\perp q} = I - q q^*. \tag{6.9}
{{< /katex >}}

(6.8) and (6.9) assume \\( q \\) is a unit vector. For an arbitrary nonzero vector \\( a \\), the analogous formulas are

{{< katex display >}}
P_a = \frac{a a^*}{a^* a}, \tag{6.10}
{{< /katex >}}

{{< katex display >}}
P_{\perp a} = I - \frac{a a^*}{a^* a}. \tag{6.11}
{{< /katex >}}

## Projection with an Arbitrary Basis

We can also build an orthogonal projector onto a subspace of {{< katex >}} \mathbb{C}^m {{< /katex >}} starting from a basis that is not orthogonal. Suppose the subspace is spanned by the linearly independent vectors {{< katex >}} \{a_1, \ldots, a_n\} {{< /katex >}}, and let \\( A \\) be the \\( m \times n \\) matrix whose \\( j \\)th column is {{< katex >}} a_j {{< /katex >}}.

Let \\( y \\) be the orthogonal projection of \\( v \\) onto {{< katex >}} \operatorname{range}(A) {{< /katex >}}. The difference \\( y - v \\) must be orthogonal to {{< katex >}} \operatorname{range}(A) {{< /katex >}}, which is the same as requiring {{< katex >}} a_j^* (y - v) = 0 {{< /katex >}} for every \\( j \\). Since {{< katex >}} y \in \operatorname{range}(A) {{< /katex >}}, we can write \\( y = Ax \\), and the condition becomes {{< katex >}} a_j^* (Ax - v) = 0 {{< /katex >}} for each \\( j \\), or

{{< katex display >}}
A^* (Ax - v) = 0 \quad \Longleftrightarrow \quad A^* A x = A^* v.
{{< /katex >}}

Because \\( A \\) has full rank, {{< katex >}} A^* A {{< /katex >}} is nonsingular (Exercise 6.3). Therefore

{{< katex display >}}
x = (A^* A)^{-1} A^* v. \tag{6.12}
{{< /katex >}}

The projection of \\( v \\) is then {{< katex >}} y = Ax = A (A^* A)^{-1} A^* v {{< /katex >}}, so the orthogonal projector onto {{< katex >}} \operatorname{range}(A) {{< /katex >}} is

{{< katex display >}}
P = A (A^* A)^{-1} A^*. \tag{6.13}
{{< /katex >}}

This is the multidimensional generalization of (6.10). In the orthonormal case {{< katex >}} A = \hat{Q} {{< /katex >}}, the term in parentheses collapses to the identity and we recover (6.6).
