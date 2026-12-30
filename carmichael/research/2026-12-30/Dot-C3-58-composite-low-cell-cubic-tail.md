# C3-58 — Composite-modulus low-cell occupancy and cubic carry-tail bounds

**Status (2026-12-30):** unconditional local bounds for multiplicities within the same residue cell, independently reconstructed and reviewed by two AI mathematical agents and the coordinating reviewer. No estimate for collisions across different cells or further global counting exponent is proved.

## 1. Affine-cell counting lemma

Let \(a\ge3\) be any integer, including even composite moduli. For each pair of units \(x,y\bmod a\), choose contiguous integer intervals for \(i,j,v\) of lengths \(O(I),O(J),O(V)\), and an arbitrary offset \(C_{x,y}\bmod a\). Define
\[
n(x,y)=\#\{(i,j,v): x^2i+y^2j+v\equiv C_{x,y}\pmod a\}.
\]
Write \(R=\max(I,J)\ge1\). Assume \(R\le V\), all lengths polynomial in an ambient \(X\), and \(C_0 RV<a\) for a sufficiently large absolute constant \(C_0\) (absorbing the fixed interval length constants and all minors below).

Then
\[
\sum_{x,y\bmod a}^{*} n(x,y)^2
\ll_\varepsilon X^\varepsilon\bigl(a^2+a R^2V+(R^2V)^2\bigr).
\]
At the critical scales \(a\asymp T^4,R\asymp T,V\asymp T^2\), the bound is \(\ll_\varepsilon X^\varepsilon a^2\). In fact under the additional exact scale hypothesis \(R^2V\asymp a\) (absolute constant comparability) we have the tail and third-moment bounds
\[
\#\{(x,y):n(x,y)\ge L\}\ll_\varepsilon X^\varepsilon \frac{a^2}{L^3},\qquad
\sum_{x,y}^{*} n(x,y)^3\ll_\varepsilon X^\varepsilon a^2\quad (L\ge1).
\]
The bounds are independent of the offsets and location of the intervals.

### Homogeneous direction counts, all moduli

For a nonempty cell anchor at one solution; differences obey
\(x^2 d_1+y^2 d_2+d_3\equiv0\bmod a\)
and lie in a centered box of horizontal sizes \(O(R)\), vertical size \(O(V)\). No nonzero difference has both horizontal coordinates zero because \(O(V)<a\). Write \(d=g u\) with primitive integer triple \(u\), \(g\ge1\). The congruence reduces to one modulo \(m=a/(g,a)\); if compatible in \(X_1=x^2,X_2=y^2\), then \((u_1,u_2,m)=1\) since any common prime would divide all three primitive coordinates. Thus it has \(m\) solutions modulo \(m\), at most \(a(g,a)\) lifts modulo \(a\), and at most \(a(g,a)X^\varepsilon\) pairs of unit square roots (the odd-prime-power root bound two and the 2-power bound four, CRT).

For a single direction of scaled length \(\le u_0=O(1)\) in the box with normalized lengths \(R,R,V\), some horizontal entry is nonzero, so \(g\ll u_0R\). The number of primitive triples at this scale is \(O(u_0^3R^2V/g^3)\): all three normalized coordinate bounds after division by \(g\) are at least a positive constant since \(V\ge R\). Summing the preceding solution bound using \((g,a)\le g\) and \(\sum g^{-2}<\infty\) gives
\[
\#\{\text{cells containing some nonzero direction of scale }\le u_0\}
\ll_\varepsilon X^\varepsilon a R^2V\,u_0^3.
\]

For two independent homogeneous directions in nested scaled boxes of radii \(u_0\le v_0\le O(1)\), their horizontal determinant \(D=d_1e_2-d_2e_1\ne0\). Otherwise eliminating the two coefficients in the homogeneous congruences shows the other two minors divisible by \(a\), and all have absolute value \(<a\) under the small-minor condition. All minors would vanish, contradicting independence.

Put \(R_1=u_0R,R_2=v_0R\), with \(R_2\ge R_1\). Compatible horizontal equations form an affine linear system in \(X_1,X_2\bmod a\); Smith normal form bounds the number of pairs by \((s_1,a)(s_2,a)\le(D,a^2)\), where \(s_1s_2=|D|\) in absolute value. Unit square roots cost \(X^\varepsilon\) as above. For fixed nonzero determinant \(D\), the number of horizontal matrices is \(\ll R_1R_2\tau(|D|)\). Indeed write the first row as \(r(p,q)\) with \((p,q)=1\), \(r\mid D\), and \(t=\max(|p|,|q|)\ll R_1/r\). For each primitive direction in a shell \(t\) (at most \(O(t)\)), the second row lies on a line with primitive step \((p,q)\), hence has \(O(1+R_2/t)\) possible entries in its box. Sum over shells and \(r\mid D\), using \(R_1\le R_2\), to obtain the stated bound. Factors from the integer endpoints are harmless as a nonzero row requires its first scale to be bounded below.

Sum over \(0<|D|\ll R_1R_2\). Divisor expansion gives \(\sum (D,a^2)\ll R_1R_2\tau(a^2)\); use the number of nonzero multiples of each divisor not exceeding the determinant range, so no endpoint \(+1\) loss. Vertical entries cost \(O(u_0 V v_0 V)\). Therefore the number of cells admitting such an independent pair is
\[
\ll_\varepsilon X^\varepsilon R^4V^2(u_0v_0)^3.
\]

### Second moment by differences

