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


## 4. Arithmetic-only strengthening at the critical box

The preceding whole-cube hypothesis can be replaced, in the critical-box proof-budget obstruction, by positivity on *all* positive squarefree integers up to \(D=T^{24+\delta}\) for any fixed \(\delta>0\). The support moduli are still squarefree odd products bounded by a fixed power of \(T\). Write
\[
f(d)=\sum_m c_m\chi_m(d),\qquad f(1)=1,\qquad f(d)\ge0
\quad(d\le D,\ d\text{ squarefree}).
\]
This is not a claim about which sign vectors the actual Carmichael candidates attain.

For completeness, average over these squarefree \(d\). For a product of \(j\) character monomials the relevant period \(q\) is the radical of the product of their moduli. Applying
\(\mu^2(d)=\sum_{\ell^2\mid d}\mu(\ell)\), terms with \((\ell,q)>1\) vanish (unless the relevant character product is constant, handled separately). For the remaining terms, a square \(\ell^2\) does not change the value of a character on a unit. Truncate at \(Y\asymp\sqrt{D/q}\) when \(q\le D\). The discarded absolute error is \(O(D/Y)\), and period completion costs \(O(qY)\). The limiting density over squarefree integers follows by the absolutely convergent Möbius sum. Thus after normalization by the number of squarefree integers, each product moment equals that in the independent ternary model with probability \(1/(p+1)\) of zero, and probability \(p/[2(p+1)]\) of each sign, up to \(O(\sqrt{q/D})\). For \(q>D\) this error bound is trivial. Prime divisibility, hence zero symbols, is incorporated in this computation.

Let \(B=\sum_m m|c_m|,\ L_2=(\sum_m|c_m|^2)^{1/2},\ A_1=\sum_m\sqrt m|c_m|\). As above, \(B\ge1,\ L_2\gg B^{-1/2}\). For \(Y=(B/L_2)^{2/3}\ge1\), Cauchy on \(m\le Y\) and the weight bound on \(m>Y\) give
\[
A_1\ll Y L_2+B/\sqrt Y\ll B^{2/3}L_2^{1/3}\ll B L_2.
\]
Consequently the error in comparing the \(j\)-th moment of \(f\) to the model is at most \(O(A_1^j/\sqrt D)\), since \(\sqrt q\) is at most the product of the square roots of the \(j\) moduli. This improves the comparison that would follow from bounding every supported modulus by its maximum.

In the ternary model the orthogonal monomials have squared norms between \((3/4)^d\) and 1, where \(d=O(\log T/\log\log T)\) is the degree. In a single coordinate with \(\mathbb E x^2=\mathbb E x^4=\sigma^2\ge3/4\), replacing \(b x\) by \(b x/\sqrt3\) in \(a+b x\) is an \(L^2\)-to-\(L^4\) contraction: expanding the fourth power gives the coefficient \(6/3=2\) of \(a^2b^2\sigma^2\), and \(\sigma^2/9\le\sigma^4\). Tensorization by Minkowski gives \(\|f\|_4\le3^{d/2}\|f\|_2\) in this model. Its second moment is thus at least \(T^{-o(1)}L_2^2\), and its third moment in absolute value is at most \(T^{o(1)}L_2^3\).

At the critical box \(W=T^{60},V=T^{54}\), suppose that the legitimate separate-modulus budget
\[
W\max(c_1,0)+V B_0,\qquad B_0=\sum_{m>1}m|c_m|,
\]
were at most \(T^{58-\epsilon_0}\) for a fixed \(\epsilon_0>0\). The positive-part convention is required when only an upper bound for the raw count is known and \(c_1\) has not yet been proved positive. It follows that \(B_0\le T^{4-\epsilon_0}\), \(\max(c_1,0)\le T^{-2-\epsilon_0}\). If \(c_1<0\), compare first moments and use empirical nonnegativity to obtain
\(|c_1|\ll(B_0+|c_1|)/\sqrt D\); hence in all cases \(B\ll T^{4-\epsilon_0}+1\). (For the nontrivial range one may take \(0<\epsilon_0<4\).)

The moment comparison for \(j=1,2,3\) has power-small error relative to \(L_2^j\), since \(B^3/\sqrt D\) is power-small. Empirical nonnegativity and Cauchy–Schwarz yield
\[
(\mathbb E_{\rm emp} f^2)^2\le
(\mathbb E_{\rm emp} f)(\mathbb E_{\rm emp} f^3),
\]
so \(\mathbb E_{\rm emp} f\ge T^{-o(1)}L_2\). First-moment comparison gives
\(c_1\gg T^{-o(1)}L_2\gg T^{-2+\epsilon_0/2-o(1)}\), contradicting the proposed budget. Thus even this weaker all-squarefree-integers positivity hypothesis does not allow a power improvement of the same weighted triangle budget in that box.

This arithmetic strengthening was derived and cross-checked separately. It still does **not** assume, or establish, positivity on a prescribed much thinner set of actual candidate kernels. Such positivity, truly joint signed cancellation, or stronger individual estimates could bypass the obstruction.
