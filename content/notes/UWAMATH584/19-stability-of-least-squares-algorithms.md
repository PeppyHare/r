---
title: "Stability of Least Squares Algorithms"
weight: 190
---

# Stability of Least Squares Algorithms

Lecture 11 gave several ways to solve least squares problems: the normal equations, Householder triangularization, Gram-Schmidt orthogonalization, and the SVD. Here we compare them on one numerical example and show that solving by the normal equations is in general unstable.

## Example

The test problem has \\( m = 100 \\), \\( n = 15 \\):

```matlab
m = 100; n = 15;
t = (0:m-1)'/(m-1);          % t: discretization of [0,1]
A = []; for i=1:n,           % construct Vandermonde matrix
  A = [A t.^(i-1)]; end
b = exp(sin(4*t));           % right-hand side
b = b/2006.787453080206;     % normalization (see below)
```

The idea is least squares fitting of the function {{< katex >}} \exp(\sin(4\tau)) {{< /katex >}} on \\( [0, 1] \\) by a polynomial of degree 14. The vector \\( t \\) holds 100 equally spaced points from 0 to 1, \\( A \\) is the \\( 100 \times 15 \\) Vandermonde matrix whose columns are the powers {{< katex >}} 1, \tau, \ldots, \tau^{14} {{< /katex >}} sampled at those points, and \\( b \\) is the function sampled at those points.

The odd last line is a normalization. To keep things simple we will compare only the last coefficient {{< katex >}} x_{15} {{< /katex >}} computed by each algorithm. Without the last line, the correct value of {{< katex >}} x_{15} {{< /katex >}} would be \\( 2006.787453080206\ldots \\) (found with an extended precision package). Dividing by this number gives a problem whose exact solution has {{< katex >}} x_{15} = 1 {{< /katex >}}, so the errors can be read off directly.

To interpret the results we need the quantities (18.3)-(18.5). These can be found accurately enough by solving the problem numerically with MATLAB's `\`:

```matlab
x = A\b; y = A*x;                      % solve least squares problem
kappa = cond(A)                        % kappa = 2.2718e+10
theta = asin(norm(b-y)/norm(b))        % theta = 3.7461e-06
eta = norm(A)*norm(x)/norm(y)          % eta   = 2.1036e+05
```

- {{< katex >}} \kappa(A) \approx 10^{10} {{< /katex >}}: the monomials {{< katex >}} 1, t, \ldots, t^{14} {{< /katex >}} form a highly ill-conditioned basis.
- {{< katex >}} \theta \approx 10^{-6} {{< /katex >}}: {{< katex >}} \exp(\sin(4t)) {{< /katex >}} can be fitted very closely by a polynomial of degree 14. (The fit is so close that \\( \theta \\) was computed from {{< katex >}} \theta = \sin^{-1}(\|b - y\| / \|b\|) {{< /katex >}} instead of (18.4), to avoid cancellation error.)
- {{< katex >}} \eta \approx 10^5 {{< /katex >}}: about midway between the extremes 1 and \\( \kappa(A) \\) allowed by (18.6).

Inserting these numbers into Theorem 18.1, the condition numbers of \\( y \\) and \\( x \\) with respect to perturbations in \\( b \\) and \\( A \\) for this problem are approximately

{{< katex display >}}
\begin{array}{c|cc}
 & y & x \\ \hline
b & 1.0 & 1.1 \times 10^{5} \\
A & 2.3 \times 10^{10} & 3.2 \times 10^{10}
\end{array}
{{< /katex >}}

## Householder Triangularization

The standard algorithm for least squares problems is QR factorization via Householder triangularization (Algorithm 11.2).

```matlab
[Q,R] = qr(A,0);             % Householder triangularization of A
x = R\(Q'*b);                % solve for x
x(15)                        % ans = 1.00000031528723
```

The correct answer is {{< katex >}} x_{15} = 1 {{< /katex >}}, so the relative error is about {{< katex >}} 3 \times 10^{-7} {{< /katex >}}. With {{< katex >}} \epsilon_{\text{machine}} \approx 10^{-16} {{< /katex >}}, rounding errors have been amplified by a factor of order {{< katex >}} 10^9 {{< /katex >}}. That looks bad at first, but the table above says the condition number of \\( x \\) with respect to perturbations in \\( A \\) is of order {{< katex >}} 10^{10} {{< /katex >}}. The inaccuracy in {{< katex >}} x_{15} {{< /katex >}} is entirely explained by ill-conditioning, not instability. Algorithm 11.2 appears to be backward stable.

