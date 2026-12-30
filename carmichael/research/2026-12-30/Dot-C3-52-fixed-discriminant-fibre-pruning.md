# C3-52 — Fixed-discriminant fibre pruning: small discriminants and rational arcs

**Status (2026-12-30):** unconditional restricted fibre estimates, independently cross-checked by AI mathematical reviewers. A proposed generic curve-cover estimate remains unproved. These results do not prove the energy hypothesis of C3-50 or a new global exponent.

Use the critical box \(X=T^{35}, A=T^4,B=C=T^5,M=T^7,H=T^6,K=T^3\). As in C3-50 choose relaxed integer quadruples \(a,k,s,h\) with \(hQ=ts+a,\ t=1+ka^2,\ q=Q-as>0,\ \Delta=s^2-4q>0\), retaining \((q,as)=1\). These conditions hold for the actual tuples in the normalization. Write \(w(\Delta)\) for the multiplicity across all \(a\), and \(n_a(\Delta)\) for the fixed-\(a\) multiplicity.

## 1. Small positive discriminants

Set
\[
r=\frac{h\Delta+4a}{s}=h(s+4a)-4t\in\mathbb Z_{>0},
\qquad r\ll1+H\Delta/C.
\]
We have \(g=(a,s)=(a,h)\) by \(hq\equiv s\bmod a\), since \((q,a)=1\). The exact identity implies \(r\equiv-4\bmod g^2\). In fact \((r,a)=(\Delta,a)\):
- If a prime \(p\mid a\) does not divide \(g\), reduce \(rs=h\Delta+4a\) and \(hq\equiv s\bmod p^{v_p(a)}\); then \(r\equiv\Delta/q\), giving equal truncated valuations.
- If \(p\mid g\) is odd, \(r\equiv-4\bmod p\) and \(\Delta\equiv-4q\bmod p\) are both units.
- If \(v_2(g)\ge2\), \(r\equiv-4\bmod16\), and \(s^2-4q\) has valuation exactly 2 because \(q\) is odd. If \(v_2(g)=1<v_2(a)\), then \(s/2,h/2\) are odd; divide \(rs=h\Delta+4a\) by 2 and reduce mod \(2^{v_2(a)}\). The term \(2a\) vanishes and the two truncated valuations coincide. If \(v_2(g)=v_2(a)=1\) both are even. This exhausts the cases.

Eliminate \(h\) and use \(t=1+ka^2\):
\[
r s^2+4a(r-1)s-16a^2-\Delta(r+4)=4a^2\Delta k.
\]
Multiply by \(4r\) and complete the square modulo \(a^2\):
\[
(2rs+4a(r-1))^2\equiv4r\Delta(r+4)=:D_0\pmod{a^2}.
\]
For \((a,\Delta)\le G\), the map \(s\mapsto2rs+4a(r-1)\) has at most \(2G^2\) preimages per residue modulo \(a^2\), since \((2r,a^2)\le2(r,a)^2\). The number of square roots of \(D_0\) modulo \(a^2\) is \(\ll_\varepsilon X^\varepsilon\sqrt{(a^2,D_0)}\), by prime-power root counts including 2. As \(C\ll a^2\) in the critical box, at most \(O(1)\) candidates in the \(s\)-interval occupy one residue, and \(s\) then fixes \(h,k\).

For each \(r,\Delta\), the positive integer \(D_0\) is of polynomial size. Divisor expansion gives
\[
\sum_{a\asymp A}\sqrt{(a^2,D_0)}
\le\sum_{d\mid D_0}\sqrt d\,\#\{a\asymp A:\prod_{p^e\parallel d}p^{\lceil e/2\rceil}\mid a\}
\ll_\varepsilon X^\varepsilon A,
\]
because the required divisor is at least \(\sqrt d\), and positive multiples below \(2A\) number at most \(2A\) divided by the divisor (not an additional endpoint 1). Thus
\[
w_{(a,\Delta)\le G}(\Delta)\ll_\varepsilon X^\varepsilon A G^2(1+H\Delta/C).
\]
For \((a,\Delta)>G\), there are at most \(AX^\varepsilon/G\) choices for \(a\) by divisor expansion in the fixed positive \(\Delta\). C3-50 proves \(n_a(\Delta)\ll KX^\varepsilon\) by a nonzero resultant. Therefore the complementary multiplicity is \(\ll_\varepsilon M X^\varepsilon/G\).

