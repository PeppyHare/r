---
title: "Preconditioning"
weight: 400
---

# Preconditioning

How fast a matrix iteration converges depends on properties of the matrix: its eigenvalues, its singular values, or sometimes other information. A development that let these methods take off in the 1970s and 1980s was the discovery that in many cases the problem can be transformed so that those properties improve drastically. This transformation, "preconditioning," is essential to most successful applications of iterative methods.

## Preconditioners for Ax = b

In the abstract the idea is elementary. Suppose we wish to solve an \\( m \times m \\) nonsingular system

{{< katex display >}}
Ax = b. \tag{40.1}
{{< /katex >}}

For any nonsingular \\( m \times m \\) matrix \\( M \\), the system

{{< katex display >}}
M^{-1} A x = M^{-1} b \tag{40.2}
{{< /katex >}}

has the same solution. If we solve (40.2) iteratively, however, convergence depends on the properties of {{< katex >}} M^{-1} A {{< /katex >}} rather than those of \\( A \\). If the *preconditioner* \\( M \\) is well chosen, (40.2) may be solved much more rapidly than (40.1).

For this to be useful, we must be able to compute the operation represented by the product {{< katex >}} M^{-1} A {{< /katex >}} efficiently. As usual, this does not mean forming {{< katex >}} M^{-1} {{< /katex >}} explicitly. It means solving systems of the form

{{< katex display >}}
My = c. \tag{40.3}
{{< /katex >}}

Two extreme cases frame the problem:

- If \\( M = A \\), then (40.3) is the same as (40.1). Applying the preconditioner is as hard as solving the original problem, so nothing is gained.
- If \\( M = I \\), then (40.2) is the same as (40.1). Applying the preconditioner is trivial, but it accomplishes nothing.

Useful preconditioners lie in between: structured enough that (40.3) can be solved quickly, yet close enough to \\( A \\) in some sense that an iteration for (40.2) converges faster than an iteration for (40.1).

### What "close enough to A" means

This is the question that the whole of Part VI has been about. If the eigenvalues of {{< katex >}} M^{-1} A {{< /katex >}} are close to 1 and {{< katex >}} \|M^{-1} A - I\|_2 {{< /katex >}} is small, then any of the iterations we have discussed can be expected to converge quickly (Exercise 40.1). But preconditioners that do not meet such a strong condition may also work well. The eigenvalues of {{< katex >}} M^{-1} A {{< /katex >}} could cluster about a number other than 1, and there could be some outliers far from the rest. Or, if the iteration is CGN, it is enough for the *singular values* of {{< katex >}} M^{-1} A {{< /katex >}} to be clustered, not the eigenvalues. Detailed answers about convergence rates depend, as always, on problems of polynomial approximation in the complex plane. The only thing that changes for preconditioned iterations is that the properties of {{< katex >}} M^{-1} A {{< /katex >}} are the ones that matter, not those of \\( A \\).

For most problems involving iterations other than CGN, a simple rule of thumb is adequate:

> *A preconditioner \\( M \\) is good if {{< katex >}} M^{-1} A {{< /katex >}} is not too far from normal and its eigenvalues are clustered.*

## Left, Right, and Hermitian Preconditioners

What we have described is, more precisely, a *left preconditioner*. Alternatively we can transform \\( Ax = b \\) into {{< katex >}} A M^{-1} y = b {{< /katex >}} with {{< katex >}} x = M^{-1} y {{< /katex >}}, in which case \\( M \\) is a *right preconditioner*. Both kinds are used in practice, sometimes both at once. For simplicity we discuss only left preconditioners.

If \\( A \\) is hermitian positive definite, it is usual to preserve that property when preconditioning. Suppose \\( M \\) is also hermitian positive definite, with {{< katex >}} M = C C^* {{< /katex >}} for some \\( C \\). Then (40.1) is equivalent to

{{< katex display >}}
[C^{-1} A C^{-*}] \, C^* x = C^{-1} b. \tag{40.4}
{{< /katex >}}

