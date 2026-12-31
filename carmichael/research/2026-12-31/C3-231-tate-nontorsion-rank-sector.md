Independent AI cross-audit: passed. The period comparison and torsion exclusions prove the stated specialized rank statements only under their specified hard/adjacent and nonsquare conditions. No counting gain is claimed.

# Non-torsion in the Tate bridge: a rigorous adjacent-sector rank statement

This note gives an arithmetic *structural* consequence of the Tate curve construction, not a count of Carmichael numbers or elliptic curves. The distinguished point is proved non-torsion on all sufficiently large retained hard near shells; the diagonal point is proved non-torsion on the genuinely anisotropic adjacent ray. Rank independence is asserted only when the two points lie in distinct Galois sign eigenspaces.

## 1. Setup and distinguished quadratic point

Retain notation of the prior Tate bridge note. In particular \(P_h=h_a h_b h_c>0\), \(H=h_a+h_b+h_c>0\), \(G=H^3-27P_h>0\), and
\[
 {\cal E}:\quad y^2+Hxy+P_hy=x^3.
\]
The strict discriminant inequality holds for any distinct positive \(h_i\), whether or not a determinant cubic is irreducible. Let
\[
 D_0=m^2+k,\quad \Delta=3m^2+4k,\quad
 C_0=P_h-HD_0=2m^3+3mk+k^2 e,
\]
\[
 W=k^2e^2+2m(2m^2+3k)e-\Delta.
\]
The point \(P_0\) with abscissa \(x=-D_0\) has \(2y+Hx+P_h=\pm k\sqrt W\). On the retained hard near shells, \(W\ne0\): it is strictly positive when \(e\ge1\), strictly negative when \(e\le0\), as in the preceding note.

Assume the retained hard scales \(m\asymp KA,\ H\asymp KS\asymp KB,\ S=a+b+c\asymp B,\ k\asymp K\), \(k\ll m\), and \(k^2|e|=o(m^3)\) uniformly as the scale tends to infinity. These conditions hold on the stated balanced/adjacent hard shells of the signed near-Korselt transform, where the large-shell cutoff is \(|e|\ll B^2 T^{1/2}\). The exact equation \(e=0\) is included.

## 2. The distinguished point is non-torsion

Use the rational change to a monic Weierstrass equation
\[
 X=4x,\qquad Z=4(2y+Hx+P_h),\qquad
 Z^2=X^3+H^2X^2+8H P_h X+16P_h^2 .
\]
Twist this long Weierstrass model by the nonzero integer \(W\) (squarefree reduction is not necessary):
\[
 Z_W^2=X_W^3+W H^2X_W^2+8W^2H P_h X_W+16W^3P_h^2.
\]
Over \(\mathbf Q(\sqrt W)\) the twisting isomorphism is
\((X_W,Z_W)=(W X, W\sqrt W\,Z)\). If \(W\) is already a square this is simply a rational isomorphism. In all cases the distinguished point maps to the rational point
\[
 X_W=-4W D_0,\qquad Z_W=\pm 4kW^2.
\]
The nonzero ordinate shows it is not of order two. Its tangent slope on this twist, up to the sign of the ordinate, is
\[
 \ell=\frac{6D_0^2+H C_0}{k}
 =mS(2m^2+3k)+3m^2+6k+Hke ,
\]
by direct substitution and \(H=kS-3m\). The correction \(Hke=o(m^3 S)\) under \(k^2 |e|=o(m^3)\); hence \(|\ell|\asymp m^3S\). The doubled point \(Q_0=2P_{0,W}\) has abscissa
\[
 X(Q_0)=\ell^2-W H^2+8W D_0. \tag{1}
\]

The three roots of the original monic Weierstrass polynomial have absolute value \(O(H^2)\): substitute \(X=H^2 x\), use \(0<P_h<H^3/27\), and apply the elementary monic root bound to its bounded coefficients. Since the twist multiplies the roots by \(W\), set \(R_0=1+\max_i |\rho_i|\) for its three real roots \(\rho_1<\rho_2<\rho_3\); then
\[
 R_0\ll 1+|W|H^2.
\]
All roots remain real and distinct because the elliptic discriminant is positive and nonzero (and twisting multiplies the discriminant by the positive sixth power \(W^6\)). Also
\[
 |W|\ll m^2+m^3|e|+k^2e^2\ll m^2+m^3|e|,\qquad
 |W|H^2=o(m^6 S^2),
\]
since \(k\ll m\), \(H\ll kS\), and \(k^2|e|=o(m^3)\). We have \(D_0\ll H^2\) in these hard boxes. Thus (1) yields
\[
 X(Q_0)\asymp m^6 S^2>0,\qquad X(Q_0)/R_0\longrightarrow\infty. \tag{2}
\]
In particular \(Q_0\) is a finite nonidentity point.

