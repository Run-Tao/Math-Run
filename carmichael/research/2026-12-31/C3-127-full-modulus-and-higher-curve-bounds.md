# C3-127: Full-modulus uniqueness and further persistent-curve height bounds

**Status:** independently cross-audited analytic refinements, 31 December 2026. These are upgrades to the C3-121/123/124/125 sheared graph and persistent plane curve arguments. They are not by themselves a new global exponent.

## 1. Actual uniqueness uses the full modulus

For an actual complete-equation tuple \(s=b+c,\ Q=bc+as,\ h=ak-m\),
\[
 hQ=(1+a^2k)s+a.
\]
Since actual \(a,b,c\) are pairwise coprime, \((Q,a)=1\); since \(Q\equiv-b^2\bmod s\) and \((b,s)=1\), also \((Q,s)=1\). Therefore
\[
 h\equiv(s+a)Q^{-1}\pmod {a^2s}.
\]
No assumption \((a,s)=1\) is required. Thus fixing \(a,b,c\) fixes at most \(O(1)\) possible \(h\) when \(H\ll a^2s\), and fixes \(k\) from the full equation, with uniqueness in a sufficiently strict logarithmic range. In \(X\)-log notation this condition is \(\mu-\alpha-\beta-\gamma<0\), rather than the older stronger \(\mu-\alpha-\beta<0\). The old vertical branch of the affine-line argument has both horizontal coordinates fixed; it can use the same exact full residue. Its nonvertical requirements are unchanged.

## 2. Quartics without \(x^2y^2\)

Use C3-125's opposite rational basepoint and weights \(u,K\), \(0<u\le\gamma,\ K>0\). For an absolutely irreducible quartic \(G(x,y)\) with \(y\)-degree two passing through the basepoint, suppose its \(x^2y^2\) coefficient is zero. The leading \(y^2\) coefficient \(P_2(x)\) then has degree \(\le1\). If it vanishes at \(x_*\), the linear factor \(A_0x+Q_c\) yields scaled height at least \(X^{\beta+\gamma+2K}\). Otherwise the rational root theorem gives \(\alpha_N\mid A_0^{\deg P_2}P_2(x_*)\); only one power of \(A_0\) is now needed. This gives height at least \(X^{2\alpha+\beta-\gamma+u+2K}\), using the usual evaluation bound and \(u\le\gamma\). Consequently the ordinary height-sensitive determinant gives exponent at most
\[
 \max\left(0,\frac{4u+2K-\beta-\gamma}{16},
               \frac{3u+2K-2\alpha-\beta+\gamma}{16}\right).
\]
The statement also covers \(u<K\). If the shear condition \(u+2\alpha-2\gamma>0\) holds, the second height lower bound exceeds the first and the first displayed nonzero exponent suffices. For present \(x^2y^2\) use the direct congruence height gap of C3-125. In particular, even if \(\gamma=\alpha\), actual \(Q\ge3ab\) and the small center displacement guarantee \(|Q_c^2-a^2b^2|\gg Q_c^2\).

## 3. Degree five and larger persistent curves

The weighted normal-monomial estimate and the rational basepoint height bound of C3-121/124 are valid for every fixed degree. In particular for degree \(d\ge5\), if \(j=\deg_yG\le d-2\), a total degree-\(d\) monomial has \(x\)-degree at least \(2\). Its weighted maximum is at least
\[
 M_w\ge\min(du,\,2u+(d-2)K).
\]
The weighted point count is at most \(uK/M_w\) up to loss, hence at most \(\max(K/d,\ uK/(2u+(d-2)K))\). For all \(d\ge5\) this is bounded by
\[
 \max(K/5,\ uK/(2u+3K))\le\max(K/5,\ u/12+K/8).
\]
The last inequality is a completed-square tangent to the harmonic mean, with no restriction \(u\ge K\). For \(j=d\) or \(d-1\) the leading-coefficient height bound gives
\[
 H_G\ge \min(\beta+\gamma+jK,\ 
      2\alpha+2\beta-(\beta+\gamma-u)(d-j)+jK).
\]
This supplies an ordinary height-sensitive exponent \(\max(0,[d(u+K)-H_G]/d^2)\). For any fixed set of degrees \(5\le d\le D_0\), these are maxima of affine forms. Higher degrees \(d>D_0\) are bounded by \(\max(u,K)/(D_0+1)\) using the uniform ordinary weighted/Pila estimate. Fixed-coordinate factors, factors not passing the basepoint, and conjugate intersections remain as in C3-121. These refinements replace the unnecessarily coarse blanket \(\max(u,K)/5\) persistent term.

All congruence and height arguments above have been independently checked. The additional analytic optimization required to turn them into an improved uniform global exponent is recorded separately. No \(1/3\) endpoint or fully formalized analytic theorem is claimed.