For \(0<\delta<2\) and \(1\le\Delta\le T^{2-\delta}\), take \(G=T^{\delta/4}\). The two bounds give
\[
w(\Delta)\ll_\varepsilon T^{7-\delta/4+\varepsilon}.
\]
This gives a genuine improvement on the trivial fixed-discriminant fibre bound \(MX^\varepsilon\) only for small positive discriminants. A small squarefree kernel of a large \(\Delta\) is **not** the same condition. Generic \(\Delta\asymp T^{10}\) remains open.

## 2. Counting points on a given rational arc, for fixed (a,Δ)

Restrict the candidates at fixed \(a,\Delta>0\) to a rational graph \(h=P(s)/D(s)\), where \(P,D\) are coprime integer polynomials of bounded degree, polynomial-size coefficients and \(D(s)\ne0\) at the points. The following result concerns each specified graph separately.

If \(D\) is nonconstant, a nonzero integer Bézout resultant can be chosen of polynomial size (by the bounded-degree Sylvester matrix). Since \(h\) is integral, \(D(s)\mid P(s)\), hence \(D(s)\) divides that resultant. There are divisor-many possible nonzero values of \(D(s)\) and boundedly many \(s\)'s per value. Thus the arc has \(O_\varepsilon(X^\varepsilon)\) candidates.

If \(D=d>0\) is constant, choose a minimal common denominator (the coefficients of \(P\) together with \(d\) have gcd one). From \(s\mid h\Delta+4a\) we obtain
\[
s\mid R=\Delta P(0)+4ad.
\]
If \(R\ne0\), the divisor bound again suffices. If \(R=0\), then \(d\) is a multiple of \(\Delta/(\Delta,4a)\). Let \(r_0\ge1\) be a fixed upper bound on the degree of \(P\). For each \(p^e\parallel d\), roots of \(P\bmod p^e\) occupy at most \(r_0\) classes mod \(p^{\lceil e/r_0\rceil}\): otherwise choose \(r_0+1\) roots in different such classes and interpolate using Lagrange polynomials. Each denominator product has \(p\)-valuation at most \(r_0(\lceil e/r_0\rceil-1)<e\), while the corresponding value of \(P\) is divisible by \(p^e\). Every coefficient of the interpolated polynomial is then divisible by \(p\) in the local ring, contradicting the minimal denominator. This also covers constant polynomials via any positive degree bound. CRT yields at most \(r_0^{\omega(d)}\) classes of modulus at least \(d^{1/r_0}\). Thus
\[
\#\{\text{points on the specified polynomial graph}\}
\ll_\varepsilon X^\varepsilon\left(1+\frac C{(\Delta/(\Delta,4a))^{1/r_0}}\right)
\]
in the zero-constant case. Each \(s\) fixes \(h\) and then \(k\). For \(\Delta\asymp T^{10},a\asymp T^4\), \(\Delta/(\Delta,4a)\gg T^6\); degree at most two costs \(O_\varepsilon(T^{2+\varepsilon})\), strictly below the trivial \(K=T^3\) fibre bound. Nonpolynomial rational graphs have the divisor-many bound already shown.

This suggests a precise further research goal: cover the generic fixed-\((a,\Delta)\) fibre by a sufficiently small number of such bounded-degree rational or polynomial graphs. No such uniform cover is established. Merely finding individual lines or doing interpolation on finite samples is not a valid proof of a generic count or of the energy bound.