Here is a uniform real-period comparison. On the identity component of a real Weierstrass cubic with distinct real roots \(\rho_i\), the nonzero invariant differential is \(dx/(2Z)\). Integration modulo its real period identifies that component (a compact connected one-dimensional Lie group) with the real circle of circumference
\[
 \Omega=2\int_{\rho_3}^{\infty}
         \frac{du}{2\sqrt{(u-\rho_1)(u-\rho_2)(u-\rho_3)}} .
\]
For a point of abscissa \(X\ge 2R_0\), the distance of its parameter to the identity, taken along its branch toward infinity, is at most
\[
 \int_X^\infty \frac{du}{2\sqrt{\prod_i(u-\rho_i)}}
 \ll X^{-1/2}.
\]
This uses \((u-\rho_i)\ge u/2\) for \(u\ge 2R_0\). The full period is bounded below by the integral just over \([2R_0,4R_0]\):
\[
 \Omega\gg R_0^{-1/2},
\]
because \(u-\rho_i\le u+R_0\le(3/2)u\) there. The constants in both comparisons are absolute. The point \(Q_0\) lies on the identity component since it is a double of a real point. By (2), its normalized circle distance to the identity is \(o(1)\).

Mazur's rational torsion theorem says every rational torsion point on an elliptic curve over \(\mathbf Q\) has order at most twelve. Primary source: B. Mazur, *Rational isogenies of prime degree* (with an appendix by D. Goldfeld), Invent. Math. 44 (1978), 129--162, Theorem 2 in the introduction / Theorem 4.1, https://www.math.columbia.edu/~goldfeld/Mazur-Goldfeld1978.pdf. The theorem precisely classifies rational torsion subgroups as cyclic of orders 1 through 10 or 12, or \(\mathbf Z/2\mathbf Z\times\mathbf Z/(2\nu)\mathbf Z\), \(1\le\nu\le4\).

If \(P_0\) were torsion, then \(Q_0\) would be a nonzero rational torsion point on its rational twist. A nonzero point of order \(n\le12\) on the real identity circle has normalized circular distance at least \(1/n\ge1/12\) from the identity. This contradicts (2) and the uniform integral comparisons for all sufficiently large hard scales. Therefore \(P_0\) is non-torsion. This is not inferred from a height heuristic or a generic-rank assertion.

## 3. Non-torsion of the diagonal point on the true adjacent ray

Assume now \(h_a,h_b,h_c\) are positive and distinct, and that exactly one of them is asymptotically smaller than the other two of comparable sizes. This applies on the genuine fixed \(\delta>0\) adjacent ray, where
\[
 h_a\asymp KA^2/B,\qquad h_b,h_c\asymp KB,\qquad A/B\to0.
\]
It is not a hypothesis on all balanced boxes.

Let \(P_h^\mathrm{pt}\) be the rational point from the positive triple \((u,v,w)=(h_a,h_b,h_c)\):
\[
 x=-uv,\quad y=u^2v .
\]
In completed-square coordinates \(Y=y+(Hx+P_h)/2\) its ordinate is \(uv(u-v)/2\).
The real cubic \(Y^2=F(x)=x^3+(H^2/4)x^2+(HP_h/2)x+P_h^2/4\) has positive discriminant and three distinct real roots. At the test abscissa \(-P_h/H\), \(F(-P_h/H)=(-P_h/H)^3<0\). The point \(x=-uv\) lies strictly to its left, since \(uv>P_h/H\), and has \(F(x)>0\) by \(u\ne v\). Therefore the test abscissa lies between the middle and largest roots (it cannot lie before the first root), and the given point lies on the compact, nonidentity oval between the first and middle roots. A torsion point on the nonidentity component of the real curve must have even order.

