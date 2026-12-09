---
title: "Conditioning of Least Squares Problems"
weight: 180
---

# Conditioning of Least Squares Problems

The conditioning of least squares problems is subtle: it mixes the conditioning of square systems with the geometry of orthogonal projection. It matters because it has real consequences for the stability of least squares algorithms (Lecture 19).

## Four Conditioning Problems

We return to the linear least squares problem (11.2). Throughout, the matrix has full rank and {{< katex >}} \|\cdot\| = \|\cdot\|_2 {{< /katex >}}:

{{< katex display >}}
\begin{aligned}
&\text{Given } A \in \mathbb{C}^{m \times n} \text{ of full rank, } m \ge n, \ b \in \mathbb{C}^m, \\
&\text{find } x \in \mathbb{C}^n \text{ such that } \|b - Ax\| \text{ is minimized.}
\end{aligned}
\tag{18.1}
{{< /katex >}}

The solution \\( x \\) and the corresponding point \\( y = Ax \\) that is closest to \\( b \\) in {{< katex >}} \text{range}(A) {{< /katex >}} are given by

{{< katex display >}}
x = A^+ b, \qquad y = Pb, \tag{18.2}
{{< /katex >}}

where {{< katex >}} A^+ \in \mathbb{C}^{n \times m} {{< /katex >}} is the pseudoinverse (11.11) of \\( A \\) and {{< katex >}} P = A A^+ \in \mathbb{C}^{m \times m} {{< /katex >}} is the orthogonal projector onto {{< katex >}} \text{range}(A) {{< /katex >}}.

Figure 18.1 (a repeat of Figure 11.3) shows the picture to keep in mind.

<p align="center"> <img alt="Figure 18.1: b, its orthogonal projection y onto range(A), the residual r, and the angle theta" src="/r/img/amath584/fig18-1-least-squares-geometry.svg" width="70%" /> </p>

<p align="center"><em>Figure 18.1. The least squares problem: {{< katex >}} y = Ax = Pb {{< /katex >}} is the orthogonal projection of {{< katex >}} b {{< /katex >}} onto {{< katex >}} \text{range}(A) {{< /katex >}}, the residual {{< katex >}} r = b - Ax {{< /katex >}} is perpendicular to that subspace, and {{< katex >}} \theta {{< /katex >}} is the angle at the origin between {{< katex >}} b {{< /katex >}} and {{< katex >}} y {{< /katex >}}.</em></p>

Just as Lecture 17 was the book's most detailed stability analysis, this is its most detailed conditioning analysis. The details are interesting, and they have a practical payoff in the next lecture: the instability of the normal equations as a general-purpose least squares algorithm.

Conditioning measures the sensitivity of solutions to perturbations in data. For (18.1) we consider two choices of each:

{{< katex display >}}
\text{Data: } A, \ b \qquad\qquad \text{Solution: } x, \ y.
{{< /katex >}}

The data are the \\( m \times n \\) matrix \\( A \\) and the \\( m \\)-vector \\( b \\); the solution is either the coefficient vector \\( x \\) or the fitted point \\( y = Ax \\). Together this gives four conditioning questions, each relevant in some context.

## Theorem

The answers are expressed in terms of three dimensionless parameters that recur throughout the analysis of least squares problems.

The first is the condition number of \\( A \\). For a square matrix this is {{< katex >}} \kappa(A) = \|A\| \|A^{-1}\| {{< /katex >}}; in the rectangular case the definition generalizes to (12.17),

{{< katex display >}}
\kappa(A) = \|A\| \|A^+\| = \frac{\sigma_1}{\sigma_n}. \tag{18.3}
{{< /katex >}}

The second is the angle \\( \theta \\) between \\( b \\) and \\( y \\), a measure of the closeness of the fit:

{{< katex display >}}
\theta = \cos^{-1} \frac{\|y\|}{\|b\|}. \tag{18.4}
{{< /katex >}}

