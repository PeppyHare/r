---
title: "More on Stability"
weight: 150
---

# More on Stability

We look at examples of stable and unstable algorithms, then at the idea that ties conditioning and stability together: backward error analysis.

## Stability of Floating Point Arithmetic

The four simplest computational problems are \\( +, -, \times, ÷ \\), and the obvious algorithms for them are the machine operations \\( \oplus, \ominus, \otimes, \oslash \\). The axioms (13.5) and (13.7) imply that all four of these algorithms are backward stable.

We show it for subtraction, the operation we would most expect to cause trouble (Example 12.3). The data space \\( X \\) is {{< katex >}} \mathbb{C}^2 {{< /katex >}} and the solution space \\( Y \\) is \\( \mathbb{C} \\). By Theorem 14.1 we do not need to specify the norms.

For data {{< katex >}} x = (x_1, x_2)^* \in X {{< /katex >}}, the problem is {{< katex >}} f(x_1, x_2) = x_1 - x_2 {{< /katex >}} and the algorithm is

{{< katex display >}}
\tilde{f}(x_1, x_2) = \mathrm{fl}(x_1) \ominus \mathrm{fl}(x_2):
{{< /katex >}}

first round {{< katex >}} x_1 {{< /katex >}} and {{< katex >}} x_2 {{< /katex >}} to floating point, then apply \\( \ominus \\). By (13.5),

{{< katex display >}}
\mathrm{fl}(x_1) = x_1 (1 + \epsilon_1), \qquad \mathrm{fl}(x_2) = x_2 (1 + \epsilon_2)
{{< /katex >}}

for some {{< katex >}} |\epsilon_1|, |\epsilon_2| \le \epsilon_{\text{machine}} {{< /katex >}}. By (13.7),

{{< katex display >}}
\mathrm{fl}(x_1) \ominus \mathrm{fl}(x_2) = (\mathrm{fl}(x_1) - \mathrm{fl}(x_2))(1 + \epsilon_3)
{{< /katex >}}

for some {{< katex >}} |\epsilon_3| \le \epsilon_{\text{machine}} {{< /katex >}}. Combining,

{{< katex display >}}
\begin{aligned}
\mathrm{fl}(x_1) \ominus \mathrm{fl}(x_2) &= [x_1 (1 + \epsilon_1) - x_2 (1 + \epsilon_2)](1 + \epsilon_3) \\
&= x_1 (1 + \epsilon_1)(1 + \epsilon_3) - x_2 (1 + \epsilon_2)(1 + \epsilon_3) \\
&= x_1 (1 + \epsilon_4) - x_2 (1 + \epsilon_5)
\end{aligned}
{{< /katex >}}

for some {{< katex >}} |\epsilon_4|, |\epsilon_5| \le 2\epsilon_{\text{machine}} + O(\epsilon_{\text{machine}}^2) {{< /katex >}} (Exercise 14.2). So the computed result {{< katex >}} \tilde{f}(x) = \mathrm{fl}(x_1) \ominus \mathrm{fl}(x_2) {{< /katex >}} is *exactly* the difference {{< katex >}} \tilde{x}_1 - \tilde{x}_2 {{< /katex >}}, where

{{< katex display >}}
\frac{|\tilde{x}_1 - x_1|}{|x_1|} = O(\epsilon_{\text{machine}}), \qquad \frac{|\tilde{x}_2 - x_2|}{|x_2|} = O(\epsilon_{\text{machine}}),
{{< /katex >}}

and any \\( C > 2 \\) works as the implicit constant. For any choice of norm on {{< katex >}} \mathbb{C}^2 {{< /katex >}} this implies (14.5), so the algorithm is backward stable.

Note what this does and does not say. Subtraction of nearly equal numbers is ill-conditioned, so the computed difference may have a large relative error. But the algorithm is not at fault: it returns the exact difference of slightly perturbed inputs.

## Further Examples

### Example 15.1: inner product

Given {{< katex >}} x, y \in \mathbb{C}^m {{< /katex >}}, compute {{< katex >}} \alpha = x^* y {{< /katex >}}. The obvious algorithm forms the pairwise products {{< katex >}} \overline{x}_i y_i {{< /katex >}} with \\( \otimes \\) and sums them with \\( \oplus \\) to get {{< katex >}} \tilde{\alpha} {{< /katex >}}. This algorithm is **backward stable**; the proof is implicit in Lecture 17.

### Example 15.2: outer product