There is a rational point \(T=(0,0)\) of exact order three. Translation by it cyclically permutes the diagonal triple, which follows by the elementary chord addition used in the Tate bridge. Negation interchanges the first two entries. Mazur's classification shows that when rational three-torsion is present the possible rational torsion groups are cyclic of order \(3,6,9,12\), or \(\mathbf Z/2\mathbf Z\times\mathbf Z/6\mathbf Z\). In particular the possible even orders of our point are \(2,4,6,12\). (There cannot be a second independent rational order-three point, by the Weil pairing.)

An order-two point would have \(Y=0\), hence \(u=v\), impossible. For order six, some translate by the subgroup \(\langle T\rangle\) has order two: its double is a nonzero point in that subgroup. This would force repeated coordinates in a cyclic permutation, also impossible. For order twelve, some translate by \(\langle T\rangle\) has order four, since its fourth multiple lies in that subgroup. It therefore remains to rule out an order-four point for every cyclic permutation.

For clarity we derive the exact order-four test. On the completed-square equation the tangent slope at the diagonal point is
\[
 s=\frac{6uv-H(u+v)}{2(u-v)}.
\]
The doubled point has abscissa \(x_2=s^2-H^2/4-2x\) and ordinate \(Y_2=-Y-s(x_2-x)\). If the point has order four, then \(Y_2=0\). Put \(\sigma=u+v,p=uv,d=u-v\), and \(B_0=6p-H\sigma\). Clearing denominators and dividing by the nonzero factor \(4p\), this condition is
\[
 B_0\left(H^2-3H\sigma+3\sigma^2-3p\right)+d^4=0.
\]
Substituting \(H=\sigma+w\), \(d^2=\sigma^2-4p\), and expanding yields the equivalent homogeneous necessary condition
\[
 \boxed{(u+v)w^3-6uv w^2+3uv(u+v)w-uv(u^2+v^2)=0.} \tag{3}
\]
If one of \(u,v\) is \(o(R)\) and the other and \(w\) have sizes comparable to \(R\), the first term in (3) is \(\gg R^4\), while all the other terms are \(o(R^4)\). If \(w=o(R)\) and \(u,v\asymp R\), the last term has magnitude \(\gg R^4\), and the other terms are \(o(R^4)\). Thus (3) is impossible in every cyclic permutation on the stated adjacent ray. This rules out order four and twelve, and proves that the rational diagonal point is non-torsion there.

We make no blanket balanced-box claim for this second argument; positive distinct triples can satisfy (3), for example \((u,v,w)=(3,24,10)\). The asymptotic disparity is essential to the proof.

## 4. Independent sign spaces; no height descent from a mixed sum

If \(W\) is nonsquare, the distinguished point \(P_0\) is anti-invariant under the quadratic conjugation of \(\mathbf Q(\sqrt W)\), whereas the rational diagonal point \(P_h^\mathrm{pt}\) is invariant. On the genuine adjacent ray both points are non-torsion by §§2--3. They are therefore independent modulo torsion: applying conjugation to a putative integer relation and adding/subtracting forces each integer coefficient to vanish. In particular the Tate elliptic curve has rank at least two over \(\mathbf Q(\sqrt W)\) on this sector. No independence is asserted if \(W\) is square.

For the exact equation \(e=0\), \(W=-\Delta\) is nonsquare, and the two reflected points of the preceding Tate-isogeny note remain non-torsion because isogenies and field isomorphisms have finite kernel. They lie in the two distinct anti-invariant sign spaces of the biquadratic compositum of \(\mathbf Q(\sqrt{-3})\) and \(\mathbf Q(\sqrt{3\Delta})\). The reflected curve therefore has rank at least two over that compositum on the genuine adjacent exact sector.

Moreover the N\'eron--Tate height pairing is Galois invariant, so two points in distinct sign eigenspaces are orthogonal (choose an automorphism that changes the sign of one but not the other). Thus the canonical height of an integer combination of these two points is
\[
 \widehat h(rP+sQ)=r^2\widehat h(P)+s^2\widehat h(Q).
\]
On the sector where both points are non-torsion, mixing two nonzero sign components cannot itself give a lower canonical height than either component. This is an obstruction to a naive descent by adding these particular points; it does not preclude a different descent, and it is not a point-counting or Carmichael upper-bound theorem.