The third measures how much {{< katex >}} \|y\| {{< /katex >}} falls short of its maximum possible value, given {{< katex >}} \|A\| {{< /katex >}} and {{< katex >}} \|x\| {{< /katex >}}:

{{< katex display >}}
\eta = \frac{\|A\| \|x\|}{\|y\|} = \frac{\|A\| \|x\|}{\|Ax\|}. \tag{18.5}
{{< /katex >}}

These parameters lie in the ranges

{{< katex display >}}
1 \le \kappa(A) < \infty, \qquad 0 \le \theta \le \pi/2, \qquad 1 \le \eta \le \kappa(A). \tag{18.6}
{{< /katex >}}

> **Theorem 18.1**
>
> Let {{< katex >}} b \in \mathbb{C}^m {{< /katex >}} and {{< katex >}} A \in \mathbb{C}^{m \times n} {{< /katex >}} of full rank be fixed. The least squares problem (18.1) has the following 2-norm relative condition numbers (12.5) describing the sensitivities of \\( y \\) and \\( x \\) to perturbations in \\( b \\) and \\( A \\):
>
> {{< katex display >}}
\begin{array}{c|cc}
 & y & x \\[2pt] \hline
b & \dfrac{1}{\cos\theta} & \dfrac{\kappa(A)}{\eta \cos\theta} \rule{0pt}{22pt} \\[12pt]
A & \dfrac{\kappa(A)}{\cos\theta} & \kappa(A) + \dfrac{\kappa(A)^2 \tan\theta}{\eta}
\end{array}
{{< /katex >}}
>
> The results in the first row are exact, being attained for certain perturbations \\( \delta b \\), and the results in the second row are upper bounds.

In the special case \\( m = n \\), (18.1) is a square nonsingular system with \\( \theta = 0 \\). The second column then reduces to \\( \kappa(A)/\eta \\) and \\( \kappa(A) \\), which are the earlier results (12.14) and (12.18), and the lower-left entry can be replaced by 0 (since \\( y = b \\) regardless of \\( A \\)).

The rest of the lecture proves the theorem, one entry at a time.

## Transformation to a Diagonal Matrix

The problem is easier to analyze in a convenient basis. Let \\( A \\) have an SVD {{< katex >}} A = U \Sigma V^* {{< /katex >}}, where \\( \Sigma \\) is an \\( m \times n \\) diagonal matrix with positive diagonal entries. Perturbations are measured in the 2-norm, so their sizes are unaffected by a unitary change of basis, and the perturbation behavior of \\( A \\) is the same as that of \\( \Sigma \\). Without loss of generality we therefore assume \\( A = \Sigma \\) from here on:

{{< katex display >}}
A =
\begin{bmatrix}
\sigma_1 & & & \\
 & \sigma_2 & & \\
 & & \ddots & \\
 & & & \sigma_n \\
 & & & \\
 & & &
\end{bmatrix}
=
\begin{bmatrix} A_1 \\ 0 \end{bmatrix}. \tag{18.7}
{{< /katex >}}

Here {{< katex >}} A_1 {{< /katex >}} is \\( n \times n \\) and diagonal; the rest of \\( A \\) is zero.

Orthogonal projection of \\( b \\) onto {{< katex >}} \text{range}(A) {{< /katex >}} is now trivial. Write

{{< katex display >}}
b = \begin{bmatrix} b_1 \\ b_2 \end{bmatrix},
{{< /katex >}}

where {{< katex >}} b_1 {{< /katex >}} holds the first \\( n \\) entries of \\( b \\). Then the projection \\( y = Pb \\) is

{{< katex display >}}
y = \begin{bmatrix} b_1 \\ 0 \end{bmatrix}.
{{< /katex >}}

To find \\( x \\), write \\( Ax = y \\) as

{{< katex display >}}
\begin{bmatrix} A_1 \\ 0 \end{bmatrix} x = \begin{bmatrix} b_1 \\ 0 \end{bmatrix},
{{< /katex >}}

which implies