Now compute the rank-one outer product {{< katex >}} A = x y^* {{< /katex >}} for {{< katex >}} x \in \mathbb{C}^m {{< /katex >}}, {{< katex >}} y \in \mathbb{C}^n {{< /katex >}}. The obvious algorithm computes the \\( mn \\) products {{< katex >}} x_i \overline{y}_j {{< /katex >}} with \\( \otimes \\) and collects them in a matrix {{< katex >}} \tilde{A} {{< /katex >}}. This is **stable but not backward stable**. The computed {{< katex >}} \tilde{A} {{< /katex >}} is very unlikely to have rank exactly 1, so in general it cannot be written as {{< katex >}} (x + \delta x)(y + \delta y)^* {{< /katex >}} for any perturbed data at all.

The general rule: when the dimension of the solution space \\( Y \\) exceeds that of the problem space \\( X \\), backward stability is rare. There are not enough degrees of freedom in the data to account for all the rounding errors in the output.

### Example 15.3: adding one

Compute \\( x + 1 \\) from \\( x \in \mathbb{C} \\) by {{< katex >}} \tilde{f}(x) = \mathrm{fl}(x) \oplus 1 {{< /katex >}}. This is **stable but not backward stable**. For \\( x \approx 0 \\), the addition introduces absolute errors of size {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}}. Relative to the size of \\( x \\) these are unbounded, so they cannot be explained as the effect of small *relative* perturbations of the data. (The constant 1 is part of the problem, not part of the data, so it cannot absorb any of the error.)

So backward stability is a rather special property, a reasonable goal in some settings and not in others. Had the problem been to compute \\( x + y \\) from data \\( x \\) and \\( y \\), the same algorithm would have been backward stable.

### Example 15.4: sin and cos

What should we expect from a program or calculator that computes \\( \sin x \\) or \\( \cos x \\)? Again **stability, not backward stability**.

- For \\( \cos x \\), this follows from \\( \cos 0 \ne 0 \\), by the same argument as in Example 15.3.
- For both functions, backward stability is also ruled out because the derivative vanishes at certain points. Evaluate \\( f(x) = \sin x \\) at {{< katex >}} x = \pi/2 - \delta {{< /katex >}} with {{< katex >}} 0 < \delta \ll 1 {{< /katex >}}, and suppose we are lucky enough to get the exactly correct answer rounded to floating point, {{< katex >}} \tilde{f}(x) = \mathrm{fl}(\sin x) {{< /katex >}}. Since {{< katex >}} f'(x) = \cos x \approx \delta {{< /katex >}}, we have {{< katex >}} \tilde{f}(x) = f(\tilde{x}) {{< /katex >}} for some {{< katex >}} \tilde{x} {{< /katex >}} with

{{< katex display >}}
\tilde{x} - x \approx \frac{\tilde{f}(x) - f(x)}{\delta} = O(\epsilon_{\text{machine}} / \delta).
{{< /katex >}}

Since \\( \delta \\) can be arbitrarily small, this backward error is not {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}}. Even the best possible output fails the backward stability test, because near a critical point a tiny change in the output requires a much larger change in the input.

## An Unstable Algorithm

A more substantial example: computing eigenvalues via the characteristic polynomial.

Since \\( z \\) is an eigenvalue of \\( A \\) if and only if \\( p(z) = 0 \\), where {{< katex >}} p(z) = \det(zI - A) {{< /katex >}} is the characteristic polynomial, the roots of \\( p \\) are the eigenvalues of \\( A \\) (Lecture 24). This suggests the method:

1. Find the coefficients of the characteristic polynomial.
2. Find its roots.

This algorithm is not merely backward unstable but **unstable**, and should not be used. Even when the eigenvalue problem is well-conditioned, it can produce answers with relative errors vastly larger than {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}}.

The instability comes from the rootfinding in step 2. By Example 12.5, finding the roots of a polynomial from its coefficients is generally ill-conditioned. So the small errors made in computing the coefficients in step 1 are amplified in step 2, even if the rootfinding itself is carried out to perfect accuracy. The algorithm has routed a well-conditioned problem through an ill-conditioned intermediate one.

**Example.** Let \\( A = I \\), the \\( 2 \times 2 \\) identity. Its eigenvalues are insensitive to perturbations of the entries, so a stable algorithm should compute them with errors {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}}. The characteristic polynomial algorithm instead produces errors on the order of {{< katex >}} \sqrt{\epsilon_{\text{machine}}} {{< /katex >}}. The characteristic polynomial is {{< katex >}} x^2 - 2x + 1 {{< /katex >}}, exactly as in Example 12.5. The computed coefficients have errors on the order of {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}}, and since the roots of this polynomial move like the square root of a coefficient perturbation, the roots change by order {{< katex >}} \sqrt{\epsilon_{\text{machine}}} {{< /katex >}}. With {{< katex >}} \epsilon_{\text{machine}} = 10^{-16} {{< /katex >}}, the roots of the computed polynomial can differ from the true eigenvalues by about {{< katex >}} 10^{-8} {{< /katex >}}: eight digits lost.

