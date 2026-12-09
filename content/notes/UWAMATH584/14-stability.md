---
title: "Stability"
weight: 140
---

# Stability

Numerical problems are continuous and computers are discrete, so in general an algorithm cannot return the exact solution. Stability is the standard way of saying what an algorithm *can* achieve: the numerical analyst's notion of getting the "right answer" even when it is not exact.

## Algorithms

In Lecture 12 a *problem* was a function \\( f : X \to Y \\) from a vector space \\( X \\) of data to a vector space \\( Y \\) of solutions. An *algorithm* is another map {{< katex >}} \tilde{f} : X \to Y {{< /katex >}} between the same spaces. Precisely, fix

- a problem \\( f \\),
- a computer whose floating point system satisfies (13.7) (but not necessarily (13.6)),
- an algorithm for \\( f \\), in the loose sense of the word, and
- an implementation of that algorithm as a computer program.

Given data \\( x \in X \\), round it to floating point in a way that satisfies (13.5), supply it to the program, and run it. The output is a collection of floating point numbers belonging to \\( Y \\). We call this computed result {{< katex >}} \tilde{f}(x) {{< /katex >}}.

This is about as messy an object as one could define. At a minimum {{< katex >}} \tilde{f}(x) {{< /katex >}} is affected by rounding errors. It may also depend on convergence tolerances, or even on what other jobs are running on the machine if the assignment of work to processors is decided at runtime, so {{< katex >}} \tilde{f} {{< /katex >}} may take different values from run to run; it may be multivalued. (Strictly, \\( f \\) should be allowed to be multivalued too, to cover problems where a nonunique solution is acceptable, such as either square root of a complex number.) Despite all this, we will be able to make clean statements about {{< katex >}} \tilde{f}(x) {{< /katex >}}, and hence about the accuracy of the algorithms of numerical linear algebra, using only the axioms (13.5) and (13.7).

The tilde notation is used throughout: just as {{< katex >}} \tilde{f} {{< /katex >}} is the computed analogue of \\( f \\), other computed quantities carry tildes. The computed solution of \\( Ax = b \\) is {{< katex >}} \tilde{x} {{< /katex >}}, for instance.

## Accuracy

Except in trivial cases {{< katex >}} \tilde{f} {{< /katex >}} cannot be continuous. Still, a good algorithm should approximate \\( f \\). We can measure this by the *absolute error* {{< katex >}} \|\tilde{f}(x) - f(x)\| {{< /katex >}} or by the *relative error*

{{< katex display >}}
\frac{\|\tilde{f}(x) - f(x)\|}{\|f(x)\|}. \tag{14.1}
{{< /katex >}}

We mostly use relative quantities, so (14.1) is the standard error measure.

For a good algorithm we might hope the relative error is of order {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}}. We say an algorithm {{< katex >}} \tilde{f} {{< /katex >}} for a problem \\( f \\) is **accurate** if for each \\( x \in X \\),

{{< katex display >}}
\frac{\|\tilde{f}(x) - f(x)\|}{\|f(x)\|} = O(\epsilon_{\text{machine}}). \tag{14.2}
{{< /katex >}}

Loosely, {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}} means "on the order of machine epsilon." It also has a precise meaning, given below, which settles how to read (14.2) when the denominator is zero.

## Stability

If \\( f \\) is ill-conditioned, accuracy in the sense of (14.2) is asking too much. Rounding the input data is unavoidable, and even if everything after that were done exactly, that perturbation alone could change the result significantly. So instead of accuracy in all cases, the right general goal is *stability*. An algorithm {{< katex >}} \tilde{f} {{< /katex >}} for a problem \\( f \\) is **stable** if for each \\( x \in X \\),

{{< katex display >}}
\frac{\|\tilde{f}(x) - f(\tilde{x})\|}{\|f(\tilde{x})\|} = O(\epsilon_{\text{machine}}) \tag{14.3}
{{< /katex >}}

for some {{< katex >}} \tilde{x} {{< /katex >}} with

{{< katex display >}}
\frac{\|\tilde{x} - x\|}{\|x\|} = O(\epsilon_{\text{machine}}). \tag{14.4}
{{< /katex >}}

In words:

> A stable algorithm gives nearly the right answer to nearly the right question.