{{< katex display >}}
x = A_1^{-1} b_1. \tag{18.8}
{{< /katex >}}

From these formulas the orthogonal projector and pseudoinverse are the block \\( 2 \times 2 \\) and \\( 1 \times 2 \\) matrices

{{< katex display >}}
P = \begin{bmatrix} I & 0 \\ 0 & 0 \end{bmatrix}, \qquad A^+ = \begin{bmatrix} A_1^{-1} & 0 \end{bmatrix}. \tag{18.9}
{{< /katex >}}

## Sensitivity of y to Perturbations in b

This is the simplest of the four results. By (18.2), the map from \\( b \\) to \\( y \\) is the linear equation \\( y = Pb \\). Its Jacobian is \\( P \\) itself, with {{< katex >}} \|P\| = 1 {{< /katex >}} by (18.9). By (12.6) and (18.4), the condition number of \\( y \\) with respect to perturbations in \\( b \\) is

{{< katex display >}}
\kappa_{b \mapsto y} = \frac{\|P\|}{\|y\| / \|b\|} = \frac{1}{\cos\theta}.
{{< /katex >}}

This is the upper-left entry of Theorem 18.1. The condition number is realized (the supremum in (12.5) is attained) for perturbations \\( \delta b \\) with {{< katex >}} \|P(\delta b)\| = \|\delta b\| {{< /katex >}}, which happens when \\( \delta b \\) is zero except in its first \\( n \\) entries, i.e. when \\( \delta b \\) lies in {{< katex >}} \text{range}(A) {{< /katex >}}.

## Sensitivity of x to Perturbations in b

The map from \\( b \\) to \\( x \\) is also linear, {{< katex >}} x = A^+ b {{< /katex >}}, with Jacobian {{< katex >}} A^+ {{< /katex >}}. By (12.6), (18.4), and (18.5),

{{< katex display >}}
\kappa_{b \mapsto x} = \frac{\|A^+\|}{\|x\| / \|b\|} = \|A^+\| \frac{\|b\|}{\|y\|} \frac{\|y\|}{\|x\|} = \|A^+\| \frac{1}{\cos\theta} \frac{\|A\|}{\eta} = \frac{\kappa(A)}{\eta \cos\theta}.
{{< /katex >}}

This is the upper-right entry. Here the condition number is realized by perturbations \\( \delta b \\) satisfying {{< katex >}} \|A^+(\delta b)\| = \|A^+\| \|\delta b\| = \|\delta b\| / \sigma_n {{< /katex >}}, which happens when \\( \delta b \\) is zero except in the \\( n \\)th entry (or possibly also in other entries, if \\( A \\) has more than one singular value equal to {{< katex >}} \sigma_n {{< /katex >}}).

## Tilting the Range of A

Perturbations in \\( A \\) give a nonlinear problem and are subtler. We could compute Jacobians algebraically, but a geometric view is more illuminating. The starting observation is that a perturbation in \\( A \\) affects the least squares problem in two ways:

1. it distorts the mapping of {{< katex >}} \mathbb{C}^n {{< /katex >}} onto {{< katex >}} \text{range}(A) {{< /katex >}}, and
2. it alters {{< katex >}} \text{range}(A) {{< /katex >}} itself.

Consider the second effect. A slight change in {{< katex >}} \text{range}(A) {{< /katex >}} can be pictured as a small "tilting" of this subspace. What is the maximum angle of tilt \\( \delta\alpha \\) that a small perturbation \\( \delta A \\) can produce?

The image under \\( A \\) of the unit \\( n \\)-sphere is a hyperellipse lying flat in {{< katex >}} \text{range}(A) {{< /katex >}}. To change {{< katex >}} \text{range}(A) {{< /katex >}} as efficiently as possible, we grab a point \\( p = Av \\) on the hyperellipse (so {{< katex >}} \|v\| = 1 {{< /katex >}}) and nudge it in a direction \\( \delta p \\) orthogonal to {{< katex >}} \text{range}(A) {{< /katex >}}. The matrix perturbation that does this most efficiently is the rank-one matrix {{< katex >}} \delta A = (\delta p) v^* {{< /katex >}}, which gives {{< katex >}} (\delta A) v = \delta p {{< /katex >}} with {{< katex >}} \|\delta A\| = \|\delta p\| {{< /katex >}} (Example 3.6).

