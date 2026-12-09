---
title: "Stability of Back Substitution"
weight: 170
---

# Stability of Back Substitution

Solving a triangular system is one of the easiest problems in numerical linear algebra. The standard algorithm is successive substitution, called back substitution when the system is upper-triangular. We prove in full detail that it is backward stable, and this time the bounds on the rounding errors are quantitative, with no "{{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}}" hiding the constants.

## Triangular Systems

A general system \\( Ax = b \\) can be reduced to an upper-triangular system \\( Rx = y \\) by QR factorization. Lower- and upper-triangular systems also come up in Gaussian elimination, Cholesky factorization, and many other computations. They are solved by successive substitution: *forward substitution* for a lower-triangular system, *back substitution* for an upper-triangular one. The two are mathematically identical; we treat back substitution.

We want to solve \\( Rx = b \\), that is,

{{< katex display >}}
\begin{bmatrix}
r_{11} & r_{12} & \cdots & r_{1m} \\
 & r_{22} & & \vdots \\
 & & \ddots & \vdots \\
 & & & r_{mm}
\end{bmatrix}
\begin{bmatrix} x_1 \\ x_2 \\ \vdots \\ x_m \end{bmatrix}
=
\begin{bmatrix} b_1 \\ b_2 \\ \vdots \\ b_m \end{bmatrix},
\tag{17.1}
{{< /katex >}}

where {{< katex >}} b \in \mathbb{C}^m {{< /katex >}} and {{< katex >}} R \in \mathbb{C}^{m \times m} {{< /katex >}}, nonsingular and upper-triangular, are given, and {{< katex >}} x \in \mathbb{C}^m {{< /katex >}} is unknown. We solve for the components of \\( x \\) one at a time, starting with {{< katex >}} x_m {{< /katex >}} and ending with {{< katex >}} x_1 {{< /katex >}}. For the analysis below it is convenient to write the algorithm as a list of formulas instead of a loop.

```pseudocode
\begin{algorithm}
\caption{Algorithm 17.1: Back Substitution}
\begin{algorithmic}
\State $x_m = b_m / r_{mm}$
\State $x_{m-1} = (b_{m-1} - x_m r_{m-1,m}) / r_{m-1,m-1}$
\State $x_{m-2} = (b_{m-2} - x_{m-1} r_{m-2,m-1} - x_m r_{m-2,m}) / r_{m-2,m-2}$
\State $\quad \vdots$
\State $x_j = \left( b_j - \sum_{k=j+1}^{m} x_k r_{jk} \right) / r_{jj}$
\end{algorithmic}
\end{algorithm}
```

The structure is triangular, with one subtraction and one multiplication at each position, so the operation count is twice the area of an \\( m \times m \\) triangle:

{{< katex display >}}
\text{Work for back substitution:} \quad \sim m^2 \text{ flops}. \tag{17.2}
{{< /katex >}}

## Backward Stability Theorem

In Lecture 16, back substitution was one of the three steps in solving \\( Ax = b \\) by QR factorization, and (16.3)-(16.5) asserted without proof that each step is backward stable. Here we fill one of those gaps by deriving a bound that implies (16.5). The argument shows how backward stability proofs are organized, and it is the only such proof the book gives in complete detail.

One detail of Algorithm 17.1 is not fixed by the formulas as written: the order of the subtractions. We decide, arbitrarily, that the subtractions inside the parentheses are carried out from left to right. (Other orders are also stable; only the details of the estimates change.)

> **Theorem 17.1**
>
> Let Algorithm 17.1 be applied to a problem (17.1) consisting of floating point numbers on a computer satisfying (13.7). This algorithm is backward stable in the sense that the computed solution {{< katex >}} \tilde{x} \in \mathbb{C}^m {{< /katex >}} satisfies
>
> {{< katex display >}}
(R + \delta R) \tilde{x} = b \tag{17.3}
{{< /katex >}}
>
> for some upper-triangular {{< katex >}} \delta R \in \mathbb{C}^{m \times m} {{< /katex >}} with
>
> {{< katex display >}}
\frac{\|\delta R\|}{\|R\|} = O(\epsilon_{\text{machine}}). \tag{17.4}
{{< /katex >}}
>
> Specifically, for each \\( i, j \\),
>
> {{< katex display >}}
\frac{|\delta r_{ij}|}{|r_{ij}|} \le m \epsilon_{\text{machine}} + O(\epsilon_{\text{machine}}^2). \tag{17.5}
{{< /katex >}}

