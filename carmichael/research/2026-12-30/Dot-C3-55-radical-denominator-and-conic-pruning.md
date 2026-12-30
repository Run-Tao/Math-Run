# C3-55 — Radical denominators, special-point pruning, and sharper conic fibres

**Status (2026-12-30):** unconditional restricted fibre refinements, cross-checked by independent AI reviewers. A uniform generic curve cover is still unproved. This supplements C3-52/53 separately from the \(12/35\) manuscript.

At the critical \(T^{35}\) scales use the same unit-filtered candidates and notation \(hQ=ts+a,\ s\mid h\Delta+4a,\ Q=(s^2+4as-\Delta)/4>0\) with \(A=T^4,C=T^5,M=T^7,K=T^3\). For actual tuples \(\Delta=v^2\) with positive integer \(v=c-b\ll C\).

## 1. Actual-square pruning and radical denominator

Fix a small positive \(\delta\) and use cutoffs \(D_0=T^{5-\delta},G=T^\delta\). Discard actual squares with \(v<D_0\), with \((v,a)>G\), or with full powerful part \(v_{\rm pow}>G\) (the product of the full prime powers of exponent at least two). All removed actual tuples have strictly smaller power counts:
- \(v<D_0\): use the fixed-discriminant bound \(w(v^2)\ll_\varepsilon M X^\varepsilon\) for at most \(D_0\) choices.
- \((v,a)>G\): count \(a,v\) by common divisors, \(\ll_\varepsilon AC X^\varepsilon/G\); for each \(a,v\) there are at most \(K X^\varepsilon\) candidates by C3-50.
- \(v_{\rm pow}>G\): the largest square dividing \(v\) is at least \(v_{\rm pow}^{2/3}>G^{2/3}\). Thus count \(v\)'s divisible by \(d^2\) with \(d>G^{1/3}\) by \(\sum_{d>G^{1/3}}O(C/d^2)\ll C/G^{1/3}\). Multiply by \(M X^\varepsilon\).

For the retained actual squares,
\[
\operatorname{rad}\left(\frac{\Delta}{(\Delta,4a)}\right)
\ \ge\ \frac{\operatorname{rad}(v)}{2(v,a)}
\ \ge\ \frac{v}{2G^2}\ \gg D_0/G^2 .
\]
Indeed any prime of \(v\) lost completely from the radical on the left satisfies \(p^{2v_p(v)}\mid 4a\); their product is bounded by \(2(v,a)\). And \(\operatorname{rad}(v)\ge v/v_{\rm pow}\).

In the polynomial graph \(h=P(s)/d\) of C3-52 where \(d\) is the primitive denominator, the exceptional identity \(\Delta P(0)+4ad=0\) forces \(\Delta/(\Delta,4a)\mid d\). Each prime dividing \(d\) admits at most \(\deg P\) roots mod that prime (since the polynomial has at least one unit coefficient there); hence the roots occupy \(X^\varepsilon\) classes modulo \(\operatorname{rad}(d)\), by CRT. This proves that **any fixed-degree polynomial graph** for the retained actual square fibres contributes at most
\[
\ll_\varepsilon X^\varepsilon(1+CG^2/D_0)
\ll_\varepsilon T^{3\delta+\varepsilon}.
\]
The non-exceptional case and rational graphs with a nonconstant reduced denominator have the earlier divisor-many bound. The estimate uses macroscopic square discriminants with large repeated factors and common gcds removed; it must not be applied to all non-square relaxed candidates without a necessary radical filter.

## 2. Special intercept of a bounded auxiliary curve