To get the most tilt for a given {{< katex >}} \|\delta p\| {{< /katex >}}, we should lever at the point of the hyperellipse closest to the origin: {{< katex >}} p = \sigma_n u_n {{< /katex >}}, where {{< katex >}} \sigma_n {{< /katex >}} is the smallest singular value and {{< katex >}} u_n {{< /katex >}} the corresponding left singular vector. With \\( A \\) in the diagonal form (18.7), \\( p \\) is the last column of \\( A \\), {{< katex >}} v^* {{< /katex >}} is the \\( n \\)-vector \\( (0, 0, \ldots, 0, 1) \\), and \\( \delta A \\) is a perturbation of the entries of \\( A \\) below the diagonal in this column. Such a perturbation tilts {{< katex >}} \text{range}(A) {{< /katex >}} by the angle \\( \delta\alpha \\) given by {{< katex >}} \tan(\delta\alpha) = \|\delta p\| / \sigma_n {{< /katex >}}. Since {{< katex >}} \|\delta p\| = \|\delta A\| {{< /katex >}} and {{< katex >}} \delta\alpha \le \tan(\delta\alpha) {{< /katex >}},

{{< katex display >}}
\delta\alpha \le \frac{\|\delta A\|}{\sigma_n} = \frac{\|\delta A\|}{\|A\|} \kappa(A), \tag{18.10}
{{< /katex >}}

with equality attained for \\( \delta A \\) of the kind just described, provided they are infinitesimal (so that {{< katex >}} \delta\alpha = \tan(\delta\alpha) {{< /katex >}}).

## Sensitivity of y to Perturbations in A

Now for the second row of the table, starting with the left entry. Since \\( y \\) is the orthogonal projection of \\( b \\) onto {{< katex >}} \text{range}(A) {{< /katex >}}, it is determined by \\( b \\) and {{< katex >}} \text{range}(A) {{< /katex >}} alone. So to study the sensitivity of \\( y \\) to perturbations in \\( A \\), we only need to study the effect on \\( y \\) of tilting {{< katex >}} \text{range}(A) {{< /katex >}} by an angle \\( \delta\alpha \\).

Fix \\( b \\) and watch \\( y \\) move as {{< katex >}} \text{range}(A) {{< /katex >}} tilts. However the subspace is tilted, \\( y \\) must be orthogonal to \\( y - b \\): the segment from \\( b \\) to \\( y \\) is at right angles to the segment from \\( 0 \\) to \\( y \\). By the converse of Thales' theorem, this means \\( y \\) always lies on the sphere of radius {{< katex >}} \|b\|/2 {{< /katex >}} centered at the point \\( b/2 \\).

<p align="center"> <img alt="Figure 18.2: the sphere of radius ||b||/2 centered at b/2, with a large and a small circle through y and b" src="/r/img/amath584/fig18-2-sphere-of-projections.svg" width="80%" /> </p>

<p align="center"><em>Figure 18.2. With {{< katex >}} b {{< /katex >}} fixed, {{< katex >}} y {{< /katex >}} stays on the sphere of radius {{< katex >}} \|b\|/2 {{< /katex >}} about {{< katex >}} b/2 {{< /katex >}} (dotted outline) however {{< katex >}} \text{range}(A) {{< /katex >}} is tilted. Black: the path of {{< katex >}} y {{< /katex >}} for tilts in the plane {{< katex >}} 0\text{-}b\text{-}y {{< /katex >}}. Blue: the path for tilts in the orthogonal direction.</em></p>