The matrix in brackets is hermitian positive definite, so this equation can be solved by CG or related iterations. Moreover, {{< katex >}} C^{-1} A C^{-*} {{< /katex >}} is similar to {{< katex >}} C^{-*} C^{-1} A = M^{-1} A {{< /katex >}}, so to investigate convergence it is enough to examine the eigenvalues of the nonhermitian matrix {{< katex >}} M^{-1} A {{< /katex >}}.

## Example

Figure 40.1 shows a preconditioned CG iteration for a symmetric positive definite matrix adapted from Exercise 36.3 (it is that matrix plus \\( 0.5 I \\)). The matrix \\( A \\) is \\( 1000 \times 1000 \\) and symmetric, with all entries zero except

- {{< katex >}} a_{ii} = 0.5 + \sqrt{i} {{< /katex >}} on the diagonal,
- {{< katex >}} a_{ij} = 1 {{< /katex >}} on the sub- and superdiagonals,
- {{< katex >}} a_{ij} = 1 {{< /katex >}} on the 100th sub- and superdiagonals, i.e., for {{< katex >}} |i - j| = 100 {{< /katex >}}.

The right-hand side is {{< katex >}} b = (1, 1, \ldots, 1)^T {{< /katex >}}.

Plain CG converges slowly on this matrix, reducing the residual by about five digits in forty iterations. Because the matrix is very sparse this already beats a direct method, but we would like to do better.

A simple diagonal preconditioner does much better. Take {{< katex >}} M = \operatorname{diag}(A) {{< /katex >}}, the diagonal matrix with entries {{< katex >}} m_{ii} = 0.5 + \sqrt{i} {{< /katex >}}. To preserve symmetry, set {{< katex >}} C = \sqrt{M} {{< /katex >}} and precondition as in (40.4). Thirty steps of the preconditioned iteration give convergence to fifteen digits; the curve then levels off near {{< katex >}} 10^{-14} {{< /katex >}}.

<p align="center"> <img alt="Figure 40.1: residual norms of CG with and without diagonal preconditioning" src="/r/img/amath584/fig40-1-preconditioned-cg.svg" /> </p>

<p align="center"><em>Figure 40.1. CG with and without the diagonal preconditioner {{< katex >}} M = \operatorname{diag}(A) {{< /katex >}} for the {{< katex >}} 1000 \times 1000 {{< /katex >}} matrix described above. The quantity plotted is the residual {{< katex >}} \|b - A x_n\| {{< /katex >}} of the original system in both cases.</em></p>

## Survey of Preconditioners for Ax = b

Preconditioners used in practice are sometimes as simple as that one, but often far more complicated. Instead of working one or two examples in detail, we survey at a high level the range of preconditioning ideas that have proved useful.

**Diagonal scaling or Jacobi.** Perhaps the most important preconditioner is the one in the example: {{< katex >}} M = \operatorname{diag}(A) {{< /katex >}}, provided this matrix is nonsingular. For certain problems this transformation alone turns a slow iteration into a fast one. More generally one may take {{< katex >}} M = \operatorname{diag}(c) {{< /katex >}} for a suitably chosen vector {{< katex >}} c \in \mathbb{C}^m {{< /katex >}}. Determining \\( c \\) so that {{< katex >}} \kappa(M^{-1} A) {{< /katex >}} is exactly minimized is a hard mathematical problem, but nothing like the exact minimum is needed in practice. And as the rule of thumb above shows, there is more to preconditioning than minimizing the condition number.

**Incomplete Cholesky or LU factorization.** This is the preconditioner that made the idea of preconditioning famous in the 1970s. Suppose \\( A \\) is sparse, with just a few nonzeros per row. The trouble with Gaussian elimination or Cholesky factorization is that they destroy zeros: if {{< katex >}} A = R^* R {{< /katex >}}, for example, the factor \\( R \\) will usually not be very sparse. Suppose instead that a matrix {{< katex >}} \tilde{R} {{< /katex >}} is computed by Cholesky-like formulas but is allowed nonzeros only in positions where \\( A \\) has nonzeros, and define {{< katex >}} M = \tilde{R}^* \tilde{R} {{< /katex >}}. This *incomplete Cholesky* preconditioner may be highly effective for some problems. The acronym ICCG stands for incomplete Cholesky conjugate gradients. Similar *ILU* or *incomplete LU* preconditioners are useful in nonsymmetric cases. Many variants of incomplete factorization have been proposed and developed extensively.

