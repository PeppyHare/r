---
title: "Floating Point Arithmetic"
weight: 130
---

# Floating Point Arithmetic

Computers represent real numbers in floating point, the hardware version of scientific notation. Before we can analyze the accuracy of any algorithm we need a model of this arithmetic. The outcome of the lecture is two simple axioms, (13.5) and (13.7), on which all of the book's rounding error analysis rests.

## Limitations of Digital Representations

A computer stores a real number in a finite number of bits, so it can represent only a finite subset of the reals. That causes two problems:

1. The represented numbers cannot be arbitrarily large or small.
2. There are gaps between them.

The first is rarely an issue. IEEE double precision allows numbers as large as {{< katex >}} 1.79 \times 10^{308} {{< /katex >}} and as small as {{< katex >}} 2.23 \times 10^{-308} {{< /katex >}}, so *overflow* and *underflow* are usually not a serious hazard (a notable exception being determinants, which over- and underflow easily).

The gaps are a concern everywhere in scientific computing. In IEEE double precision, the interval \\( [1, 2] \\) is represented by the discrete subset

{{< katex display >}}
1,\quad 1 + 2^{-52},\quad 1 + 2 \times 2^{-52},\quad 1 + 3 \times 2^{-52},\quad \ldots,\quad 2. \tag{13.1}
{{< /katex >}}

The interval \\( [2, 4] \\) is represented by the same numbers multiplied by 2,

{{< katex display >}}
2,\quad 2 + 2^{-51},\quad 2 + 2 \times 2^{-51},\quad 2 + 3 \times 2^{-51},\quad \ldots,\quad 4,
{{< /katex >}}

and in general {{< katex >}} [2^j, 2^{j+1}] {{< /katex >}} is represented by (13.1) times {{< katex >}} 2^j {{< /katex >}}. So in a *relative* sense the gaps between adjacent double precision numbers are never larger than {{< katex >}} 2^{-52} \approx 2.22 \times 10^{-16} {{< /katex >}}. That sounds negligible, and it is, provided we use stable algorithms (Lecture 14). Many carelessly designed algorithms are not.

## Floating Point Numbers

IEEE arithmetic is an example of a *floating point* system: the position of the decimal (or binary) point is stored separately from the digits, so the gaps between adjacent numbers scale in proportion to the size of the numbers. In a *fixed point* representation, by contrast, the gaps are all the same size.

We work with the following idealized system. The set \\( \mathbf{F} \\) is a discrete subset of \\( \mathbb{R} \\) determined by

- an integer \\( \beta \ge 2 \\), the *base* or *radix* (typically 2), and
- an integer \\( t \ge 1 \\), the *precision* (24 for IEEE single and 53 for IEEE double).

\\( \mathbf{F} \\) consists of the number 0 together with all numbers of the form

{{< katex display >}}
x = \pm (m / \beta^t)\, \beta^e, \tag{13.2}
{{< /katex >}}

where \\( m \\) is an integer in the range {{< katex >}} 1 \le m \le \beta^t {{< /katex >}} and \\( e \\) is an arbitrary integer. Equivalently, we can restrict to {{< katex >}} \beta^{t-1} \le m \le \beta^t - 1 {{< /katex >}}, which makes the choice of \\( m \\) unique. The quantity {{< katex >}} \pm (m / \beta^t) {{< /katex >}} is then called the *fraction* or *mantissa* of \\( x \\), and \\( e \\) is the *exponent*.

The idealization is that the exponent is unbounded, so over- and underflow are ignored. As a consequence \\( \mathbf{F} \\) is countably infinite and self-similar: {{< katex >}} \mathbf{F} = \beta \mathbf{F} {{< /katex >}}.

## Machine Epsilon

The resolution of \\( \mathbf{F} \\) is summarized by one number, *machine epsilon*. Provisionally, define

{{< katex display >}}
\epsilon_{\text{machine}} = \tfrac{1}{2} \beta^{1-t}. \tag{13.3}
{{< /katex >}}

(The definition is revised after (13.7) below.) This is half the distance between 1 and the next larger floating point number. In a relative sense, this is as large as the gaps between floating point numbers ever get, which gives the property

{{< katex display >}}
\text{For all } x \in \mathbb{R}, \text{ there exists } x' \in \mathbf{F} \text{ such that } |x - x'| \le \epsilon_{\text{machine}} |x|. \tag{13.4}
{{< /katex >}}

For the \\( \beta \\) and \\( t \\) found on various computers, {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} usually lies between {{< katex >}} 10^{-6} {{< /katex >}} and {{< katex >}} 10^{-35} {{< /katex >}}. In IEEE arithmetic:

| | {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} |
|---|---|
| single precision | {{< katex >}} 2^{-24} \approx 5.96 \times 10^{-8} {{< /katex >}} |
| double precision | {{< katex >}} 2^{-53} \approx 1.11 \times 10^{-16} {{< /katex >}} |