Figure 18.2 shows this sphere together with two circles on it through \\( y \\) and \\( b \\). The large circle, of radius {{< katex >}} \|b\|/2 {{< /katex >}}, is the path of \\( y \\) when {{< katex >}} \text{range}(A) {{< /katex >}} is tilted in the plane \\( 0 \\)-\\( b \\)-\\( y \\). The small circle, of radius {{< katex >}} (\|b\|/2) \sin\theta {{< /katex >}}, is the path when it is tilted in an orthogonal direction; the segment from \\( y \\) to \\( b \\) is a diameter of it. The angle at the center \\( b/2 \\) subtended by \\( b \\) and \\( y \\) is \\( 2\theta \\), twice the angle \\( \theta \\) at the origin.

Tilting {{< katex >}} \text{range}(A) {{< /katex >}} in the plane \\( 0 \\)-\\( b \\)-\\( y \\) by an angle \\( \delta\alpha \\) changes the central angle \\( 2\theta \\) by \\( 2\delta\alpha \\). The perturbation \\( \delta y \\) is then the base of an isosceles triangle with central angle \\( 2\delta\alpha \\) and edge length {{< katex >}} \|b\|/2 {{< /katex >}}, so {{< katex >}} \|\delta y\| = \|b\| \sin(\delta\alpha) {{< /katex >}}. Tilting in any other direction gives a similar geometry in a different plane, with perturbations smaller by a factor as small as \\( \sin\theta \\). So for arbitrary perturbations by an angle \\( \delta\alpha \\),

{{< katex display >}}
\|\delta y\| \le \|b\| \sin(\delta\alpha) \le \|b\| \delta\alpha. \tag{18.11}
{{< /katex >}}

By (18.4) and (18.10), this gives {{< katex >}} \|\delta y\| \le \|\delta A\| \kappa(A) \|y\| / (\|A\| \cos\theta) {{< /katex >}}, that is,

{{< katex display >}}
\frac{\|\delta y\|}{\|y\|} \bigg/ \frac{\|\delta A\|}{\|A\|} \le \frac{\kappa(A)}{\cos\theta}. \tag{18.12}
{{< /katex >}}

This is the lower-left entry of Theorem 18.1.

## Sensitivity of x to Perturbations in A

This is the most interesting of the four relationships. A perturbation \\( \delta A \\) splits naturally into a part {{< katex >}} \delta A_1 {{< /katex >}} in the first \\( n \\) rows of \\( A \\) and a part {{< katex >}} \delta A_2 {{< /katex >}} in the remaining \\( m - n \\) rows:

{{< katex display >}}
\delta A = \begin{bmatrix} \delta A_1 \\ \delta A_2 \end{bmatrix} = \begin{bmatrix} \delta A_1 \\ 0 \end{bmatrix} + \begin{bmatrix} 0 \\ \delta A_2 \end{bmatrix}.
{{< /katex >}}

These correspond exactly to the two effects identified earlier.

**Perturbations {{< katex >}} \delta A_1 {{< /katex >}}.** These change the mapping of \\( A \\) within its range, but not {{< katex >}} \text{range}(A) {{< /katex >}} itself and not \\( y \\). The effect is to perturb {{< katex >}} A_1 {{< /katex >}} by {{< katex >}} \delta A_1 {{< /katex >}} in the square system (18.8) while leaving {{< katex >}} b_1 {{< /katex >}} alone. The condition number for such perturbations is given by (12.18), which here reads

{{< katex display >}}
\frac{\|\delta x\|}{\|x\|} \bigg/ \frac{\|\delta A_1\|}{\|A\|} \le \kappa(A_1) = \kappa(A). \tag{18.13}
{{< /katex >}}

**Perturbations {{< katex >}} \delta A_2 {{< /katex >}} (infinitesimal).** These tilt {{< katex >}} \text{range}(A) {{< /katex >}} without changing the mapping of \\( A \\) within that space. The point \\( y \\), and hence the vector {{< katex >}} b_1 {{< /katex >}}, is perturbed, but {{< katex >}} A_1 {{< /katex >}} is not. This corresponds to perturbing {{< katex >}} b_1 {{< /katex >}} in (18.8) with {{< katex >}} A_1 {{< /katex >}} fixed, and the condition number for that is given by (12.14):

