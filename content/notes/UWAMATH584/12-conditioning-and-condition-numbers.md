---
title: "Conditioning and Condition Numbers"
weight: 120
---

# Conditioning and Condition Numbers

Part III of the book takes up two ideas that have been in the background so far. *Conditioning* describes how a mathematical problem responds to perturbations of its data. *Stability* describes how an algorithm for solving that problem on a computer responds to perturbations. The first is a property of the problem alone; the second is a property of the algorithm. This lecture is about conditioning.

## Condition of a Problem

Abstractly, a *problem* is a function \\( f : X \to Y \\) from a normed vector space \\( X \\) of data to a normed vector space \\( Y \\) of solutions. Usually \\( f \\) is nonlinear, even in linear algebra, but most of the time it is at least continuous.

We normally care about the behavior of \\( f \\) at one particular data point \\( x \in X \\), and that behavior can vary a great deal from point to point. A problem together with specific data is properly a *problem instance*, but we follow the usual (slightly sloppy) practice of calling that a problem too.

- A **well-conditioned** problem (instance) is one where *all* small perturbations of \\( x \\) produce only small changes in \\( f(x) \\).
- An **ill-conditioned** problem is one where *some* small perturbation of \\( x \\) produces a large change in \\( f(x) \\).

What "small" and "large" mean depends on the application. In particular we have to decide whether to measure perturbations on an absolute scale or relative to the size of the thing being perturbed. That choice gives two condition numbers.

## Absolute Condition Number

Let \\( \delta x \\) be a small perturbation of \\( x \\) and write {{< katex >}} \delta f = f(x + \delta x) - f(x) {{< /katex >}}. The *absolute condition number* {{< katex >}} \hat{\kappa} = \hat{\kappa}(x) {{< /katex >}} of the problem \\( f \\) at \\( x \\) is

{{< katex display >}}
\hat{\kappa} = \lim_{\delta \to 0} \sup_{\|\delta x\| \le \delta} \frac{\|\delta f\|}{\|\delta x\|}. \tag{12.1}
{{< /katex >}}

For most problems the limit of the supremum can be read as a supremum over all infinitesimal perturbations, so for readability we write

{{< katex display >}}
\hat{\kappa} = \sup_{\delta x} \frac{\|\delta f\|}{\|\delta x\|}, \tag{12.2}
{{< /katex >}}

understanding that \\( \delta x \\) and \\( \delta f \\) are infinitesimal.

If \\( f \\) is differentiable, the condition number can be computed from the derivative. Let \\( J(x) \\) be the *Jacobian* of \\( f \\) at \\( x \\): the matrix whose \\( i, j \\) entry is {{< katex >}} \partial f_i / \partial x_j {{< /katex >}} evaluated at \\( x \\). By definition of the derivative, {{< katex >}} \delta f \approx J(x)\, \delta x {{< /katex >}} to first order, with equality in the limit {{< katex >}} \|\delta x\| \to 0 {{< /katex >}}. So

{{< katex display >}}
\hat{\kappa} = \|J(x)\|, \tag{12.3}
{{< /katex >}}

where {{< katex >}} \|J(x)\| {{< /katex >}} is the matrix norm induced by the norms on \\( X \\) and \\( Y \\).

## Relative Condition Number

When relative changes are what matter, we use the *relative condition number* \\( \kappa = \kappa(x) \\):

{{< katex display >}}
\kappa = \lim_{\delta \to 0} \sup_{\|\delta x\| \le \delta} \left( \frac{\|\delta f\|}{\|f(x)\|} \bigg/ \frac{\|\delta x\|}{\|x\|} \right), \tag{12.4}
{{< /katex >}}

or, with \\( \delta x \\) and \\( \delta f \\) infinitesimal,

{{< katex display >}}
\kappa = \sup_{\delta x} \left( \frac{\|\delta f\|}{\|f(x)\|} \bigg/ \frac{\|\delta x\|}{\|x\|} \right). \tag{12.5}
{{< /katex >}}

If \\( f \\) is differentiable, this is

{{< katex display >}}
\kappa = \frac{\|J(x)\|}{\|f(x)\| / \|x\|}. \tag{12.6}
{{< /katex >}}

Both condition numbers are useful, but the relative one matters more in numerical analysis, because floating point arithmetic introduces *relative* errors rather than absolute ones (Lecture 13). A problem is **well-conditioned** if \\( \kappa \\) is small (say {{< katex >}} 1, 10, 10^2 {{< /katex >}}) and **ill-conditioned** if \\( \kappa \\) is large (say {{< katex >}} 10^6, 10^{16} {{< /katex >}}).