The reason for this definition becomes clear in Lecture 15. One caution: these definitions suit many parts of numerical linear algebra, but the requirement {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}} is probably too strict for numerical problems in other areas such as differential equations.

## Backward Stability

Many algorithms of numerical linear algebra satisfy a condition that is both stronger and simpler. An algorithm {{< katex >}} \tilde{f} {{< /katex >}} for a problem \\( f \\) is **backward stable** if for each \\( x \in X \\),

{{< katex display >}}
\tilde{f}(x) = f(\tilde{x}) \quad \text{for some } \tilde{x} \text{ with } \quad \frac{\|\tilde{x} - x\|}{\|x\|} = O(\epsilon_{\text{machine}}). \tag{14.5}
{{< /katex >}}

This tightens the definition of stability by replacing the {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}} in (14.3) with zero. In words:

> A backward stable algorithm gives exactly the right answer to nearly the right question.

Summary of the three properties, each required for every \\( x \in X \\):

| Property | Requirement |
|---|---|
| accurate | {{< katex >}} \tilde{f}(x) {{< /katex >}} is within relative error {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}} of \\( f(x) \\) |
| stable | {{< katex >}} \tilde{f}(x) {{< /katex >}} is within relative error {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}} of {{< katex >}} f(\tilde{x}) {{< /katex >}} for some {{< katex >}} \tilde{x} {{< /katex >}} within relative distance {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}} of \\( x \\) |
| backward stable | {{< katex >}} \tilde{f}(x) = f(\tilde{x}) {{< /katex >}} exactly for some {{< katex >}} \tilde{x} {{< /katex >}} within relative distance {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}} of \\( x \\) |

Backward stability implies stability directly from the definitions. Examples are in Lecture 15.

## The Meaning of \\( O(\epsilon_{\text{machine}}) \\)

Now the precise meaning of {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}} in (14.2)–(14.5). The notation

{{< katex display >}}
\varphi(t) = O(\psi(t)) \tag{14.6}
{{< /katex >}}

is standard: it asserts that there is a positive constant \\( C \\) such that, for all \\( t \\) sufficiently close to an understood limit (e.g. \\( t \to 0 \\) or \\( t \to \infty \\)),

{{< katex display >}}
|\varphi(t)| \le C \psi(t). \tag{14.7}
{{< /katex >}}

For example, {{< katex >}} \sin^2 t = O(t^2) {{< /katex >}} as \\( t \to 0 \\) says there is a constant \\( C \\) with {{< katex >}} |\sin^2 t| \le C t^2 {{< /katex >}} for all sufficiently small \\( t \\).

Also standard are statements of the form

{{< katex display >}}
\varphi(s, t) = O(\psi(t)) \quad \text{uniformly in } s, \tag{14.8}
{{< /katex >}}

where \\( \varphi \\) depends on a second variable \\( s \\) as well. "Uniformly" means a single constant \\( C \\) as in (14.7) works for all \\( s \\). For example,

{{< katex display >}}
(\sin^2 t)(\sin^2 s) = O(t^2)
{{< /katex >}}

holds uniformly as \\( t \to 0 \\), because {{< katex >}} \sin^2 s \le 1 {{< /katex >}}. The uniformity is lost if {{< katex >}} \sin^2 s {{< /katex >}} is replaced by {{< katex >}} s^2 {{< /katex >}}, which is unbounded.

The book's use of \\( O \\) follows these definitions. Results are typically stated as

{{< katex display >}}
\|\text{computed quantity}\| = O(\epsilon_{\text{machine}}). \tag{14.9}
{{< /katex >}}

Three things are packed into (14.9):

1. "{{< katex >}} \|\text{computed quantity}\| {{< /katex >}}" is the norm of some number or collection of numbers determined by an algorithm {{< katex >}} \tilde{f} {{< /katex >}} for a problem \\( f \\). It depends both on the data \\( x \in X \\) and on {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}}. The relative error (14.1) is an example.
2. The implicit limit is {{< katex >}} \epsilon_{\text{machine}} \to 0 {{< /katex >}}; that is, {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} plays the role of \\( t \\) in (14.8).
3. The \\( O \\) holds *uniformly for all data* \\( x \in X \\); that is, \\( x \\) plays the role of \\( s \\). This uniformity is rarely mentioned but always implied.