{{< katex display >}}
\frac{\|\delta x\|}{\|x\|} \bigg/ \frac{\|\delta b_1\|}{\|b_1\|} \le \frac{\kappa(A_1)}{\eta(A_1; x)} = \frac{\kappa(A)}{\eta}. \tag{18.14}
{{< /katex >}}

It remains to relate {{< katex >}} \delta b_1 {{< /katex >}} to {{< katex >}} \delta A_2 {{< /katex >}}. The vector {{< katex >}} b_1 {{< /katex >}} is \\( y \\) expressed in the coordinates of {{< katex >}} \text{range}(A) {{< /katex >}}. So the only changes in \\( y \\) that show up as changes in {{< katex >}} b_1 {{< /katex >}} are those parallel to {{< katex >}} \text{range}(A) {{< /katex >}}; orthogonal changes have no effect. Two cases:

- If {{< katex >}} \text{range}(A) {{< /katex >}} is tilted by \\( \delta\alpha \\) in the plane \\( 0 \\)-\\( b \\)-\\( y \\), the perturbation \\( \delta y \\) is not parallel to {{< katex >}} \text{range}(A) {{< /katex >}} but makes an angle \\( \pi/2 - \theta \\) with it. So the change in {{< katex >}} b_1 {{< /katex >}} satisfies {{< katex >}} \|\delta b_1\| = \sin\theta \, \|\delta y\| {{< /katex >}}, and by (18.11),

{{< katex display >}}
\|\delta b_1\| \le (\|b\| \delta\alpha) \sin\theta. \tag{18.15}
{{< /katex >}}

- If {{< katex >}} \text{range}(A) {{< /katex >}} is tilted in a direction orthogonal to the plane \\( 0 \\)-\\( b \\)-\\( y \\), we get the same bound for a different reason. Now \\( \delta y \\) is parallel to {{< katex >}} \text{range}(A) {{< /katex >}}, but it is a factor \\( \sin\theta \\) smaller (the small circle of Figure 18.2). So {{< katex >}} \|\delta y\| \le (\|b\| \delta\alpha) \sin\theta {{< /katex >}}, and since {{< katex >}} \|\delta b_1\| \le \|\delta y\| {{< /katex >}} we again arrive at (18.15).

Now assemble the pieces. Since {{< katex >}} \|b_1\| = \|b\| \cos\theta {{< /katex >}}, (18.15) can be rewritten as

{{< katex display >}}
\frac{\|\delta b_1\|}{\|b_1\|} \le (\delta\alpha) \tan\theta. \tag{18.16}
{{< /katex >}}

Relating \\( \delta\alpha \\) to {{< katex >}} \|\delta A_2\| {{< /katex >}} by (18.10) and combining (18.14) with (18.16),

{{< katex display >}}
\frac{\|\delta x\|}{\|x\|} \bigg/ \frac{\|\delta A_2\|}{\|A\|} \le \frac{\kappa(A)^2 \tan\theta}{\eta}.
{{< /katex >}}

Adding this to (18.13) gives the lower-right entry of Theorem 18.1, which completes the proof.

The structure of that entry is worth remembering. The \\( \kappa(A) \\) term comes from distorting the map within the range and is the same as for a square system. The {{< katex >}} \kappa(A)^2 \tan\theta / \eta {{< /katex >}} term comes from tilting the range: one factor of \\( \kappa(A) \\) converts a perturbation of \\( A \\) into a tilt angle, the factor \\( \tan\theta \\) converts the tilt into a relative change in {{< katex >}} b_1 {{< /katex >}}, and the factor \\( \kappa(A)/\eta \\) converts that into a relative change in \\( x \\). The squared condition number therefore appears only when the fit is not exact (\\( \theta \ne 0 \\)).
