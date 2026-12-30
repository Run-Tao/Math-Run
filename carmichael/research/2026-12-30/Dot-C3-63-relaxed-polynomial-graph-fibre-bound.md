# C3-63 — A relaxed polynomial-graph fibre estimate

**Status:** unconditional local estimate, independently reconstructed and cross-audited by AI mathematical reviewers. Applies to the unit-filtered relaxed fixed-\((a,\Delta)\) candidates, without assuming that \(\Delta\) is a square. This improves the per-curve input of C3-52/53/55. It does not provide a uniform curve cover or a generic energy estimate.

## Polynomial values in a small range

**Lemma.** Let \(F(x)=R(x)/D\) be a rational polynomial of fixed positive degree \(m\), with integer polynomial \(R\), positive minimal common denominator \(D\), and coefficients and denominator of polynomial size in \(X\). For any \(K\ge1\),
\[
\#\{x\in\mathbb Z:F(x)\in\mathbb Z,\ |F(x)|\le K\}
\ll_{m,\varepsilon} X^\varepsilon(1+K^{1/m}).
\]

**Proof.** For each prime power \(p^e\parallel D\), the coefficients of \(R\) are not all divisible by \(p\), by minimality of \(D\). Put \(e_0=\lceil e/m\rceil\). The roots \(R(x)\equiv0\bmod p^e\) occupy at most \(m\) classes modulo \(p^{e_0}\). Indeed, if \(m+1\) roots \(x_0,\ldots,x_m\) were distinct modulo \(p^{e_0}\), interpolate \(R\) at these integers. In every Lagrange interpolating polynomial the denominator product \(\prod_{j\ne i}(x_i-x_j)\) has valuation at most \(m(e_0-1)<e\), while \(R(x_i)\) is divisible by \(p^e\). Thus all coefficients of \(R\) would lie in \(p\mathbb Z_{(p)}\), a contradiction.

By CRT the permitted integers occupy at most \(m^{\omega(D)}\ll_{m,\varepsilon}X^\varepsilon\) classes modulo
\[
L=\prod_{p^e\parallel D}p^{\lceil e/m\rceil},\qquad D\mid L^m .
\]
This includes \(D=1\), with \(L=1\). In any class write \(x=x_0+Lj\), \(j\in\mathbb Z\). The leading coefficient of \(F(x_0+Lj)\) has absolute value \(|R_m|L^m/D\ge1\). Over \(\mathbb C\), factor this degree-\(m\) polynomial as \(c\prod_{i=1}^m(j-z_i)\). If its absolute value is at most \(K\), at least one complex root satisfies
\[
|j-z_i|\le (K/|c|)^{1/m}\le K^{1/m}.
\]
Thus real \(j\) belongs to one of at most \(m\) intervals of length \(2K^{1/m}\), centered at the real parts of these roots. Each interval contains \(O(1+K^{1/m})\) integers. Sum over the CRT classes. \(\square\)

## Application to relaxed fixed-discriminant fibres

Fix \(a>0,\Delta>0\), let \(Q=(s^2+4as-\Delta)/4>0\). Candidates satisfy
\[
hQ=(1+a^2k)s+a,\qquad s\mid h\Delta+4a,
\quad 0<h,\quad 1\le k\ll K .
\]
On a specified polynomial graph \(h=P(s)/d\), take integer \(P\) with minimal common denominator \(d>0\), degree \(r\) bounded, and polynomial-height coefficients. The last divisibility implies
\[
s\mid \Delta P(0)+4ad .
\]
If the right side is nonzero, the divisor bound already gives \(O_\varepsilon(X^\varepsilon)\) points, since each \(s\) determines \(h,k\).

Otherwise \(\Delta P(0)+4ad=0\). If \(r=0\), this would force the constant \(h=-4a/\Delta<0\), impossible. Thus \(r\ge1\). The full equation yields the rational polynomial
\[
k(s)=
\frac{(P(s)/d)(s^2+4as-\Delta)-4(s+a)}{4a^2s}.
\]
The numerator has zero constant term by the exceptional identity, so the quotient is genuinely a polynomial of degree \(r+1\) with nonzero leading coefficient \(P_r/(4a^2d)\). Its coefficients and minimal denominator are of polynomial height in \(X\), because the degree is bounded and all input integers are of polynomial size.

Applying the lemma to this polynomial and the condition \(k(s)\in\mathbb Z,\ 1\le k(s)\ll K\) proves that each specified polynomial graph contributes
\[
\boxed{O_{r,\varepsilon}\bigl(X^\varepsilon(1+K^{1/(r+1)})\bigr)}
\]
relaxed candidates, even in the exceptional intercept case. This does not need any radical condition on \(\Delta\), its being a square, or a distribution hypothesis.

Combining with the earlier separately proved C3-52/53/55 arguments:
- a specified reduced rational graph with nonconstant denominator still has the divisor-many bound;
- a specified nonparabolic irreducible conic in \((s,h)\) has the norm-equation divisor bound;
- in a parabolic conic with nonzero coefficient of \(h\) in its squared linear form, the primitive polynomial gcd cancellation of C3-55 gives divisor-many points;
- in the other parabolic orientation \(h\) is a quadratic polynomial in \(s\), now bounded by \(O_\varepsilon(X^\varepsilon(1+K^{1/3}))\).

Thus every *specified* irreducible degree-two conic of polynomial coefficient height in \((s,h)\) has at most \(O_\varepsilon(X^\varepsilon(1+K^{1/3}))\) relaxed fixed-\((a,\Delta)\) fibre points. A line has the degree-one graph bound \(O_\varepsilon(X^\varepsilon(1+K^{1/2}))\) or the earlier divisor-many bound, as appropriate.

At the critical box \(K=T^3\), every conic costs \(O_\varepsilon(T^{1+\varepsilon})\), for all relaxed positive discriminants, not only actual squares. Therefore a hypothetical uniform cover of every relevant relaxed fixed-\((a,\Delta)\) fibre by \(O(T^{2-\theta})\) such conics would give a strict fibre cap \(O_\varepsilon(T^{3-\theta+\varepsilon})\), and hence a same-a collision energy saving via \(E_{\rm same-a}\le W\max n_a(\Delta)\). A cover allowing arbitrary line components must also control their total cost, using the line bound above. Uniformity in the relevant difficult-box neighborhood is necessary for a global exponent transfer. No such cover is proved.

The root and independent mathematical agents reviewed the polynomial integrality/resultant and root-spacing arguments. This proof is distinct from the existing manuscript and from finite numerical checks.
