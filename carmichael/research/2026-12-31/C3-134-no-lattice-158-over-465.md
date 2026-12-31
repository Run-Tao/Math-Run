# C3-134: Stronger coefficient heights yield \(1/3+1/155\)

**Internally AI-cross-audited proof candidate, 31 December 2026.**
\[
C_3(X)\ll_\varepsilon X^{158/465+\varepsilon}
=X^{1/3+1/155+\varepsilon}.
\]
This is a direct no-affine-lattice transfer, strengthening [C3-133](C3-133-no-lattice-149-over-438.md). The preceding analytic chain remains subject to human review. We retain the notation, primitive shear, projected curve and weighted determinant formula of C3-133. Put \(B=\beta+\gamma,\ D_0=2\alpha+\beta-\gamma,\ \delta=\min(\beta+2\alpha-2\gamma,\gamma-u)\).

## 1. Pure top and rational graph

For a primitive absolutely irreducible degree \(d\ge2\) factor \(G\) through \(P_*\), let \(p\ne0\) be its coefficient of \(x^d\). Rational-root divisibility for \(\alpha_N^jG(x,y_*)\), a nonzero integer polynomial of degree \(d\), gives \(A_0\mid p\) (since \(\gcd(A_0,\alpha_N)=1\)). Thus the ordinary curve exponent is at most \(\max(0,(dK-\beta)/d^2)\).

For \(j=1\), nonconstant denominators cost divisor-many points as in C3-133. For constant denominator \(d_0\) write \(G=P_0(x)+d_0y\), \(n=\deg P_0\ge1\). From \(G(P_*)=0\), \(\alpha_N\mid d_0\) and \(A_0\mid p_n\), the leading coefficient of \(P_0\). The interpolation argument of C3-133 gives subpower-many classes of stride at least \(|d_0|^{1/n}\). Meanwhile \(|P_0(x)|\ll |d_0|X^K\), so by factoring over \(\mathbb C\), the real \(x\) lie in at most \(n\) intervals of length \(O((|d_0|X^K/|p_n|)^{1/n})\). The exponent is at most \(\max(0,(K-\beta)/n)\le\max(0,K-\beta)\). Constant \(P_0\) is the fixed-\(y\) case.

## 2. Quartic refinements