Choose one solution per nonempty cell and count nonzero homogeneous differences; then \(n\le1+D_{x,y}\), where \(D_{x,y}\) is their box count. The single-direction argument summed over directions gives \(\sum D_{x,y}\ll X^\varepsilon a R^2V\). In \(\sum D_{x,y}^2\) the independent horizontal pairs cost \(\ll X^\varepsilon(R^2V)^2\) by the matrix computation above. If the horizontal determinant vanishes and the equations are compatible, the other minors vanish by the same size argument, so the directions are integer multiples \(r u,t u\) of one primitive triple. Joint compatibility reduces to the congruence modulo \(a/(r,t,a)\) and gives at most \(a(r,t,a)X^\varepsilon\) unit-root pairs. For each primitive direction let \(L_u\) be the maximum multiplier whose triple lies in the difference box. Divisor expansion \(\sum_{1\le |r|,|t|\le L_u}(r,t,a)\ll X^\varepsilon L_u^2\) follows from \(\sum_{d\mid a} d\lfloor L_u/d\rfloor^2\). There are \(\ll R^2V/2^{3j}\) primitive directions with \(L_u\ge2^j\), as \(L_u\ll R\le V\), so dyadic summation gives \(\sum L_u^2\ll R^2V\). This bounds the proportional contribution by \(X^\varepsilon aR^2V\). Add the at most \(a^2\) cells to conclude the asserted second moment.

### Cubic occupancy tail at exact critical volume

Now assume \(R^2V\asymp a\). Normalize the homogeneous lattice by dividing coordinates by \(R,R,V\). Its covolume is \(a/(R^2V)\asymp1\), as the congruence has coefficient one of the vertical coordinate. Its successive minima \(\lambda_1\le\lambda_2\le\lambda_3\) have product comparable to one by Minkowski's second theorem, in dimension three with fixed norm. A translate of a fixed-size box contains at most \(O(\prod_i (1+\lambda_i^{-1}))\) lattice points (translate by an occupied point and use the usual successive-minima lattice point bound, or a reduced integer basis as in the main manuscript). If \(\lambda_3\le1\) this gives \(n=O(1)\). Otherwise \(n\ge L\) for sufficiently large \(L\) forces either \(\lambda_1\ll1/L\), or \(\lambda_2\le1<\lambda_3,\ \lambda_1\lambda_2\ll1/L\). First case: the single-direction bound is \(O_\varepsilon(X^\varepsilon a^2/L^3)\). Second: choose dyadic scales \(u_0\le v_0=O(1)\) for the first two minima with \(u_0v_0\ll1/L\); the two-direction estimate gives the same bound after the \(O((\log X)^2)\) choices. Only polynomially bounded scales are populated by nonzero integer vectors. This proves the tail for all \(L\ge1\) after adjusting constants. Summing \(L^3\) times the dyadic tails proves the stated cubic moment.

## 2. Application to the mod-a³ carry chart

Use the exact separable congruence of C3-47 and C3-51. Set \(\eta_a=0\) for odd \(a\), \(\eta_a=a^3/2\) for even \(a\); define \(\psi_a(u)=\bar u-(a/2)\bar u^2\bmod a^3\) (inverse 2 odd, ordinary integer \(a/2\) even), and \(\phi_0(h)=h+(a/2)h^2\). Actual triples satisfy
\[
\phi_0(h)-\psi_a(b)-\psi_a(c)-\eta_a\equiv a^2kh\pmod{a^3}.
\]
For unit residues \(b_0,c_0\bmod a\), put \(x=\bar b_0,y=\bar c_0\bmod a\), \(h_0\equiv x+y\bmod a\), and write \(b=b_0+ai,c=c_0+aj,h=h_0+av\). Reducing modulo \(a^2\), the expansions of \(\psi_a\) have derivatives \(-a x^2 i,-a y^2 j\), while \(\phi_0(h)\equiv\phi_0(h_0)+av\bmod a^2\). (The even offset \(\eta_a\) vanishes modulo \(a^2\).) Hence
\[
x^2 i+y^2j+v\equiv C_{x,y}\pmod a.
\]
For each low triple satisfying this congruence define its carry by dividing the numerator in the displayed mod-\(a^3\) congruence by \(a^2\), taking the result modulo \(a\), and denote its multiplicity by \(w_{x,y}(D)\). This definition is independent of selected integral lifts of the phases, since their ambiguity is a multiple of \(a^3\). Necessarily \(\sum_D w_{x,y}(D)=n(x,y)\) and thus
\[
\sum_{x,y,D}w_{x,y}(D)^j\le\sum_{x,y}n(x,y)^j\ll_\varepsilon X^\varepsilon a^2 \qquad (j=2,3)
\]
at the critical box. This counts same-low-cell collisions, even with a fixed carry; pairs with swapped low residues can be combined at constant cost. It does not count all cross-cell collisions sharing \(h_0\).

For actual tuples \((h,a)=(s,a)=g\) follows by reducing the original normalization modulo \(a\) with \(bc\) a unit. Large \(g\ge G\) contributes \(\ll_\varepsilon X^\varepsilon MC/G\) by fixing \(a,k,s\), with \(a,s\) multiples of \(g\), then using divisor-many \(h\). On retained \(g<G=T^\delta\), with \(\delta<1\) at the critical scale, the congruence \(D\equiv k h_0\bmod a\) fixes \(k\bmod a/g\) and \(K=T^3\ll a/g\), giving at most one \(k\) per retained low triple. This does not make the low-cell count itself a strict improvement over \(T^{12}\); the generic interaction of different low residue cells remains open. The cubic estimate was proved under exact constant-volume comparability; quantitative neighborhood use should allow the corresponding scale losses or re-establish the minima bounds, not assert uniformity over arbitrary boxes.