Let {{< katex >}} \mathrm{fl} : \mathbb{R} \to \mathbf{F} {{< /katex >}} be the function that gives the closest floating point approximation to a real number, its *rounded* equivalent. (How ties are broken does not matter for our purposes.) Then (13.4) can be restated in terms of {{< katex >}} \mathrm{fl} {{< /katex >}}:

{{< katex display >}}
\begin{gathered}
\text{For all } x \in \mathbb{R}, \text{ there exists } \epsilon \text{ with } |\epsilon| \le \epsilon_{\text{machine}} \\
\text{such that } \mathrm{fl}(x) = x(1 + \epsilon).
\end{gathered} \tag{13.5}
{{< /katex >}}

In words: the difference between a real number and its closest floating point approximation is always smaller than {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} in relative terms.

## Floating Point Arithmetic

Representing numbers is not enough; we have to compute with them. All computation on a computer reduces to elementary arithmetic operations, classically \\( +, -, \times, ÷ \\). Mathematically these are operations on \\( \mathbb{R} \\). Their computer analogues are operations on \\( \mathbf{F} \\), conventionally written \\( \oplus, \ominus, \otimes, \oslash \\). (The book writes the last one as a circled \\( ÷ \\); we use \\( \oslash \\).)

A computer could be built on this design principle: let \\( x, y \in \mathbf{F} \\), let \\( \ast \\) be one of \\( +, -, \times, ÷ \\), and let \\( \circledast \\) be its floating point analogue. Then \\( x \circledast y \\) must be given exactly by

{{< katex display >}}
x \circledast y = \mathrm{fl}(x \ast y). \tag{13.6}
{{< /katex >}}

That is, the computed result is the exact result, correctly rounded. If this holds, then (13.5) and (13.6) together give the property everything else depends on.

> **Fundamental Axiom of Floating Point Arithmetic**
>
> For all \\( x, y \in \mathbf{F} \\), there exists \\( \epsilon \\) with {{< katex >}} |\epsilon| \le \epsilon_{\text{machine}} {{< /katex >}} such that
>
> {{< katex display >}} x \circledast y = (x \ast y)(1 + \epsilon). \tag{13.7} {{< /katex >}}

In words: *every operation of floating point arithmetic is exact up to a relative error of size at most {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}}.*

## Machine Epsilon, Again

The rounding error analysis in the book uses only (13.5) and (13.7), and none of the other details above. This lets us accommodate hardware that does not do arithmetic as perfectly as (13.6) demands: such a machine may still satisfy (13.5) and (13.7) with a somewhat larger {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}}. For example, if intermediate quantities are truncated rather than rounded, (13.7) may hold with {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} replaced by {{< katex >}} 2\epsilon_{\text{machine}} {{< /katex >}}.

The simplest way to handle this is to keep (13.5) and (13.7) as written and change the definition of {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}}:

> **Definition (revised)**
>
> From now on, {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} is defined not by (13.3) but as the smallest number for which (13.5) and (13.7) hold.

For most computers, including all that implement IEEE arithmetic, this makes no significant difference to its value.

Occasionally the value needed is surprisingly large:

- In late 1994 the Intel Pentium was found to have a bug in a table used in implementing IEEE double precision, making its effective precision eleven orders of magnitude too coarse, {{< katex >}} \epsilon_{\text{machine}} \approx 6.1 \times 10^{-5} {{< /katex >}}. (It was soon fixed.)
- There are machines for which (13.7) holds only with {{< katex >}} \epsilon_{\text{machine}} = 1 {{< /katex >}}. Floating point subtraction on Cray computers up to the mid-1990s was like this, because subtraction was implemented without a "guard digit." Such machines are not useless, but they need a different style of error analysis from the one used here.

Fortunately the axiom (13.7) and uniform arithmetic standards have been widely adopted by manufacturers, and machines that fail (13.7) with a small {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} are disappearing; IEEE arithmetic had become the standard across essentially all personal computers and workstations by the time the book was written (1996).

## Complex Floating Point Arithmetic

Complex floating point numbers are generally stored as pairs of real floating point numbers, and the elementary operations on them are computed by reduction to real and imaginary parts. As a result, the axiom (13.7) is valid for complex as well as real floating point numbers, except that for \\( \otimes \\) and \\( \oslash \\), {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} must be enlarged from (13.3) by factors on the order of {{< katex >}} 2^{3/2} {{< /katex >}} and {{< katex >}} 2^{5/2} {{< /katex >}}, respectively. With {{< katex >}} \epsilon_{\text{machine}} {{< /katex >}} adjusted this way, rounding error analysis for complex numbers goes through exactly as for real numbers.