These two preconditioners are defined with no reference to where the problem \\( Ax = b \\) came from. The best general advice for designing preconditioners, however, is to examine that underlying problem and exploit its structure. Ask: if the problem were simpler in a certain way, could it be solved quickly? If so, that simpler version of the problem may be an effective preconditioner. Most of the remaining examples are of this kind.

**Coarse-grid approximation.** Discretizing a partial differential or integral equation on a fine grid may give a huge system of equations, while the analogous discretization on a coarser grid gives a small system that is easy to solve. If we have a way to transfer solutions from the coarse grid to the fine grid and back, e.g. by interpolation, we obtain a powerful preconditioner of the schematic form

{{< katex display >}}
M = \langle \text{transfer to fine grid} \rangle \circ A_{\text{coarse}} \circ \langle \text{transfer to coarse grid} \rangle. \tag{40.5}
{{< /katex >}}

Typically such a preconditioner handles the low-frequency components of the original problem well and leaves the high frequencies to the Krylov subspace iteration. Iterating the technique over a sequence of coarser and coarser grids gives the idea of *multigrid iteration*.

**Local approximation.** A coarse-grid approximation keeps some of the larger-scale structure of a problem and ignores some of the finer structure. A kind of converse applies when \\( A \\) represents coupling between elements both near and far from one another. The elements may be physical objects such as particles, or numerical objects such as the panels of a boundary element discretization. It may be worth considering the operator \\( M \\) analogous to \\( A \\) with the longer-range interactions omitted, a short-range approximation to \\( A \\). In the simplest cases \\( M \\) consists of a few diagonals of \\( A \\) near the main diagonal, which generalizes the diagonal preconditioner.

**Block preconditioners and domain decomposition.** Most algorithms expressed in terms of the scalar entries of a matrix have analogues involving block matrices. For example, a diagonal or Jacobi preconditioner generalizes to block-diagonal or block-Jacobi form. This is another kind of local approximation: local effects within certain components are kept and connections to other components are ignored. Such ideas have been widely generalized in the field of *domain decomposition*, in which solvers for certain subdomains of a problem are composed in flexible ways to form preconditioners for the global problem. These methods combine mathematical power with natural parallelizability.

**Low-order discretization.** A differential or integral equation is often discretized by a higher-order method, such as a fourth-order finite difference formula or a spectral method. This gains accuracy but makes the discretization stencils bigger and the matrix less sparse. A lower-order approximation of the same problem, with its sparser matrix, may be an effective preconditioner. Finite difference and finite element preconditioners for spectral discretizations are a common example.

**Constant-coefficient or symmetric approximation.** Special techniques, such as fast Poisson solvers, are available for certain partial differential equations with constant coefficients. For a problem with variable coefficients, a constant-coefficient approximation implemented by a fast solver may make a good preconditioner. Analogously, if a differential equation is not self-adjoint but is close in some sense to a self-adjoint equation that can be solved more easily, the latter may sometimes serve as a preconditioner.

**Splitting of a multi-term operator.** Many applications combine physical effects, such as the diffusion and convection that together make up the Navier-Stokes equations of fluid mechanics. The resulting linear algebra problem may be \\( Ax = b \\) with {{< katex >}} A = A_1 + A_2 {{< /katex >}} (or more than two terms), often embedded in a nonlinear iteration. If {{< katex >}} A_1 {{< /katex >}} or {{< katex >}} A_2 {{< /katex >}} is easily invertible, it may serve as a good preconditioner.

**Dimensional splitting or ADI.** Another kind of splitting exploits the fact that an operator such as the Laplacian in two or three dimensions is composed of analogous operators in each of the dimensions separately. This can form the basis of a preconditioner, and in one form goes by the name of *ADI* or *alternating direction implicit* methods.