If the pure top occurs, use section 1. Otherwise \(j=2,p_{22}=0\) forces \(p_{31}\ne0\) on the degree-four top. For a smooth projection, the residual's \(w^2\)-coefficient has \(x\)-degree at most two, and its \(w\)-coefficient has \(x^4\)-coefficient \(p_{31}L_1\ne0\). In the \(3:4\) filtration \(x^4w\) is the leading monomial. The full highest coefficient \(P_2Q\) yields \(H'\ge2\alpha+2\beta+u+2W\) when \(P_2(x_*)\ne0\), using \(\deg P_2\le1\) and the rational-root bound; if the degree is zero the height is larger since \(B>u\). When \(P_2(x_*)=0\), \(P_2=t_0Q\), so \(H'\ge2B+2W\) and the basepoint is smooth. The repeated-root singular bound when \(P_2(x_*)\ne0\) uses \(H_G\ge4\alpha+3\beta-\gamma+u+2K\). The corresponding quartic caps, including pure top, are
\[
(4K-\beta)/16,\quad (6W+13u-6\alpha-6\beta)/64,\quad
(3u+2K-4\alpha-3\beta+\gamma)/16,\quad (8u+3W-3B)/32,
\]
plus the C3-133 rootzero and singular \(p_{22}\ne0\) bounds. In the smooth \(p_{22}\ne0\), \(P_2(x_*)\ne0\) case, the same rational-basepoint congruence as C3-125 supplies \(H(P_2)\ge2u+\delta\). Full projected coefficient \(P_2Q\) yields \(H'\ge2u+2W+B+\delta\), bound \((44u+27W-12B-12\delta)/289\).

## 3. Degree five

Classify by \(\nu\), the largest \(y\)-power among total-degree-five terms. The case \(\nu=0\) is pure top. If \(j\ge4\) or \(\nu=3\), retain C3-133 (the latter is \(j=3\) in the remaining range). For \(\nu=1\) and \(j=2,3\), \(p_{41}\ne0\). In the singular branch if \(P_1(x_*)=0\), \(Q\mid P_1\) yields \(H_G\ge B+3u+K\), ordinary exponent \((2u+4K-B)/25\). Otherwise the nonzero specialization \(G(x_*,Y)\) has repeated rational root of actual degree \(\ell\ge2\), giving \(\alpha_N^2\mid A_0^{\deg P_\ell}P_\ell(x_*)\), hence \(H_G\ge4\alpha+4\beta-(5-\ell)(B-u)+\ell K\). The worst is \(\ell=2\), bound \((2u+3K-4\alpha-\beta+3\gamma)/25\). If smooth, the primitive \(N/Q\) has degree \(5+j-1\), weighted LM \(x^{j+3}w\) under \(3:4\) (other top terms have lower \(w\)-degree; lower total degree cannot beat it for \(j\le3\)). Its coefficient \(p_{41}L_1^{j-1}\) gives height at least \((j+3)u+W+(j-1)D_0\). The two bounds are \((45W+16u-12D_0)/361,(54W+16u-24D_0)/484\).

For \(\nu=2\), the singular case is the repeated root bound above. Smooth \(j=2\) uses the same \(x^4w^2\) and height \(3u+2W+B\) as C3-133, but under \(2:3\) instead of \(3:4\), giving \((16W+24u-6B)/196\). Smooth \(j=3\) retains LM \(x^5w^2\), while the full highest coefficient \(P_3Q^2\) yields \(H'\ge 2B+3W+H(P_3)\), with actual degree at most one. If its value at \(x_*\) vanishes, \(H(P_3)\ge B\); otherwise \(H(P_3)\ge2\alpha+\beta-\gamma+u\). The pair of new caps is
\[
 (33W+92u-36B)/529,\quad
 (33W+80u-24\alpha-36\beta-12\gamma)/529.
\]

## 4. Degrees six through nine

For \(j\ge d-1\), use C3-133; \(\nu=0\) is pure top. For remaining \(j\le d-2,\ 1\le\nu\le d-3\), the maximum real-weight monomial has weight at least \((d-1)u+K\) when \(u\le K\) and at least \(3u+3K\) when \(u\ge K\). Thus use tangents to \(uK/(5u+K)\) at \(u/K=1\), and \(uK/(3u+3K)\) at \(4/3\): \((u+5K)/36,(9u+16K)/147\).

Remaining \(\nu=d-2\) forces \(j=\nu\) with quadratic \(P_j\). If \(P_j(x_*)=0\), the Mahler height is at least \(B+u+jK\), ordinary cap \(((d-1)u+2K-B)/d^2\). If singular and value nonzero, repeated-root divisibility gives \(4\alpha+2\beta-2\gamma+2u+jK\), cap \(((d-2)u+2K-4\alpha-2\beta+2\gamma)/d^2\). Otherwise the C3-125 congruence implies \(H(P_j)\ge2u+\delta\); primitive projected LM \(x^{d-1}w^j\) in \(3:4\), height from \(P_jQ^{j-1}\) gives gap \((j-1)(B-u)+\delta\) over the weighted top. Write \(i=d-1,j=d-2\). The cap is
\[
 (9iW+16ju-12((j-1)(B-u)+\delta))/(3i+4j)^2.
\]
For \(d\ge10\) retain the Pila tail \(\max(u,K)/10\).

## 5. Exact certificate

Use the four compact old analytical regions with \(z=158/465,\ \theta=411/500,\ \lambda=697797/10^6\). Same convex graph cost as C3-133, replacing the persistent maximum by the new envelope. Each region has a rational vertex witness with strict positive slack. The exact global maximum across all 28 vertices is
\[
2303458988387671981/6781250000000000000,
\]
at \((134/1085,1/7,1/7,641/3255)\), \(u=12189/125000\), and the margin
\[
2123034836984057/20343750000000000000>10^{-4}.
\]
The [exact rational certificate](C3NoLattice155Certificate.py) was independently executed using Python Fraction. It checks all four compact regions and their base and width signs; the complete finite envelope is encoded explicitly. The remaining analytic theorem requires external human review; the \(1/3\) endpoint is open.

The [finite Lean witness certificate](C3Mahler155Certificate.lean) contains 29 selected-point rational declarations and compiled under Lean 4.19.0, exit 0. It is not a formalization of the full analytic theorem or of vertex enumeration.