On any actual machine {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} is a fixed number, so the limit {{< katex >}} \epsilon_{\text{machine}} \to 0 {{< /katex >}} refers to an idealized family of computers. (14.9) says that if we ran the algorithm on computers satisfying (13.5) and (13.7) for a sequence of values of {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} decreasing to zero, the computed quantity's norm would be guaranteed to decrease in proportion to {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} or faster. These ideal computers are required to satisfy (13.5) and (13.7) and nothing else.

## Dependence on \\( m \\) and \\( n \\), not \\( A \\) and \\( b \\)

The uniformity of the implicit constant deserves an example. Suppose we have an algorithm for solving a nonsingular \\( m \times m \\) system \\( Ax = b \\), and we claim the computed result {{< katex >}} \tilde{x} {{< /katex >}} satisfies

{{< katex display >}}
\frac{\|\tilde{x} - x\|}{\|x\|} = O(\kappa(A)\, \epsilon_{\text{machine}}). \tag{14.10}
{{< /katex >}}

This means that the bound

{{< katex display >}}
\frac{\|\tilde{x} - x\|}{\|x\|} \le C \kappa(A)\, \epsilon_{\text{machine}} \tag{14.11}
{{< /katex >}}

holds for a single constant \\( C \\), independent of the matrix \\( A \\) and the right-hand side \\( b \\), for all sufficiently small {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}}.

**Zero denominators.** If the denominator in a formula like (14.11) is zero, the convention is that what we really mean is

{{< katex display >}}
\|\tilde{x} - x\| \le C \kappa(A)\, \epsilon_{\text{machine}} \|x\|. \tag{14.12}
{{< /katex >}}

This is the same thing when {{< katex >}} \|x\| \ne 0 {{< /katex >}}. When {{< katex >}} \|x\| = 0 {{< /katex >}}, (14.12) shows that the precise meaning of (14.10) is {{< katex >}} \|\tilde{x} - x\| = 0 {{< /katex >}} for all sufficiently small {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}}.

**Dependence on dimension.** The constant \\( C \\) does not depend on \\( A \\) or \\( b \\), but in general it does depend on the dimension \\( m \\). Formally this follows from the definition of a problem: changing \\( m \\) or \\( n \\) changes the spaces \\( X \\) and \\( Y \\), so we have a different problem \\( f' \\), with its own constant. Practically, too, the effects of rounding errors in numerical linear algebra do generally grow with \\( m \\) and \\( n \\). The growth is usually slow enough not to matter: typically linear, quadratic, or cubic in \\( m \\) or \\( n \\) in the worst case (the exponent depends on the norm as well as the algorithm), and the errors for most data are far smaller than the worst case thanks to statistical cancellation.

In principle a statement like (14.9) could hide a dimension-dependent factor such as {{< katex >}} 2^m {{< /katex >}} that would make the bound useless in practice. This happens in exactly one place in the book: Gaussian elimination with partial pivoting, where it is flagged explicitly. As a rule, when the book writes {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}}, the quantity in an actual calculation on an actual machine will be at most 100 or perhaps 1000 times {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}}.

## Independence of Norm

Provided \\( X \\) and \\( Y \\) are finite-dimensional, the definitions involving {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}} do not depend on which norms are used.

> **Theorem 14.1**
>
> For problems \\( f \\) and algorithms {{< katex >}} \tilde{f} {{< /katex >}} defined on finite-dimensional spaces \\( X \\) and \\( Y \\), the properties of accuracy, stability, and backward stability all hold or fail to hold independently of the choice of norms in \\( X \\) and \\( Y \\).

> **Proof**
>
> In a finite-dimensional vector space all norms are equivalent: if {{< katex >}} \|\cdot\| {{< /katex >}} and {{< katex >}} \|\cdot\|' {{< /katex >}} are two norms on the same space, there exist positive constants {{< katex >}} C_1 {{< /katex >}} and {{< katex >}} C_2 {{< /katex >}} such that {{< katex >}} C_1 \|x\| \le \|x\|' \le C_2 \|x\| {{< /katex >}} for all \\( x \\) in that space. A change of norm can therefore change the size of the constant \\( C \\) implicit in a statement involving {{< katex >}} O(\epsilon_{\text{machine}}) {{< /katex >}}, but not whether such a constant exists.

The practical consequence is that in stability arguments we can use whichever norm is most convenient, or leave it unspecified.