**One step of a classical iterative method.** The book does not discuss the "classical iterations" such as Jacobi, Gauss-Seidel, SOR, or SSOR, but one or more steps of these iterations, particularly Jacobi and SSOR, often serve excellently as preconditioners. This is also one of the key ideas behind multigrid methods.

**Periodic or convolution approximation.** Boundary conditions are a source of analytical and computational difficulty throughout the mathematical sciences. If there were none, so that the problem were posed on a periodic domain, it would be easier, and this can sometimes be the basis of a good preconditioner. In the simplest linear algebra setting, we precondition a problem involving a Toeplitz matrix \\( A \\) (i.e., {{< katex >}} a_{i,j} = a_{i-j} {{< /katex >}}) by a related *circulant matrix* \\( M \\) ({{< katex >}} m_{i,j} = m_{(i-j) (\mathrm{mod}\, m)} {{< /katex >}}), which can be inverted in \\( O(m \log m) \\) operations by a fast Fourier transform. This is a particularly well studied example in which {{< katex >}} M^{-1} A {{< /katex >}} may be far from the identity in norm but have highly clustered eigenvalues.

**Unstable direct method.** Certain numerical methods, such as Gaussian elimination without pivoting, deliver inaccurate answers because of instability. If the unstable method is fast, it can still be used as a preconditioner. This is the "fly by wire" approach to numerical computation: solve the problem carelessly but quickly, and embed that solution in a robust control system. It is a powerful idea.

**Polynomial preconditioners.** This last technique differs from the others in that the preconditioner approximates {{< katex >}} A^{-1} {{< /katex >}} rather than \\( A \\) itself. A polynomial preconditioner is a matrix polynomial {{< katex >}} M^{-1} = p(A) {{< /katex >}} with the property that \\( p(A) A \\) has better properties for iteration than \\( A \\) itself. For example, \\( p(A) \\) might be obtained from the first few terms of the Neumann series

{{< katex display >}}
A^{-1} = I + (I - A) + (I - A)^2 + \cdots,
{{< /katex >}}

or from some other expression, often motivated by approximation theory in the complex plane. Implementation is easy, since it uses the same "black box" as the Krylov subspace iteration itself, and the coefficients of the preconditioner may sometimes be determined adaptively.

## Preconditioners for Eigenvalue Problems

The idea is more recent and less famous here, but preconditioners can be effective for eigenvalue problems as well as for systems of equations. Some of the best-known techniques:

- *polynomial acceleration*, analogous to the polynomial preconditioning just described for systems of equations;
- *shift-and-invert Arnoldi* and the related *rational Krylov iteration*, which use rational functions of \\( A \\) in place of polynomials;
- the *Davidson* and *Jacobi-Davidson* methods, based on a kind of diagonal preconditioner.

Shift-and-invert and rational Krylov methods, for example, rest on the fact that if \\( r(z) \\) is a rational function and {{< katex >}} \{\lambda_j\} {{< /katex >}} are the eigenvalues of \\( A \\), then the eigenvalues of \\( r(A) \\) are {{< katex >}} \{r(\lambda_j)\} {{< /katex >}}. If \\( r(A) \\) can be computed with reasonable speed and its eigenvalues are better distributed for iteration than those of \\( A \\), this may be a route to fast calculation of eigenvalues.

## A Closing Note

The book ends on preconditioners because they sit at what the authors call the philosophical center of the scientific computing of the future. The traditional view in computer science is that a computational problem is finite: after a short or long calculation, one obtains the solution exactly. That view fits fewer and fewer problems. The best methods for large-scale computational problems are usually approximate, obtaining a satisfactorily accurate solution in a short time in preference to an exact one in a much longer or infinite time. Numerical analysis is primarily a branch of analysis, not algebra, even when the problems being solved come from linear algebra.

The central art, then, is transforming a problem that appears intractable into another whose solution can be approximated rapidly. For Krylov subspace matrix iterations, that art is preconditioning.