## Examples

### Example 12.1: halving a number

Take the problem of computing \\( x/2 \\) from \\( x \in \mathbb{C} \\). The Jacobian of {{< katex >}} f : x \mapsto x/2 {{< /katex >}} is just the derivative \\( J = f' = 1/2 \\), so by (12.6)

{{< katex display >}}
\kappa = \frac{\|J\|}{\|f(x)\| / \|x\|} = \frac{1/2}{(x/2)/x} = 1.
{{< /katex >}}

Well-conditioned by any standard.

### Example 12.2: square root

For {{< katex >}} f : x \mapsto \sqrt{x} {{< /katex >}} with \\( x > 0 \\), the derivative is {{< katex >}} J = f' = 1/(2\sqrt{x}) {{< /katex >}}, so

{{< katex display >}}
\kappa = \frac{\|J\|}{\|f(x)\| / \|x\|} = \frac{1/(2\sqrt{x})}{\sqrt{x}/x} = \frac{1}{2}.
{{< /katex >}}

Again well-conditioned.

### Example 12.3: subtraction

Consider computing the scalar {{< katex >}} f(x) = x_1 - x_2 {{< /katex >}} from the vector {{< katex >}} x = (x_1, x_2)^* \in \mathbb{C}^2 {{< /katex >}}, using the \\( \infty \\)-norm on the data space for simplicity. The Jacobian is

{{< katex display >}}
J = \begin{bmatrix} \dfrac{\partial f}{\partial x_1} & \dfrac{\partial f}{\partial x_2} \end{bmatrix} = \begin{bmatrix} 1 & -1 \end{bmatrix},
{{< /katex >}}

with {{< katex >}} \|J\|_\infty = 2 {{< /katex >}}. The condition number is therefore

{{< katex display >}}
\kappa = \frac{\|J\|_\infty}{\|f(x)\| / \|x\|} = \frac{2}{|x_1 - x_2| / \max\{|x_1|, |x_2|\}}.
{{< /katex >}}

This is large when {{< katex >}} |x_1 - x_2| \approx 0 {{< /katex >}}: subtraction is ill-conditioned when {{< katex >}} x_1 \approx x_2 {{< /katex >}}. This is the precise version of the familiar warning about "cancellation error."

### Example 12.4: tan of a huge number

Consider {{< katex >}} f(x) = \tan x {{< /katex >}} for \\( x \\) near {{< katex >}} 10^{100} {{< /katex >}}. Here a minuscule relative perturbation of \\( x \\) can change \\( \tan x \\) by an arbitrarily large amount, so {{< katex >}} \tan(10^{100}) {{< /katex >}} is effectively uncomputable on most computers. The same tiny perturbations also change the derivative of \\( \tan x \\) arbitrarily, so there is no point in computing the Jacobian beyond noting that it is not small. (The book points to "Lucky Numbers" in Feynman's *Surely You're Joking, Mr. Feynman* for a story that hinges on this.)

### Example 12.5: polynomial rootfinding

Finding the roots of a polynomial from its coefficients is the classic ill-conditioned problem. Take {{< katex >}} x^2 - 2x + 1 = (x - 1)^2 {{< /katex >}}, with a double root at \\( x = 1 \\). A small change in the coefficients can produce a much larger change in the roots:

{{< katex display >}}
x^2 - 2x + 0.9999 = (x - 0.99)(x - 1.01).
{{< /katex >}}

A coefficient change of {{< katex >}} 10^{-4} {{< /katex >}} moved the roots by {{< katex >}} 10^{-2} {{< /katex >}}. In general the roots here move like the *square root* of the coefficient perturbation, so the Jacobian is infinite (the problem is not differentiable) and \\( \kappa = \infty \\).

Rootfinding is typically ill-conditioned even without multiple roots. If the \\( i \\)th coefficient {{< katex >}} a_i {{< /katex >}} of \\( p(x) \\) is perturbed by an infinitesimal {{< katex >}} \delta a_i {{< /katex >}}, the \\( j \\)th root {{< katex >}} x_j {{< /katex >}} moves by {{< katex >}} \delta x_j = -(\delta a_i)\, x_j^i / p'(x_j) {{< /katex >}}. (To see this, differentiate {{< katex >}} p(x_j) = 0 {{< /katex >}}: {{< katex >}} p'(x_j)\, \delta x_j + (\delta a_i)\, x_j^i = 0 {{< /katex >}}.) The condition number of {{< katex >}} x_j {{< /katex >}} with respect to perturbations of the single coefficient {{< katex >}} a_i {{< /katex >}} is therefore