**Implicit {{< katex >}} \hat{Q}^* b {{< /katex >}}.** Above we formed {{< katex >}} \hat{Q} {{< /katex >}} explicitly, which, as stressed in Lectures 10 and 16, is unnecessary. It is enough to store the vectors {{< katex >}} v_k {{< /katex >}} from step \\( k \\) of Algorithm 10.1 (equation (10.5)) and use them to compute {{< katex >}} \hat{Q}^* b {{< /katex >}} by Algorithm 10.2. In MATLAB we can get this effect by computing a QR factorization of the \\( m \times (n+1) \\) "augmented" matrix \\( [A \ \ b] \\). The \\( n \\) reflectors that make \\( A \\) upper-triangular are applied to \\( b \\) as well, leaving {{< katex >}} \hat{Q}^* b {{< /katex >}} in the first \\( n \\) positions of column \\( n + 1 \\). An extra \\( (n+1) \\)st reflector zeros entries \\( n+2, \ldots, m \\) of that column, but it does not touch the first \\( n \\) entries, which are the ones we need.

```matlab
[Q,R] = qr([A b],0);         % Householder triangularization of [A b]
Qb = R(1:n,n+1);             % extract Q^* b ...
R = R(1:n,1:n);              % ... and R
x = R\Qb;                    % solve for x
x(15)                        % ans = 1.00000031529465
```

The answer is almost the same as before. So the errors introduced in the QR factorization of \\( A \\) swamp those introduced in computing {{< katex >}} \hat{Q}^* b {{< /katex >}}.

**MATLAB's backslash.** A third way is the built-in `\` operator:

```matlab
x = A\b;                     % solve for x
x(15)                        % ans = 0.99999994311087
```

