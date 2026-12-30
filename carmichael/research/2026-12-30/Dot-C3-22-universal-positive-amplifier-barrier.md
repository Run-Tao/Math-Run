# Dot-C3-22 — A weighted barrier for universal nonnegative probe amplifiers

2026-12-30. Exact functional-analytic observation, independently audited by two agents. This is an obstruction to a specific independent-triangle square-sieve proof budget, **not** a lower bound for any actual character correlation or for \(C_3(X)\).

## 1. A modulus-weighted inequality

Let \(\mathcal P\) be any finite set of distinct odd prime probes, not required to have comparable sizes. Write a real multilinear polynomial on the sign cube as
\[
f(x)=\sum_{m} c_m\prod_{p\mid m}x_p,
\]
where the distinct squarefree support moduli \(m\) are products of subsets of \(\mathcal P\), including \(m=1\). Assume:
- \(f(x)\ge0\) at every \(x\in\{-1,1\}^{\mathcal P}\);
- \(f(1,\ldots,1)=1\);
- all supported moduli satisfy \(m\le X^C\) for a fixed constant \(C\).

Let \(u=c_1=\mathbb E f\) under uniform independent signs, and \(B_f=\sum_m m|c_m|\). Then
\[
\boxed{u^2B_f\ge X^{-o(1)}.}
\tag{1}
\]
The \(o(1)\) is uniform in the probe family and polynomial coefficients, for fixed \(C\).

Indeed the degree \(d=\max_{c_m\ne0}\omega(m)=O_C(\log X/\log\log X)\), because a product of \(d\) distinct primes is at least \((d+1)!\). Bonami's inequality gives \(\|f\|_4\le3^{d/2}\|f\|_2\) (see Ryan O'Donnell, [Analysis of Boolean Functions, Chapter 9](https://arxiv.org/abs/2105.10386)). Interpolating \(L^2\) between \(L^1\) and \(L^4\) and using positivity yields \(\|f\|_2\le3^d u\).

The normalization gives \(B_f\ge\sum_m|c_m|\ge1\). The sum of absolute values of coefficients with \(m>2B_f\) is at most \(1/2\). The remaining coefficients therefore have absolute sum at least \(1/2\), and at most \(2B_f\) possible indices. Cauchy–Schwarz and Walsh orthogonality give
\[
\tfrac12\le \sqrt{2B_f}\,\|f\|_2\le \sqrt{2B_f}\,3^d u.
\]
Thus \(u^2 B_f\ge (8\cdot3^{2d})^{-1}=X^{-o(1)}\), proving (1), even for growing degree and heterogeneous prime scales.

If all supported moduli are at most \(R\), the same proof by Cauchy directly yields \(u\ge R^{-1/2-o(1)}\). For a fixed degree and \(M\) probes it yields \(u\gg_d M^{-d/2}\).

## 2. Consequence for the old triangle-bound proof budget

In the C3-14 square sieve, write the nominal raw count and linear-in-modulus completion bounds as \(W=MC,\ V=KH^{3/2}\). Ignoring other nonnegative error charges, a universal positive amplifier estimated by summing the **absolute cost of each nonconstant modulus separately** has proof budget
\[
Wu+V\sum_{m>1}m|c_m|=Wu+V(B_f-u).
\]
For \(u<1/2\), this is at least \(Wu+(V/2)B_f\), so by (1) its optimized value is bounded below by \(X^{-o(1)}W^{2/3}V^{1/3}\). If \(u\ge1/2\), the diagonal budget alone is at least \(W/2\), which has the same implication whenever \(W\ge V\).

At the \(T^{169}\) critical box, \(W=T^{60},V=T^{54}\); this gives a \(T^{58-o(1)}\) lower bound on the **expression used in this proof strategy**, exactly the square-sieve balancing exponent. Merely increasing the degree, adjusting coefficients (including signed Walsh coefficients), or using different prime sizes cannot improve this expression. It says nothing about a better raw count or a sharper nonconstant character estimate. Crucially, it is not a lower bound on the actual mathematical sums, which may cancel across moduli, parameters, or weights.

Multilinearity also ensures positivity on \([-1,1]^{\mathcal P}\) by averaging over sign extensions when some coordinates are zero. A positive square among the original candidates has all nonzero symbols equal to \(+1\); at most \(O(\log X/\log\log X)\) distinct prime coordinates can be zero because of primes dividing the polynomially bounded integer \(2hG\). Its amplifier value is at least \(2^{-O(\log X/\log\log X)}f(1)=X^{-o(1)}\). Thus such zero coordinates do not change the exponent of this universal-amplifier argument. This reasoning requires a multilinear polynomial; repeatedly using \(x_p^2=1\) at zero-valued coordinates would be invalid.

## 3. What the barrier does not exclude

Positivity on the actual sign configurations of the candidate family is potentially much weaker than positivity on the complete cube. As an exact elementary illustration, suppose the positive squarefree kernels under study consist only of \(\{1,2,3,6\}\), and none of the probes \(5,7,11,23\) divide the tested integer. These primes realize all four Legendre character patterns of \((2,3)\). Then
\[
f(x)=\tfrac14(x_5+x_7+x_{11}+x_{23})
\]
is 1 on kernel 1 and 0 on kernels 2, 3, 6. It is nonnegative on these actual sign vectors but is not nonnegative on the full cube; its uniform-cube mean is zero. This exhibits precisely why an arithmetic restriction of the sign set could bypass the theorem.

Such a restricted kernel family has not been established for the Carmichael candidates. Other ways around the barrier include cancellation before triangle inequalities, a modulus-specific stronger analytic estimate, or a genuinely different parametrization. No claim of a universal impossibility theorem or a new global counting exponent follows from (1).