A caveat for anyone trying this. For the \\( 2 \times 2 \\) identity itself there will probably be no errors at all, because the coefficients of {{< katex >}} x^2 - 2x + 1 {{< /katex >}} are small integers and are represented exactly. But on a slightly perturbed matrix such as

{{< katex display >}}
A = \begin{bmatrix} 1 + 10^{-14} & 0 \\ 0 & 1 \end{bmatrix},
{{< /katex >}}

the computed eigenvalues do differ from the true ones by the expected order {{< katex >}} \sqrt{\epsilon_{\text{machine}}} {{< /katex >}}.

## Accuracy of a Backward Stable Algorithm

Suppose {{< katex >}} \tilde{f} {{< /katex >}} is a backward stable algorithm for \\( f : X \to Y \\). Are its results accurate? That depends on the condition number \\( \kappa = \kappa(x) \\) of \\( f \\). If \\( \kappa(x) \\) is small the results are accurate in the relative sense; if it is large the accuracy degrades in proportion.

> **Theorem 15.1**
>
> Suppose a backward stable algorithm is applied to solve a problem \\( f : X \to Y \\) with condition number \\( \kappa \\) on a computer satisfying the axioms (13.5) and (13.7). Then the relative errors satisfy
>
> {{< katex display >}} \frac{\|\tilde{f}(x) - f(x)\|}{\|f(x)\|} = O(\kappa(x)\, \epsilon_{\text{machine}}). \tag{15.1} {{< /katex >}}

> **Proof**
>
> By the definition (14.5) of backward stability, {{< katex >}} \tilde{f}(x) = f(\tilde{x}) {{< /katex >}} for some {{< katex >}} \tilde{x} \in X {{< /katex >}} satisfying
>
> {{< katex display >}} \frac{\|\tilde{x} - x\|}{\|x\|} = O(\epsilon_{\text{machine}}). {{< /katex >}}
>
> By the definition (12.5) of \\( \kappa(x) \\), this implies
>
> {{< katex display >}} \frac{\|\tilde{f}(x) - f(x)\|}{\|f(x)\|} \le (\kappa(x) + o(1)) \frac{\|\tilde{x} - x\|}{\|x\|}, \tag{15.2} {{< /katex >}}
>
> where \\( o(1) \\) denotes a quantity that converges to zero as {{< katex >}} \epsilon_{\text{machine}} \to 0 {{< /katex >}}. Combining these bounds gives (15.1).

The \\( o(1) \\) term is there because \\( \kappa(x) \\) is defined as a limit over infinitesimal perturbations, while {{< katex >}} \tilde{x} - x {{< /katex >}} is small but finite; the amplification factor for a finite perturbation approaches \\( \kappa(x) \\) only as the perturbation shrinks.

This theorem is the payoff of the two definitions. The condition number says how much the problem amplifies input perturbations, backward stability says the algorithm's errors are equivalent to an input perturbation of relative size {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}}, and the product bounds the error in the answer.

## Backward Error Analysis

The argument used to prove Theorem 15.1 is called *backward error analysis*. The accuracy estimate came in two steps:

1. Investigate the **condition** of the problem.
2. Investigate the **stability** of the algorithm.

The conclusion: if the algorithm is stable, the final accuracy reflects the condition number.

Mathematically this is simple, but it is not the first idea one would have. The first idea is *forward error analysis*: estimate the rounding error introduced at each step of the computation and somehow track how these errors compound from step to step.

Experience shows that for most algorithms of numerical linear algebra, forward error analysis is harder to carry out than backward error analysis, and in hindsight the reason is clear. Suppose a tried-and-true algorithm is used to solve \\( Ax = b \\). It is an established fact (Lecture 22) that the results are consistently less accurate when \\( A \\) is ill-conditioned. A forward analysis would have to reproduce this. But the condition number of \\( A \\) is such a global property of the matrix that it is more or less invisible at the level of the individual floating point operations (Lecture 16 dramatizes this with an example). Somehow the forward analysis has to detect the condition number from the step-by-step errors if it is to reach the right conclusion.

In short: the best algorithms for most problems do no better, in general, than compute exact solutions for slightly perturbed data. Backward error analysis is the style of reasoning that matches that fact.
