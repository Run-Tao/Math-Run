# C3-126: Exact global transfer to \(1/3+1/122\)

**Unconditional upper-bound proof candidate, 31 December 2026; internally cross-audited.**
\[
 \boxed{C_3(X)\ll_\varepsilon X^{125/366+\varepsilon}
       =X^{1/3+1/122+\varepsilon}.}
\]
This strengthens C3-123 using the independently reviewed [quartic basepoint height gap](C3-125-quartic-basepoint-height-gap.md). It retains the old affine-line analytic envelope with its numerical hypotheses explicitly rechecked; as before the full analytic chain has not yet received external human peer review.

## 1. Rechecked old analytic range

Use the exact old-live forms and adaptive cutoffs of [C3-123 §1](C3-123-adaptive-global-119-over-348.md), now with \(z=125/366\). The earlier divisor/moment and switched-modulus square-sieve inputs hold by the same C3-25 conditions. On each branch \(B_1,B_2,R\ge z\) and \(U\ge z\) or \(V\ge z\), enumerate the compact exact order/nonnegativity polytope including \(\mathrm{Vol}\le1\). The same width, minor, horizontal CRT with padding, vertical and strip nondegeneracy inequalities as C3-123 have minimum margin \(1/1464>0\); \(F\ge z\). The original affine-line analytic estimate therefore applies with adaptive exception costs \(X^{z-\eta+\varepsilon},X^{z-\eta/2+\varepsilon}\), \(\eta=1/1000\). Split the remaining domains by \(L_1\ge z\) or \(L_2\ge z\) exactly as before. There are \(5,11,5,8\) final vertices in the four branches, total 29. This is not an extrapolation of the newer dense-cell method.

## 2. Improved persistent quartic term

Retain the same general recentered graph from C3-123: \(u=\ell>K=\mu-\alpha,\ \ell<\gamma,\ \ell+2\alpha-2\gamma>0\) and \(\rho=71559/100000\). The archimedean affine form is
\[
 r_\ell=\rho\left[\tfrac{133}{150}\ell+\tfrac{11}{15}(\mu-\gamma)
                -\tfrac25(\alpha+\beta)\right].
\]
The graph, height, refinement and low-degree arguments of C3-121/123 remain unchanged. For persistent degree four with \(y\)-degree two, replace the former harmonic tangent by the maximum of the following three affine bounds:
\[
 \ell/25+16K/75,\qquad
 (\ell+K)/8-(\beta+2\alpha-2\gamma)/16,\qquad
 (\ell+K)/8-(\gamma-\ell)/16.
\]
Indeed for missing \(p_{22}\) the weighted normal-monomial bound gives \(\ell K/(3\ell+K)\le\ell/25+16K/75\); for present \(p_{22}\), C3-125 supplies the arithmetic scaled-height gap and ordinary height-sensitive determinant bound. Include zero and all other previous persistent terms unchanged.

Thus define \(P_\ell\) to be the maximum of zero, the three new bounds, and the original terms \(\ell/5,(3\ell+K-\beta-\gamma)/9,(4\ell+K-\beta-\gamma)/16,(2\ell-\beta-\gamma)/4,\ell-(\alpha+\beta)/2\). The per-box exponent remains
\[
 \alpha+\beta+\gamma-\ell+\max(2r_\ell,r_\ell+P_\ell)+3\cdot10^{-6}.
\]
It is a maximum of affine forms. The same exact minimization over endpoints and pair intersections of its affine lines, followed by convex interpolation of width choices across each polytope, establishes a uniform bound for all interior boxes. The feasible interval is \(\max(K,2\gamma-2\alpha)+10^{-5}\le\ell\le\gamma-10^{-5}\), with \(r_\ell\ge2\cdot10^{-5}\).

## 3. Exact numerical certificate

The standalone [Fraction checker](C3Direct122Certificate.py) reproduces the old and new margins and the complete finite optimization, with no floating-point search. It was actually run independently at publication; all assertions passed. Results:
\[
 \min(\text{old margins})=1/1464,\quad
 \min(\text{new margins})=35067392/4895623503,
\]
\[
 \max(\text{full selected exponent})
 =3899909630624521/11423121507000000
 \approx0.341404897797.
\]
The exact gap to \(125/366\approx0.341530054645\) is
\[
 1429681875479/11423121507000000>0.
\]
The worst selected vertex in the \(U,L_1\) branch is \((101/854,1/7,1/7,509/2562)\) with width \(1202977595/11423121507\). These finite calculations were independently reproduced exactly. Strict margins handle all global dyadic losses in \(X^\varepsilon\).

This proves the displayed global candidate from the same analytic foundations as C3-123, incorporating the new arithmetic quartic height information. It is not a claim that arbitrarily large \(n\) are attainable by the same technique, and \(1/3\) remains open. The analytic proof chain is not fully formalized in Lean and requires qualified human review.