{{< katex display >}}
\kappa = \frac{|\delta x_j|}{|x_j|} \bigg/ \frac{|\delta a_i|}{|a_i|} = \frac{|a_i x_j^{i-1}|}{|p'(x_j)|}. \tag{12.7}
{{< /katex >}}

This number is often very large. The standard example is the "Wilkinson polynomial"

{{< katex display >}}
p(x) = \prod_{i=1}^{20} (x - i) = a_0 + a_1 x + \cdots + a_{19} x^{19} + x^{20}. \tag{12.8}
{{< /katex >}}

Its most sensitive root is \\( x = 15 \\), and that root is most sensitive to the coefficient {{< katex >}} a_{15} \approx 1.67 \times 10^9 {{< /katex >}}. Since {{< katex >}} |p'(15)| = 14!\, 5! {{< /katex >}}, the condition number is

{{< katex display >}}
\kappa \approx \frac{1.67 \times 10^9 \cdot 15^{14}}{5!\, 14!} \approx 5.1 \times 10^{13}.
{{< /katex >}}

Figure 12.1 shows this graphically. The 20 roots of (12.8) are plotted on the real axis, together with the roots of 100 randomly perturbed polynomials whose coefficients are {{< katex >}} \tilde{a}_k = a_k (1 + 10^{-10} r_k) {{< /katex >}} with {{< katex >}} r_k {{< /katex >}} drawn from the standard normal distribution.

<p align="center"> <img alt="Figure 12.1: roots of the Wilkinson polynomial on the real axis and the cloud of roots of 100 perturbed polynomials in the complex plane" src="/r/img/amath584/fig12-1-wilkinson.svg" /> </p>

<p align="center"><em>Figure 12.1. Large dots: the roots {{< katex >}} 1, \ldots, 20 {{< /katex >}} of (12.8). Small dots: the roots, in the complex plane, of 100 polynomials whose coefficients are perturbed by relative amounts of order {{< katex >}} 10^{-10} {{< /katex >}}.</em></p>

Relative perturbations of size {{< katex >}} 10^{-10} {{< /katex >}} leave the smallest roots essentially in place, but from about the sixth root upward the roots scatter far off the real axis into the complex plane, forming a cloud whose imaginary parts reach several units.

### Example 12.6: eigenvalues of a nonsymmetric matrix

Computing the eigenvalues of a nonsymmetric matrix is also often ill-conditioned. Compare

{{< katex display >}}
\begin{bmatrix} 1 & 1000 \\ 0 & 1 \end{bmatrix}, \qquad \begin{bmatrix} 1 & 1000 \\ 0.001 & 1 \end{bmatrix},
{{< /katex >}}

whose eigenvalues are {{< katex >}} \{1, 1\} {{< /katex >}} and {{< katex >}} \{0, 2\} {{< /katex >}} respectively: a perturbation of size {{< katex >}} 10^{-3} {{< /katex >}} in one entry moves the eigenvalues by 1.

If \\( A \\) is symmetric (more generally, normal), its eigenvalues are well-conditioned. One can show that if \\( \lambda \\) and \\( \lambda + \delta\lambda \\) are corresponding eigenvalues of \\( A \\) and \\( A + \delta A \\), then {{< katex >}} |\delta\lambda| \le \|\delta A\|_2 {{< /katex >}}, with equality if \\( \delta A \\) is a multiple of the identity (Exercise 26.3). So with perturbations measured in the 2-norm, the symmetric eigenvalue problem has absolute condition number {{< katex >}} \hat{\kappa} = 1 {{< /katex >}} and relative condition number {{< katex >}} \kappa = \|A\|_2 / |\lambda| {{< /katex >}}.

## Condition of Matrix-Vector Multiplication

Now for one of the fundamental condition numbers of numerical linear algebra. Fix {{< katex >}} A \in \mathbb{C}^{m \times n} {{< /katex >}} and consider the problem of computing \\( Ax \\) from the input \\( x \\). We perturb \\( x \\) but not \\( A \\). Straight from the definition (12.5), with {{< katex >}} \|\cdot\| {{< /katex >}} any vector norm and its induced matrix norm,

{{< katex display >}}
\kappa = \sup_{\delta x} \left( \frac{\|A(x + \delta x) - Ax\|}{\|Ax\|} \bigg/ \frac{\|\delta x\|}{\|x\|} \right) = \sup_{\delta x} \frac{\|A\, \delta x\|}{\|\delta x\|} \bigg/ \frac{\|Ax\|}{\|x\|},
{{< /katex >}}

that is,

{{< katex display >}}
\kappa = \|A\| \frac{\|x\|}{\|Ax\|} \tag{12.9}
{{< /katex >}}

(a special case of (12.6), since the Jacobian of \\( x \mapsto Ax \\) is \\( A \\)). This formula is exact, and depends on both \\( A \\) and \\( x \\).

Now suppose \\( A \\) is square and nonsingular. Since {{< katex >}} x = A^{-1}(Ax) {{< /katex >}}, we have {{< katex >}} \|x\| / \|Ax\| \le \|A^{-1}\| {{< /katex >}}, which loosens (12.9) to a bound that does not depend on \\( x \\):

{{< katex display >}}
\kappa \le \|A\| \|A^{-1}\|. \tag{12.10}
{{< /katex >}}

Equivalently,

{{< katex display >}}
\kappa = \alpha \|A\| \|A^{-1}\| \tag{12.11}
{{< /katex >}}

with

{{< katex display >}}
\alpha = \frac{\|x\|}{\|Ax\|} \bigg/ \|A^{-1}\|. \tag{12.12}
{{< /katex >}}

For some \\( x \\) we get \\( \alpha = 1 \\) and hence {{< katex >}} \kappa = \|A\| \|A^{-1}\| {{< /katex >}}. In the 2-norm this happens whenever \\( x \\) is a multiple of a minimal right singular vector of \\( A \\) (the direction \\( A \\) shrinks the most).

\\( A \\) does not actually have to be square. If {{< katex >}} A \in \mathbb{C}^{m \times n} {{< /katex >}} with \\( m \ge n \\) has full rank, (12.10)–(12.12) hold with {{< katex >}} A^{-1} {{< /katex >}} replaced by the pseudoinverse {{< katex >}} A^+ {{< /katex >}} of (11.11).

The inverse problem, computing {{< katex >}} A^{-1} b {{< /katex >}} from \\( b \\) for a given \\( A \\), is mathematically the same problem with \\( A \\) replaced by {{< katex >}} A^{-1} {{< /katex >}}. So both directions are already covered:

> **Theorem 12.1**
>
> Let {{< katex >}} A \in \mathbb{C}^{m \times m} {{< /katex >}} be nonsingular and consider the equation \\( Ax = b \\). The problem of computing \\( b \\), given \\( x \\), has condition number
>
> {{< katex display >}} \kappa = \|A\| \frac{\|x\|}{\|b\|} \le \|A\| \|A^{-1}\| \tag{12.13} {{< /katex >}}
>
> with respect to perturbations of \\( x \\). The problem of computing \\( x \\), given \\( b \\), has condition number
>
> {{< katex display >}} \kappa = \|A^{-1}\| \frac{\|b\|}{\|x\|} \le \|A\| \|A^{-1}\| \tag{12.14} {{< /katex >}}
>
> with respect to perturbations of \\( b \\). If {{< katex >}} \|\cdot\| = \|\cdot\|_2 {{< /katex >}}, then equality holds in (12.13) if \\( x \\) is a multiple of a right singular vector of \\( A \\) corresponding to the minimal singular value {{< katex >}} \sigma_m {{< /katex >}}, and equality holds in (12.14) if \\( b \\) is a multiple of a left singular vector of \\( A \\) corresponding to the maximal singular value {{< katex >}} \sigma_1 {{< /katex >}}.

> **Proof**
>
> (12.13) is (12.9) and (12.10) with \\( b = Ax \\). (12.14) is the same result applied to {{< katex >}} A^{-1} {{< /katex >}} in place of \\( A \\), with the roles of \\( x \\) and \\( b \\) exchanged. For the equality cases in the 2-norm: if {{< katex >}} x = v_m {{< /katex >}} then {{< katex >}} \|x\|/\|Ax\| = 1/\sigma_m = \|A^{-1}\|_2 {{< /katex >}}; if {{< katex >}} b = u_1 {{< /katex >}} then {{< katex >}} \|b\|/\|A^{-1}b\| = \sigma_1 = \|A\|_2 {{< /katex >}}.

## Condition Number of a Matrix

The product {{< katex >}} \|A\| \|A^{-1}\| {{< /katex >}} appears so often that it gets its own name: the *condition number of \\( A \\)* (relative to the norm {{< katex >}} \|\cdot\| {{< /katex >}}), written \\( \kappa(A) \\):

{{< katex display >}}
\kappa(A) = \|A\| \|A^{-1}\|. \tag{12.15}
{{< /katex >}}

Here "condition number" is attached to a matrix rather than to a problem. If \\( \kappa(A) \\) is small, \\( A \\) is called *well-conditioned*; if it is large, \\( A \\) is *ill-conditioned*. For singular \\( A \\) it is customary to write \\( \kappa(A) = \infty \\).

In the 2-norm, {{< katex >}} \|A\| = \sigma_1 {{< /katex >}} and {{< katex >}} \|A^{-1}\| = 1/\sigma_m {{< /katex >}}, so

{{< katex display >}}
\kappa(A) = \frac{\sigma_1}{\sigma_m} \tag{12.16}
{{< /katex >}}

and this is the formula generally used to compute 2-norm condition numbers. Geometrically, {{< katex >}} \sigma_1 / \sigma_m {{< /katex >}} is the eccentricity of the hyperellipse that is the image of the unit sphere of {{< katex >}} \mathbb{C}^m {{< /katex >}} under \\( A \\) (Figure 4.1): the ratio of its longest to its shortest semiaxis.

For a rectangular {{< katex >}} A \in \mathbb{C}^{m \times n} {{< /katex >}} of full rank, \\( m \ge n \\), the condition number is defined through the pseudoinverse: {{< katex >}} \kappa(A) = \|A\| \|A^+\| {{< /katex >}}. Because {{< katex >}} A^+ {{< /katex >}} comes from least squares, this is most useful in the 2-norm, where

{{< katex display >}}
\kappa(A) = \frac{\sigma_1}{\sigma_n}. \tag{12.17}
{{< /katex >}}

## Condition of a System of Equations

In Theorem 12.1 we fixed \\( A \\) and perturbed \\( x \\) or \\( b \\). What if we perturb \\( A \\)? Hold \\( b \\) fixed and consider the problem {{< katex >}} A \mapsto x = A^{-1} b {{< /katex >}} when \\( A \\) is perturbed by an infinitesimal \\( \delta A \\). Then \\( x \\) changes by an infinitesimal \\( \delta x \\) with

{{< katex display >}}
(A + \delta A)(x + \delta x) = b.
{{< /katex >}}

Using \\( Ax = b \\) and dropping the doubly infinitesimal term {{< katex >}} (\delta A)(\delta x) {{< /katex >}} leaves {{< katex >}} (\delta A) x + A (\delta x) = 0 {{< /katex >}}, i.e. {{< katex >}} \delta x = -A^{-1} (\delta A) x {{< /katex >}}. Taking norms, {{< katex >}} \|\delta x\| \le \|A^{-1}\| \|\delta A\| \|x\| {{< /katex >}}, or equivalently

{{< katex display >}}
\frac{\|\delta x\|}{\|x\|} \bigg/ \frac{\|\delta A\|}{\|A\|} \le \|A^{-1}\| \|A\| = \kappa(A).
{{< /katex >}}

Equality holds whenever \\( \delta A \\) is such that

{{< katex display >}}
\|A^{-1} (\delta A) x\| = \|A^{-1}\| \|\delta A\| \|x\|,
{{< /katex >}}

and it can be shown using dual norms (Exercise 3.6) that such a \\( \delta A \\) exists for any \\( A \\), \\( b \\), and norm {{< katex >}} \|\cdot\| {{< /katex >}}. So the bound is attained, and we have:

> **Theorem 12.2**
>
> Let \\( b \\) be fixed and consider the problem of computing {{< katex >}} x = A^{-1} b {{< /katex >}}, where \\( A \\) is square and nonsingular. The condition number of this problem with respect to perturbations in \\( A \\) is
>
> {{< katex display >}} \kappa = \|A\| \|A^{-1}\| = \kappa(A). \tag{12.18} {{< /katex >}}

Theorems 12.1 and 12.2 are fundamental because they determine how accurately systems of equations can be solved. The rule of thumb: if \\( Ax = b \\) involves an ill-conditioned \\( A \\), expect to "lose {{< katex >}} \log_{10} \kappa(A) {{< /katex >}} digits" in computing the solution, except in very special circumstances. The analogous results for least squares problems are in Lecture 18.