In (17.5), and throughout, we keep the convention of (14.12): if a denominator is zero, the numerator is implicitly asserted to be zero too (for all sufficiently small {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}}).

The proof goes case by case in the dimension: \\( m = 1 \\), \\( m = 2 \\), \\( m = 3 \\), then the general pattern.

Notation: following Lecture 13, circled symbols denote floating point operations, {{< katex >}} \oplus, \ominus, \otimes {{< /katex >}} for addition, subtraction, multiplication, and {{< katex >}} \oslash {{< /katex >}} for division (the book prints a circled ÷ sign). The axiom (13.7) says each computes the exact result times a factor \\( 1 + \epsilon \\) with {{< katex >}} |\epsilon| \le \epsilon_{\text{machine}} {{< /katex >}}.

## m = 1

By (17.3), the task is to express every floating point error as a perturbation of the input \\( R \\). Start with \\( R \\) of dimension \\( 1 \times 1 \\), where back substitution is a single step:

{{< katex display >}}
\tilde{x}_1 = b_1 \oslash r_{11}.
{{< /katex >}}

The axiom (13.7) for division says the computed result is close to correct:

{{< katex display >}}
\tilde{x}_1 = \frac{b_1}{r_{11}} (1 + \epsilon_1), \qquad |\epsilon_1| \le \epsilon_{\text{machine}}.
{{< /katex >}}

We want the error to look like a perturbation of \\( R \\) instead. Set {{< katex >}} \epsilon_1' = -\epsilon_1 / (1 + \epsilon_1) {{< /katex >}}, and the formula becomes