For any specified nonvertical irreducible plane curve \(F(s,h)\in\mathbb Z[s,h]\) of fixed degree and polynomial-size coefficients, let \(d_h=\deg_hF\). Since \(s\mid h\Delta+4a\), multiply the equation by \(\Delta^{d_h}\) and reduce modulo \(s\) to obtain
\[
s\mid R:=\Delta^{d_h} F(0,-4a/\Delta).
\]
The integer \(R\) has polynomial size. If \(R\ne0\), there are divisor-many \(s\)'s and at most \(d_h\) values of \(h\) per \(s\), because an identically vanishing specialization at an integer \(s_0\) would imply the vertical factor \(s-s_0\), contrary to the hypothesis. A vertical line itself has at most \(O(1)\) candidates under the C3-53 unit and critical-scale restrictions.

If \(R=0\), the nonvertical irreducible curve passes through the special rational point \((0,-4a/\Delta)\). The polynomial \(F(0,h)\) is not identically zero (otherwise \(s\) divides \(F\)). The rational-root theorem forces \(\Delta/(\Delta,4a)\) to divide its leading coefficient. In particular any auxiliary polynomial of this kind with that leading coefficient smaller in absolute value than the reduced denominator excludes the exceptional intercept. This is an exact arithmetic criterion for an auxiliary determinant construction, not the construction itself.

## 3. Stronger parabola argument

In the rank-one quadratic case of C3-53, use unimodular coordinates \(x=us+vh,\ y=ws+zh\) so \(y=P(x)/d\) is a quadratic rational polynomial. (The \(v\) in these coordinates is just an integer coefficient, separate from the actual square root above.) Then
\(s=P_s(x)/d,\ h=P_h(x)/d\) are rational polynomials of degrees at most two with integer numerators. At actual candidate points \(s>0\), divisibility gives
\[
P_s(x)\mid \Delta P_h(x)+4ad=:Q_1(x)
\]
because \(s\mid h\Delta+4a\).

If \(v\ne0\), \(P_s\) has degree two. Cancel a primitive integer polynomial greatest common divisor of \(P_s,Q_1\) (Gauss's lemma gives integer quotients, ignoring constant contents). The common factor does not vanish at these points since \(s>0\). The remaining divisor cannot be constant: that would mean \(P_s\) divides \(Q_1\) as a rational polynomial, and the degree at most two implies \(Q_1=cP_s\) or \(Q_1=0\) identically. This would force \(\Delta h+4a=c s\) identically on an irreducible parabola, impossible because it is a nonzero affine-linear relation on the invertible coordinate change with nonzero quadratic term. The remaining nonconstant divisor is coprime to the remaining dividend over \(\mathbb Q\); its value consequently divides a nonzero polynomial-size integer Bézout resultant. Only divisor-many values of \(x\) are possible. This improves the earlier \(O(\sqrt C)\) bound for this orientation to \(O_\varepsilon(X^\varepsilon)\). If \(v=0\), the curve is a quadratic polynomial graph \(h(s)\); use C3-52 generally or the radical denominator bound above on the retained square fibres.

Together with the nonparabolic norm-equation argument of C3-53, every specified irreducible conic now has at most \(O_\varepsilon(T^{3\delta+\varepsilon})\) retained actual square-fibre points on these scales.

## 4. Optional optimization of the small-discriminant bound

The already proved C3-52 bound
\[
w(\Delta)\ll_\varepsilon X^\varepsilon[A G^2(1+H\Delta/C)+M/G]
\]
is optimized by \(G=(K/(1+H\Delta/C))^{1/3}\), provided \(1+H\Delta/C\le K\). This yields
\(w(\Delta)\ll_\varepsilon MX^\varepsilon((1+H\Delta/C)/K)^{1/3}\).
For small positive \(\Delta\le T^{2-\delta}\), \(0<\delta<2\), it improves the conservative exponent loss from \(\delta/4\) to \(\delta/3\). This estimate is still only a small-discriminant statement.

No uniform cover by a sufficiently small collection of these graphs or conics has been proved. The pruning of actual squares and conditional curve-cover goal are separate from the full relaxed same-a collision-energy hypothesis; neither supplies that analytic estimate or an improved global exponent by itself.