This result is distinctly different, and an order of magnitude more accurate. The reason is that `\` uses *QR factorization with column pivoting*, based on a factorization {{< katex >}} AP = \hat{Q} \hat{R} {{< /katex >}} with \\( P \\) a permutation matrix. The book does not discuss column pivoting.

From the point of view of normwise stability analysis, the three variants are equal: all are backward stable.

> **Theorem 19.1**
>
> Let the full-rank least squares problem (11.2) be solved by Householder triangularization (Algorithm 11.2) on a computer satisfying (13.5) and (13.7). This algorithm is backward stable in the sense that the computed solution {{< katex >}} \tilde{x} {{< /katex >}} has the property
>
> {{< katex display >}}
\|(A + \delta A) \tilde{x} - b\| = \min, \qquad \frac{\|\delta A\|}{\|A\|} = O(\epsilon_{\text{machine}}) \tag{19.1}
{{< /katex >}}
>
> for some {{< katex >}} \delta A \in \mathbb{C}^{m \times n} {{< /katex >}}. This is true whether {{< katex >}} \hat{Q}^* b {{< /katex >}} is computed via explicit formation of {{< katex >}} \hat{Q} {{< /katex >}} or implicitly by Algorithm 10.2. It also holds for Householder triangularization with arbitrary column pivoting.

In words: {{< katex >}} \tilde{x} {{< /katex >}} is the exact least squares solution for a slightly perturbed matrix. The book states this without proof.

## Gram-Schmidt Orthogonalization

Another option is modified Gram-Schmidt orthogonalization (Algorithm 8.1). For \\( m \approx n \\) this takes somewhat more operations than Householder, but for \\( m \gg n \\) the flop counts of both are asymptotic to {{< katex >}} 2mn^2 {{< /katex >}}.

The obvious implementation, with `mgs` an implementation of Algorithm 8.1 (the same as in Experiment 2 of Lecture 9):

```matlab
[Q,R] = mgs(A);              % Gram-Schmidt orthogonalization of A
x = R\(Q'*b);                % solve for x
x(15)                        % ans = 1.02926594532672
```

This is very poor. Rounding errors have been amplified by a factor of order {{< katex >}} 10^{14} {{< /katex >}}, far more than the condition number of the problem. This algorithm is unstable, and the reason is easy to identify: as noted at the end of Lecture 9, Gram-Schmidt produces matrices {{< katex >}} \hat{Q} {{< /katex >}} whose columns are in general not accurately orthonormal. The algorithm above relies on that orthonormality (it uses {{< katex >}} \hat{Q}^* {{< /katex >}} as if it were the inverse of {{< katex >}} \hat{Q} {{< /katex >}} on its range), so it suffers.

The instability can be avoided by reformulating the algorithm. Gram-Schmidt does deliver an accurate product {{< katex >}} \hat{Q} \hat{R} {{< /katex >}} even when {{< katex >}} \hat{Q} {{< /katex >}} lacks orthogonal columns, so one approach is to set up the normal equations {{< katex >}} Rx = (\hat{Q}^* \hat{Q})^{-1} \hat{Q}^* b {{< /katex >}} for the vector \\( Rx \\), then get \\( x \\) by back substitution. As long as the computed {{< katex >}} \hat{Q} {{< /katex >}} is at least well-conditioned, this is free of the instabilities described below for the normal equations applied to arbitrary matrices. But it involves unnecessary extra work and should not be used in practice.

A better fix is the augmented system, exactly as in the second Householder experiment:

```matlab
[Q,R] = mgs([A b]);          % Gram-Schmidt orthogonalization of [A b]
Qb = R(1:n,n+1);             % extract Q^* b ...
R = R(1:n,1:n);              % ... and R
x = R\Qb;                    % solve for x
x(15)                        % ans = 1.00000005653399
```

Now the result is as good as with Householder triangularization. This is always the case.

> **Theorem 19.2**
>
> The solution of the full-rank least squares problem (11.2) by Gram-Schmidt orthogonalization is also backward stable, satisfying (19.1), provided that {{< katex >}} \hat{Q}^* b {{< /katex >}} is formed implicitly as indicated in the code segment above.

## Normal Equations

A fundamentally different approach is to solve the normal equations (Algorithm 11.1), typically by Cholesky factorization (Lecture 23). For \\( m \gg n \\) this is twice as fast as the methods based on explicit orthogonalization, needing asymptotically only {{< katex >}} mn^2 {{< /katex >}} flops (11.14). In MATLAB, using `\` to solve the square system:

```matlab
x = (A'*A)\(A'*b);           % form and solve normal equations
x(15)                        % ans = 0.39339069870283
```

This is terrible: the worst result so far, with not even one correct digit. The normal equations are clearly an unstable method for solving least squares problems. The explanation is a perfect example of how conditioning and stability interact, and since the normal equations are so widely used, it is worth understanding the risk.

**What a backward stable algorithm achieves.** Suppose we have a backward stable algorithm for the full-rank problem (11.2), delivering {{< katex >}} \tilde{x} {{< /katex >}} with {{< katex >}} \|(A + \delta A) \tilde{x} - b\| = \min {{< /katex >}} for some \\( \delta A \\) with {{< katex >}} \|\delta A\| / \|A\| = O(\epsilon_{\text{machine}}) {{< /katex >}}. (Allowing perturbations in \\( b \\) as well, or considering stability instead of backward stability, does not change the main points.) By Theorems 15.1 and 18.1,

{{< katex display >}}
\frac{\|\tilde{x} - x\|}{\|x\|} = O\left( \left( \kappa + \frac{\kappa^2 \tan\theta}{\eta} \right) \epsilon_{\text{machine}} \right), \tag{19.2}
{{< /katex >}}

where \\( \kappa = \kappa(A) \\). Now suppose \\( A \\) is ill-conditioned, \\( \kappa \gg 1 \\), and \\( \theta \\) is bounded away from \\( \pi/2 \\). Two very different situations can arise:

- If \\( \tan\theta \\) is of order 1 (the fit is not especially close) and \\( \eta \ll \kappa \\), the right-hand side of (19.2) is {{< katex >}} O(\kappa^2 \epsilon_{\text{machine}}) {{< /katex >}}.
- If \\( \tan\theta \\) is close to zero (a very close fit) or \\( \eta \\) is close to \\( \kappa \\), the bound is {{< katex >}} O(\kappa \epsilon_{\text{machine}}) {{< /katex >}}.

*The condition number of the least squares problem may lie anywhere in the range \\( \kappa \\) to \\( \kappa^2 \\).*

**What the normal equations achieve.** Now solve (11.2) through {{< katex >}} (A^* A) x = A^* b {{< /katex >}}. Cholesky factorization is a stable algorithm for this system, in the sense that it produces {{< katex >}} \tilde{x} {{< /katex >}} satisfying {{< katex >}} (A^* A + \delta H) \tilde{x} = A^* b {{< /katex >}} for some \\( \delta H \\) with {{< katex >}} \|\delta H\| / \|A^* A\| = O(\epsilon_{\text{machine}}) {{< /katex >}} (Theorem 23.3). But the matrix {{< katex >}} A^* A {{< /katex >}} has condition number {{< katex >}} \kappa^2 {{< /katex >}}, not \\( \kappa \\). So the best we can expect from the normal equations is

{{< katex display >}}
\frac{\|\tilde{x} - x\|}{\|x\|} = O(\kappa^2 \epsilon_{\text{machine}}). \tag{19.3}
{{< /katex >}}

*The behavior of the normal equations is governed by {{< katex >}} \kappa^2 {{< /katex >}}, not \\( \kappa \\).*

**Comparing the two.** If \\( \tan\theta \\) is of order 1 and \\( \eta \ll \kappa \\), or if \\( \kappa \\) is of order 1, then (19.2) and (19.3) are of the same order and the normal equations are stable. If \\( \kappa \\) is large and either \\( \tan\theta \\) is close to zero or \\( \eta \\) is close to \\( \kappa \\), then (19.3) is much bigger than (19.2) and the normal equations are unstable. *The normal equations are typically unstable for ill-conditioned problems involving close fits.* In our example, with {{< katex >}} \kappa^2 \approx 10^{20} {{< /katex >}}, it is no surprise that Cholesky factorization gave no correct digits.

By our definitions, an algorithm is stable only if it behaves satisfactorily uniformly across all the problems under consideration. That makes the following a natural formalization of these observations.

> **Theorem 19.3**
>
> The solution of the full-rank least squares problem (11.2) via the normal equations (Algorithm 11.1) is unstable. Stability can be achieved, however, by restriction to a class of problems in which \\( \kappa(A) \\) is uniformly bounded above or {{< katex >}} (\tan\theta)/\eta {{< /katex >}} is uniformly bounded below.

## SVD

The last algorithm from Lecture 11 is the SVD (Algorithm 11.3). Like most computations based on the SVD, it is stable:

```matlab
[U,S,V] = svd(A,0);          % reduced SVD of A
x = V*(S\(U'*b));            % solve for x
x(15)                        % ans = 0.99999998230471
```

This is the most accurate of all the results, beating Householder triangularization with column pivoting (MATLAB's `\`) by a factor of about 3.

> **Theorem 19.4**
>
> The solution of the full-rank least squares problem (11.2) by the SVD (Algorithm 11.3) is backward stable, satisfying the estimate (19.1).

Summary of the experiment (exact answer {{< katex >}} x_{15} = 1 {{< /katex >}}):

| Method | Computed {{< katex >}} x_{15} {{< /katex >}} | Verdict |
|---|---|---|
| Householder, explicit {{< katex >}} \hat{Q} {{< /katex >}} | 1.00000031528723 | backward stable |
| Householder, augmented {{< katex >}} [A \ \ b] {{< /katex >}} | 1.00000031529465 | backward stable |
| Householder with column pivoting (`A\b`) | 0.99999994311087 | backward stable |
| Modified Gram-Schmidt, explicit {{< katex >}} \hat{Q}^* b {{< /katex >}} | 1.02926594532672 | unstable |
| Modified Gram-Schmidt, augmented {{< katex >}} [A \ \ b] {{< /katex >}} | 1.00000005653399 | backward stable |
| Normal equations | 0.39339069870283 | unstable |
| SVD | 0.99999998230471 | backward stable |

## Rank-Deficient Least Squares Problems

We have identified four backward stable algorithms for linear least squares problems: Householder triangularization, Householder triangularization with column pivoting, modified Gram-Schmidt with implicit calculation of {{< katex >}} \hat{Q}^* b {{< /katex >}}, and the SVD. From the standpoint of classical normwise stability analysis of the full-rank problem (11.2), the differences among them are minor, so we might as well use the simplest and cheapest: Householder triangularization without pivoting.

There are other kinds of least squares problems, though, where column pivoting and the SVD take on special importance. These are problems where \\( A \\) has rank \\( < n \\), possibly with \\( m < n \\), so that the system is *underdetermined*. Such problems have no unique solution unless an extra condition is added, typically that \\( x \\) itself should have the smallest possible norm. A further complication is that the correct solution depends on the rank of \\( A \\), and determining rank numerically in the presence of rounding errors is never trivial.

So rank-deficient least squares problems are not just a harder subclass of least squares problems; they are fundamentally different. Because the definition of a solution is new, there is no reason an algorithm that is stable for full-rank problems must also be stable in the rank-deficient case. In fact, the only fully stable algorithms for rank-deficient problems are those based on the SVD. An alternative is Householder triangularization with column pivoting, which is stable for almost all problems. The book gives no further details.