{{< katex display >}}
\tilde{x}_1 = \frac{b_1}{r_{11} (1 + \epsilon_1')}, \qquad |\epsilon_1'| \le \epsilon_{\text{machine}} + O(\epsilon_{\text{machine}}^2). \tag{17.6}
{{< /katex >}}

Here {{< katex >}} \epsilon_1' {{< /katex >}} equals {{< katex >}} -\epsilon_1 {{< /katex >}} plus a term of order {{< katex >}} \epsilon_1^2 {{< /katex >}}. This is the basic move of the whole proof: a small relative perturbation can be moved freely between numerator and denominator, and the result changes only by terms of order {{< katex >}} \epsilon_{\text{machine}}^2 {{< /katex >}} (Exercise 14.2(b)).

In (17.6) the equality is exact and the division is mathematical, not floating point. It says that \\( 1 \times 1 \\) back substitution is backward stable: {{< katex >}} \tilde{x}_1 {{< /katex >}} is the exact solution of the perturbed problem

{{< katex display >}}
(r_{11} + \delta r_{11}) \tilde{x}_1 = b_1,
{{< /katex >}}

with {{< katex >}} \delta r_{11} = \epsilon_1' r_{11} {{< /katex >}}; hence

{{< katex display >}}
\frac{|\delta r_{11}|}{|r_{11}|} \le \epsilon_{\text{machine}} + O(\epsilon_{\text{machine}}^2).
{{< /katex >}}

## m = 2

Now take upper-triangular {{< katex >}} R \in \mathbb{C}^{2 \times 2} {{< /katex >}} and {{< katex >}} b \in \mathbb{C}^2 {{< /katex >}}. Computing {{< katex >}} \tilde{x} \in \mathbb{C}^2 {{< /katex >}} takes two steps. The first is the same as the \\( 1 \times 1 \\) case:

{{< katex display >}}
\tilde{x}_2 = b_2 \oslash r_{22} = \frac{b_2}{r_{22} (1 + \epsilon_1)}, \qquad |\epsilon_1| \le \epsilon_{\text{machine}} + O(\epsilon_{\text{machine}}^2). \tag{17.7}
{{< /katex >}}

The second step is

{{< katex display >}}
\tilde{x}_1 = (b_1 \ominus (\tilde{x}_2 \otimes r_{12})) \oslash r_{11}.
{{< /katex >}}

We must express the errors in these three floating point operations as perturbations of the entries {{< katex >}} r_{ij} {{< /katex >}}.

The multiplication is easy. Apply (13.7) directly and read the error as a perturbation of {{< katex >}} r_{12} {{< /katex >}}:

{{< katex display >}}
\tilde{x}_1 = (b_1 \ominus \tilde{x}_2 r_{12} (1 + \epsilon_2)) \oslash r_{11}, \qquad |\epsilon_2| \le \epsilon_{\text{machine}}.
{{< /katex >}}

The subtraction and division are subtler. First write them with exact mathematics according to (13.7):

{{< katex display >}}
\tilde{x}_1 = (b_1 - \tilde{x}_2 r_{12} (1 + \epsilon_2))(1 + \epsilon_3) \oslash r_{11} \tag{17.8}
{{< /katex >}}

{{< katex display >}}
\phantom{\tilde{x}_1} = \frac{(b_1 - \tilde{x}_2 r_{12} (1 + \epsilon_2))(1 + \epsilon_3)}{r_{11}} (1 + \epsilon_4). \tag{17.9}
{{< /katex >}}

Here (13.7) guarantees {{< katex >}} |\epsilon_3|, |\epsilon_4| \le \epsilon_{\text{machine}} {{< /katex >}}. Now shift the {{< katex >}} \epsilon_3 {{< /katex >}} and {{< katex >}} \epsilon_4 {{< /katex >}} factors from the numerator to the denominator as before:

{{< katex display >}}
\tilde{x}_1 = \frac{b_1 - \tilde{x}_2 r_{12} (1 + \epsilon_2)}{r_{11} (1 + \epsilon_3')(1 + \epsilon_4')},
{{< /katex >}}

with {{< katex >}} |\epsilon_3'|, |\epsilon_4'| \le \epsilon_{\text{machine}} + O(\epsilon_{\text{machine}}^2) {{< /katex >}}, or equivalently

{{< katex display >}}
\tilde{x}_1 = \frac{b_1 - \tilde{x}_2 r_{12} (1 + \epsilon_2)}{r_{11} (1 + 2\epsilon_5)}, \tag{17.10}
{{< /katex >}}

with {{< katex >}} |\epsilon_5| \le \epsilon_{\text{machine}} + O(\epsilon_{\text{machine}}^2) {{< /katex >}}. This says {{< katex >}} \tilde{x}_1 {{< /katex >}} would be exactly correct if {{< katex >}} r_{22} {{< /katex >}}, {{< katex >}} r_{12} {{< /katex >}}, and {{< katex >}} r_{11} {{< /katex >}} were perturbed by factors {{< katex >}} (1 + \epsilon_1) {{< /katex >}}, {{< katex >}} (1 + \epsilon_2) {{< /katex >}}, and {{< katex >}} (1 + 2\epsilon_5) {{< /katex >}}, respectively. In summary,

{{< katex display >}}
(R + \delta R) \tilde{x} = b,
{{< /katex >}}

where the entries {{< katex >}} \delta r_{ij} {{< /katex >}} of \\( \delta R \\) satisfy

{{< katex display >}}
\begin{bmatrix}
|\delta r_{11}| / |r_{11}| & |\delta r_{12}| / |r_{12}| \\
 & |\delta r_{22}| / |r_{22}|
\end{bmatrix}
=
\begin{bmatrix}
2 |\epsilon_5| & |\epsilon_2| \\
 & |\epsilon_1|
\end{bmatrix}
\le
\begin{bmatrix}
2 & 1 \\
 & 1
\end{bmatrix}
\epsilon_{\text{machine}} + O(\epsilon_{\text{machine}}^2).
{{< /katex >}}

(The "\\( \le \\)" here and in similar results below is entrywise.) This guarantees {{< katex >}} \|\delta R\| / \|R\| = O(\epsilon_{\text{machine}}) {{< /katex >}} in any matrix norm, so \\( 2 \times 2 \\) back substitution is backward stable.

## m = 3

The \\( 3 \times 3 \\) case contains all the reasoning needed for the general case. The first two steps are as before:

{{< katex display >}}
\tilde{x}_3 = b_3 \oslash r_{33} = \frac{b_3}{r_{33} (1 + \epsilon_1)}, \tag{17.11}
{{< /katex >}}

{{< katex display >}}
\tilde{x}_2 = (b_2 \ominus (\tilde{x}_3 \otimes r_{23})) \oslash r_{22} = \frac{b_2 - \tilde{x}_3 r_{23} (1 + \epsilon_2)}{r_{22} (1 + 2\epsilon_3)}, \tag{17.12}
{{< /katex >}}

where

{{< katex display >}}
\begin{bmatrix}
2 |\epsilon_3| & |\epsilon_2| \\
 & |\epsilon_1|
\end{bmatrix}
\le
\begin{bmatrix}
2 & 1 \\
 & 1
\end{bmatrix}
\epsilon_{\text{machine}} + O(\epsilon_{\text{machine}}^2).
{{< /katex >}}

The third step is the computation

{{< katex display >}}
\tilde{x}_1 = \left[ (b_1 \ominus (\tilde{x}_2 \otimes r_{12})) \ominus (\tilde{x}_3 \otimes r_{13}) \right] \oslash r_{11}. \tag{17.13}
{{< /katex >}}

Convert the two {{< katex >}} \otimes {{< /katex >}} operations to mathematical multiplications by introducing perturbations {{< katex >}} \epsilon_4 {{< /katex >}} and {{< katex >}} \epsilon_5 {{< /katex >}}:

{{< katex display >}}
\tilde{x}_1 = \left[ (b_1 \ominus \tilde{x}_2 r_{12} (1 + \epsilon_4)) \ominus \tilde{x}_3 r_{13} (1 + \epsilon_5) \right] \oslash r_{11}.
{{< /katex >}}

Convert the {{< katex >}} \ominus {{< /katex >}} operations to mathematical subtractions with {{< katex >}} \epsilon_6 {{< /katex >}} and {{< katex >}} \epsilon_7 {{< /katex >}}:

{{< katex display >}}
\tilde{x}_1 = \left[ (b_1 - \tilde{x}_2 r_{12} (1 + \epsilon_4))(1 + \epsilon_6) - \tilde{x}_3 r_{13} (1 + \epsilon_5) \right] (1 + \epsilon_7) \oslash r_{11}.
{{< /katex >}}

Finally eliminate the {{< katex >}} \oslash {{< /katex >}} using {{< katex >}} \epsilon_8 {{< /katex >}}, immediately replacing it by {{< katex >}} \epsilon_8' {{< /katex >}} with {{< katex >}} |\epsilon_8'| \le \epsilon_{\text{machine}} + O(\epsilon_{\text{machine}}^2) {{< /katex >}} in the denominator:

{{< katex display >}}
\tilde{x}_1 = \frac{\left[ (b_1 - \tilde{x}_2 r_{12} (1 + \epsilon_4))(1 + \epsilon_6) - \tilde{x}_3 r_{13} (1 + \epsilon_5) \right] (1 + \epsilon_7)}{r_{11} (1 + \epsilon_8')}.
{{< /katex >}}

Everything is now in the form we want except the factors involving {{< katex >}} \epsilon_6 {{< /katex >}} and {{< katex >}} \epsilon_7 {{< /katex >}}, which came from the subtractions. If we multiplied them out they would perturb {{< katex >}} b_1 {{< /katex >}}, and our aim is to perturb only the entries {{< katex >}} r_{ij} {{< /katex >}}.

- The {{< katex >}} \epsilon_7 {{< /katex >}} factor multiplies the whole numerator, so it is handled as usual: change it to {{< katex >}} \epsilon_7' {{< /katex >}} and move it to the denominator.
- The {{< katex >}} \epsilon_6 {{< /katex >}} factor multiplies only part of the numerator, and needs a new trick. We move it to the denominator too, but to keep the equality valid we must compensate by putting the new factor {{< katex >}} (1 + \epsilon_6') {{< /katex >}} on the {{< katex >}} r_{13} {{< /katex >}} term as well.

Thus

{{< katex display >}}
\tilde{x}_1 = \frac{b_1 - \tilde{x}_2 r_{12} (1 + \epsilon_4) - \tilde{x}_3 r_{13} (1 + \epsilon_5)(1 + \epsilon_6')}{r_{11} (1 + \epsilon_6')(1 + \epsilon_7')(1 + \epsilon_8')}.
{{< /katex >}}

Now {{< katex >}} r_{13} {{< /katex >}} carries two perturbations of size at most {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} and {{< katex >}} r_{11} {{< /katex >}} carries three, and every error in the computation has been expressed as a perturbation of an entry of \\( R \\). In summary,

{{< katex display >}}
(R + \delta R) \tilde{x} = b,
{{< /katex >}}

where the entries {{< katex >}} \delta r_{ij} {{< /katex >}} satisfy

{{< katex display >}}
\begin{bmatrix}
|\delta r_{11}| / |r_{11}| & |\delta r_{12}| / |r_{12}| & |\delta r_{13}| / |r_{13}| \\
 & |\delta r_{22}| / |r_{22}| & |\delta r_{23}| / |r_{23}| \\
 & & |\delta r_{33}| / |r_{33}|
\end{bmatrix}
\le
\begin{bmatrix}
3 & 1 & 2 \\
 & 2 & 1 \\
 & & 1
\end{bmatrix}
\epsilon_{\text{machine}} + O(\epsilon_{\text{machine}}^2).
{{< /katex >}}

## General m

Higher dimensions work the same way. In the \\( 5 \times 5 \\) case, for example, we get the componentwise bound

{{< katex display >}}
\frac{|\delta R|}{|R|} \le
\begin{bmatrix}
5 & 1 & 2 & 3 & 4 \\
 & 4 & 1 & 2 & 3 \\
 & & 3 & 1 & 2 \\
 & & & 2 & 1 \\
 & & & & 1
\end{bmatrix}
\epsilon_{\text{machine}} + O(\epsilon_{\text{machine}}^2). \tag{17.14}
{{< /katex >}}

The entries of this matrix are the sum of three contributions, one per type of operation.

The multiplications {{< katex >}} \tilde{x}_k r_{jk} {{< /katex >}} each perturb the entry {{< katex >}} r_{jk} {{< /katex >}} they involve, giving {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} perturbations in the pattern

{{< katex display >}}
\otimes : \quad
\begin{bmatrix}
0 & 1 & 1 & 1 & 1 \\
 & 0 & 1 & 1 & 1 \\
 & & 0 & 1 & 1 \\
 & & & 0 & 1 \\
 & & & & 0
\end{bmatrix}. \tag{17.15}
{{< /katex >}}

The divisions by {{< katex >}} r_{kk} {{< /katex >}} each perturb one diagonal entry:

{{< katex display >}}
\oslash : \quad
\begin{bmatrix}
1 & & & & \\
 & 1 & & & \\
 & & 1 & & \\
 & & & 1 & \\
 & & & & 1
\end{bmatrix}. \tag{17.16}
{{< /katex >}}

The subtractions also occur in the pattern (17.15), one per off-diagonal entry. Because we subtract from left to right, each subtraction introduces a perturbation on the diagonal entry of its row and at each position to its right in that row (the compensation trick used for {{< katex >}} \epsilon_6 {{< /katex >}} above). This adds up to

{{< katex display >}}
\ominus : \quad
\begin{bmatrix}
4 & 0 & 1 & 2 & 3 \\
 & 3 & 0 & 1 & 2 \\
 & & 2 & 0 & 1 \\
 & & & 1 & 0 \\
 & & & & 0
\end{bmatrix}. \tag{17.17}
{{< /katex >}}

Adding (17.15), (17.16), and (17.17) gives (17.14). The largest entry is \\( m \\), in the top-left corner, which is the bound (17.5). This completes the proof of Theorem 17.1.

## Remarks

**This is what backward error analysis looks like in general.** The only raw ingredient is the floating point axiom (13.7), which says each operation {{< katex >}} \oplus, \ominus, \otimes, \oslash {{< /katex >}} (and sometimes a floating point square root) introduces a small relative error. We apply the axiom repeatedly and carefully, reinterpreting each error made during the calculation as an error in the initial data. Perturbations of order {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} are composed additively and moved freely between numerators and denominators, since the difference is of order {{< katex >}} \epsilon_{\text{machine}}^2 {{< /katex >}}.

**The bound is not unique.** More than one error bound can be derived for a given algorithm. Here we could have perturbed {{< katex >}} b_j {{< /katex >}} as well as {{< katex >}} r_{ij} {{< /katex >}}, which would have avoided the trickery behind (17.17). But a result in which only \\( R \\) is perturbed is appealingly clean.

**Componentwise versus normwise.** The bound (17.5) is a *componentwise* backward error bound: each entry {{< katex >}} r_{ij} {{< /katex >}} is perturbed by an amount small relative to itself, not merely relative to the norm of \\( R \\). In particular, if {{< katex >}} r_{ij} = 0 {{< /katex >}} that entry is not perturbed at all, so \\( \delta R \\) has the same sparsity pattern as \\( R \\). Some algorithms satisfy componentwise backward error estimates and some do not; for the latter we settle for a weaker *normwise* estimate like (17.4). Early error analysis (the decades after the Second World War) was mostly normwise; more recently there has been a shift toward componentwise analysis, since those results are sharper and algorithms satisfying them are less sensitive to the scaling of variables. The book does not pursue this further.

**Why keep the crude {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}} statements?** Given quantitative bounds like (17.5) and (17.14), why state results like (17.4) at all? Because quantitative bounds must carry factors such as {{< katex >}} \sqrt{m} {{< /katex >}} or \\( m \\), and these are norm-dependent, hard to remember, and often pessimistic in practice anyway because of statistical cancellation. Expressing results as {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}} avoids these complications, and it is the form in which numerical analysts actually remember them.
