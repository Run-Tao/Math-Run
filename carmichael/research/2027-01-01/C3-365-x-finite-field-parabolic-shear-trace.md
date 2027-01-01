# Finite-field parabolic shears and exact modular parabolas of the angular trace

January 1, 2027. This note proves signed modular cancellation adapted to a quadratic graph, rather than only ordinary translations. It applies directly to an **exact finite-field parabola** and gives a stronger pointwise result for generic coefficients via a twisted toric sum. The real conormal parabola identified in the preceding note generally does not coincide with a modular parabola; the finite-field result is not by itself a bound for the broad actual rational-arc complement.

## 1. Modular trace and parabolic shear correlations

Let \(q\ge7\) be prime, \(pkk'\ne0\bmod q\), and keep the signed carrier dual frequencies \(v,w\bmod q\) fixed. Abbreviate
\[
 F_0=1+w/p,\qquad A_0=v-p,\qquad
 J(a,d)=\frac{(A_0-pk'(a-d)^2)(F_0+ka^2)}{d},
\quad
 F(u,\ell)=q^{-1}\sum_{a\in\mathbb F_q,\ d\in\mathbb F_q^\times}
      e_q(J(a,d)+ua+\ell d).
\]
This is exactly the normalized four-variable complete determinant trace \(\mathcal U_q^\times/q^2\) with \(d\ne0\), after \(h'\)-orthogonality and fixing the resulting unique \(h\). All finite \(+1\) digits are intact.

For the affine shear \(T_{j,t,b}(u,\ell)=(u+j,\ell+t u+b)\), full-torus orthogonality gives
\[
 \sum_{u,\ell\in\mathbb F_q}F(u,\ell)\overline{F(T_{j,t,b}(u,\ell))}
 =\sum_{a\in\mathbb F_q,\ d\ne0}
 e_q\big(J(a,d)-J(a-td,d)-j(a-td)-bd\big).
 \tag{1}
\]
When \(t=0\) this is the previously noted exact translation correlation: \(q(q-1)\) for \(j=b=0\), \(-q\) for \(j=0,b\ne0\), zero for \(j\ne0\).

For \(t\ne0\), the difference in \(J\) clears its denominator \(d\) exactly, so the exponent on the right extends to a cubic polynomial in \((a,d)\). Its leading homogeneous part is
\[
 -pkk' d^3\big(P(a/d)-P(a/d-t)\big),\qquad P(X)=X^2(X-1)^2.
\]
Putting \(z=X-(t+1)/2\) gives the identity
\[
 P(X)-P(X-t)=4t z\big(z^2+(t^2-1)/4\big).
\]
Hence for \(t\notin\{0,1,-1\}\) this leading binary cubic has three distinct roots in the projective line over the algebraic closure: the leading \(a^3\) coefficient is nonzero, so there is no root at \(d=0\), and the displayed quadratic has two distinct nonzero roots in characteristic at least seven. It is therefore a smooth degree-three hypersurface of \(\mathbb P^1\). By Deligne's polynomial exponential sum theorem, *La conjecture de Weil I*, Publ. Math. IHÉS 43 (1974), Theorem 8.4, https://www.numdam.org/item/PMIHES_1974__43__273_0/, the complete sum over \(a,d\bmod q\) is bounded by \((3-1)^2 q=4q\). Removing \(d=0\) costs at most \(q\) trivially. For \(t=\pm1\), completing \(a\) at fixed \(d\ne0\) still yields a cubic with nonzero leading coefficient \(-4pkk't\), so the classical one-dimensional Weil bound gives \(O(q^{3/2})\). Thus uniformly in \(j,b,v,w\),
\[
 \boxed{|\operatorname{Corr}(j,t,b)|\ll q
           \quad(t\notin\{0,\pm1\}),\qquad
        |\operatorname{Corr}(j,\pm1,b)|\ll q^{3/2}.}\tag{2}
\]

This is genuine cancellation under a nontrivial shear, not just the orthogonality of ordinary angular shifts.

## 2. Full parabolic averaging

Fix \(\alpha\ne0,\beta\bmod q\). For each \(j\in\mathbb F_q\) let
\[
 S_j(u,\ell)=(u+j,\ell+2\alpha j u+\alpha j^2+\beta j).
\]
These are the parabolic translations preserving the offset \(s=\ell-\alpha u^2-\beta u\). They form an additive group. Consider the twisted averaging operator
\[
 P_\lambda F(u,\ell)=q^{-1}\sum_{j\bmod q} e_q(-\lambda j)F(S_j(u,\ell)).
\]
The squared full-torus norm is bounded by \(q^{-1}\sum_j|\operatorname{Corr}(j,2\alpha j,\alpha j^2+\beta j)|\): expand the square, use the group law and count \(q\) pairs for each difference. The diagonal has size \(O(q^2)\), the two exceptional nonzero differences giving shear \(t=\pm1\) cost \(O(q^{3/2})\) each, and all other differences cost \(O(q)\) each by (2). Therefore uniformly in \(\lambda\),
\[
 \|P_\lambda F\|_{\ell^2(\mathbb F_q^2)}^2\ll q.
\]
For any complex offset weight \(g(s)\) and linear twist \(e_q(-\lambda u)\), the inner product with \(F\) equals that with \(P_\lambda F\) (substitute \(S_j\) and use the exact invariance of \(s\)). Cauchy gives
\[
 \boxed{\left|\sum_{u,\ell\bmod q}F(u,\ell)e_q(-\lambda u)
                g(\ell-\alpha u^2-\beta u)\right|
       \ll q\,\|g\|_{\ell^2(\mathbb F_q)}.}\tag{3}
\]
For a bounded offset weight supported on \(\Delta\) residues this is \(O(q\sqrt\Delta)\), a factor \(\Delta^{-1/2}\) below the ordinary bound \(O(q\Delta)\) from the pointwise Kloosterman-sheaf theorem. An additional interval indicator in \(u\) costs at most \(O(\log q)\) by Fourier expansion and the uniform \(\lambda\)-estimate (or one may use any weight with small normalized Fourier \(\ell^1\)). This is a finite-field quadratic-graph theorem for the actual completed modular trace, with full linear-twist uniformity.

## 3. Stronger pointwise parabola estimate at generic coefficients

For the complete, untwisted graph line, define
\[
 L(s)=\sum_{u\bmod q}F(u,\alpha u^2+\beta u+s).
\]
Let \(\chi\) denote the quadratic character of \(\mathbb F_q^\times\). We will prove
\[
 \boxed{|L(s)|\ll\sqrt q\quad
 \text{for all but at most two offsets }s,\quad
 \text{provided }A_0F_0\ne0.}\tag{4}
\]
The exceptional offsets are explicitly given below, and (3) with \(\Delta=1\) bounds them by \(O(q)\). Thus for a bounded offset weight supported on \(\Delta\) residues the untwisted full-angular sum is actually \(O(q+\Delta\sqrt q)\) under this generic coefficient requirement. The exceptional count does not rely on random critical values.

First sum \(u\) using its ordinary Gauss sum (since \(\alpha d\ne0\)). With a complex constant of absolute value one, denoted by \(c_1\), this is
\[
 L(s)=c_1 q^{-1/2}
 \sum_{a,\ d\ne0}\chi(d)\,
     e_q\left(J(a,d)+sd-\frac{(a+\beta d)^2}{4\alpha d}\right).
 \tag{5}
\]
Set \(a'=a-d,\ b_0=a+a',\ r_0=aa'\). In particular \(r_0=(b_0^2-d^2)/4\), and \((a,d)\leftrightarrow(b_0,d)\) is bijective in this characteristic. Put
\[
 A=pkk',\quad C=A_0F_0,\quad
 L_a=A_0k-\frac1{4\alpha},\quad L_b=-pk' F_0,\quad L_0=L_a+L_b.
\]
Expanding the numerator of \(J\) and the quadratic term in (5) shows its exponent is
\[
 \frac{-A r_0^2+L_0 r_0+C}{d}+T b_0+U d,
 \qquad
 T=\frac{L_a-L_b}{2}-\frac{\beta}{4\alpha},\quad
 U=s+\frac{L_a+L_b}{2}-\frac{\beta}{4\alpha}-\frac{\beta^2}{4\alpha}.
 \tag{6}
\]
To verify (6), use
\((L_a a^2+L_b a'^2)/d=(L_a+L_b)r_0/d+(L_a+L_b)d/2+(L_a-L_b)b_0/2\);
the remaining linear \(a\)-term from the square in (5) is \(-\beta a/(2\alpha)=-\beta(b_0+d)/(4\alpha)\).
Complete the square in \(r_0\): with \(R_0=L_0/(2A), C'=C+L_0^2/(4A)\), the numerator is \(-A(r_0-R_0)^2+C'\).

A second Gaussian identity introduces \(t\):
\[
 \chi(d)e_q(-A(r_0-R_0)^2/d)
  = c_2 q^{-1/2}\sum_{t\bmod q}e_q(d t^2/(4A)+t(r_0-R_0))
\]
for a unit-modulus constant \(c_2\). Inserting it in (5)-(6) yields
\[
 L(s)=c_3 q^{-1}\sum_{d\ne0,b_0,t\bmod q}
 e_q\left(\frac{d t^2}{4A}
      +t\left(\frac{b_0^2-d^2}{4}-R_0\right)
      +C'/d+T b_0+U d\right).
\]
At \(t=0\), summation over \(b_0\) vanishes unless \(T=0\); if \(T=0\), this term is \(c_3\sum_{d\ne0}e_q(Ud+C'/d)\). Under the condition \(U^2\ne T^2\), \(U\ne0\) when \(T=0\); this is then \(O(\sqrt q)\) by the usual Kloosterman bound (trivial parameter one-sided case included).

For \(t\ne0\), summing \(b_0\) gives the third Gauss sum. Its contribution becomes, up to another unit-modulus factor,
\[
 q^{-1/2}\sum_{d,t\in\mathbb F_q^\times}\chi(t)e_q(P(d,t)),\qquad
 P(d,t)=\frac{d t^2}{4A}-\frac{t d^2}{4}
              +U d-R_0 t+\frac{C'}{d}-\frac{T^2}{t}.
 \tag{7}
\]
This is a two-dimensional twisted Laurent polynomial sum. We verify the Newton nondegeneracy condition explicitly; it is important not to apply a mixed-character theorem requiring Dwork-regular polynomial leading terms, since those would fail on the coordinate axes here.

### Newton faces

Use the Newton polytope at infinity, the convex hull of the origin and the exponent vectors of \(P\) with nonzero coefficients. Its two fixed upper vertices are \((1,2)\), \((2,1)\). The other possible exponent points are \((1,0),(0,1),(-1,0),(0,-1)\). The polytope is two-dimensional (the determinant of the two fixed upper vertices is \(-3\)). A sufficient condition for nondegeneracy is
\[
                  C\ne0,\qquad U^2\ne T^2.
 \tag{8}
\]
Indeed, on the upper edge the two exponent vectors have determinant \(-3\), a unit in this characteristic, so the logarithmic derivatives of its binomial cannot vanish together on the torus. If the left reciprocal exponent \((-1,0)\) is present, its edge to \((1,2)\) includes the possible intermediate point \((0,1)\), and the corresponding face is
\[
 d^{-1}\left(\frac{(dt)^2}{4A}-R_0(dt)+C'\right).
\]
The simultaneous vanishing of its two logarithmic derivatives on the torus requires a common nonzero root of the indicated quadratic and its derivative. Its discriminant is
\(R_0^2-C'/A=-C/A\), nonzero under (8). If instead \(C'=0\), condition \(C\ne0\) forces \(R_0\ne0\), so the left edge has endpoints \((0,1),(1,2)\), determinant a unit, again nondegenerate by the binomial test.

Likewise, if the bottom reciprocal exponent \((0,-1)\) is present, its edge to \((2,1)\) includes \((1,0)\) and the face is
\[
 t^{-1}\left(-\frac{(dt)^2}{4}+U(dt)-T^2\right).
\]
Its discriminant \(U^2-T^2\) is nonzero. If \(T=0\), condition (8) forces \(U\ne0\), so the corresponding endpoints are \((1,0),(2,1)\) and their determinant is a unit. If both reciprocals are present the remaining lower edge has endpoints \((-1,0),(0,-1)\), determinant one. Otherwise the remaining edges contain the origin and are not tested. Finally every nonzero vertex monomial has at least one nonzero exponent modulo \(q\) and hence no simultaneous logarithmic-derivative zero on the torus. This exhausts every face not containing the origin. The convex hull may have the origin on its boundary; that is allowed in the bound used next.

Apply Lei Fu, *Twisted Exponential Sums*, Theorem 0.1 and the exponential-sum corollary following it (author arXiv version https://arxiv.org/pdf/math/0607164, pp. 1–6). This theorem bounds a twisted toric exponential sum for a Laurent polynomial nondegenerate with respect to its full-dimensional Newton polytope at infinity by \(n!\operatorname{Vol}(\Delta) q^{n/2}\). The character \((d,t)\mapsto\chi(t)\) is exactly a product Kummer twist, so it is covered. All possible polytopes here have bounded volume in dimension two. Consequently the sum in (7) is \(O(q)\) under (8), and after the displayed prefactor its contribution is \(O(\sqrt q)\). Together with the \(t=0\) branch this proves (4). Since \(U=s+\text{constant}\), condition \(U^2\ne T^2\) excludes at most two offsets for fixed other data.

The omitted \(d=0\) part of the original unmasked normalized complete trace consists of at most two terms \(e_q(ua)\), independent of \(\ell\), with \(pD+w=v-pD'=0\). Its complete untwisted graph sum vanishes unless \(a=0\), which would force \(v=p,\ w=-p\) and hence \(C=0\). Thus under (8) the same untwisted pointwise conclusion holds for the unmasked complete determinant trace as well. For the fully twisted estimate (3), this note makes only the \(d\ne0\) assertion; the separate \(d=0\) branch would have to be accounted for when needed.

## 4. Relation to the actual conormal strip

The preceding dual geometry note shows an exact real parabola (3 there) in the angular dual variables at fixed carrier dual \(v,w\), with real quadratic coefficient involving \(\sqrt{vwk'/k}\). After a linear change of angular coordinates it has the same formal graph type as the finite-field parabola studied here. But for generic integer \(v,w,k,k'\), this coefficient is not a rational of denominator \(q\), and the rounding error necessary to preserve a strip of width \(H/A\) on angular ranges \(\asymp q\) is much smaller than \(1/q\). We do not substitute finite-field square roots for real radicals. Transferring (3) or (4) to the actual thick real parabolas, or obtaining a substitute signed estimate there, is the essential additional problem. Moreover even the savings displayed here on exact modular parabolas would need a scale check in the full broad-arc transfer. No global centered covariance bound is claimed.

Two independent mathematical cross-checks passed the cubic shear sums, parabolic projection, triple Gauss algebra, Newton-face nondegeneracy and scope of the twisted toric bound. The real conormal graph transfer is not proved.

## 5. Full linear-twist pointwise bound by a Salié reduction to a curve

The toric Newton degeneracy in the generic twisted case has an elementary resolution by changing variables and using a Salié sum. This gives the complete pointwise graph estimate for every linear twist, not just the special case \(T=0\) of section 5. In particular no generic coefficient condition \(C\ne0\) is needed for the \(d\ne0\) trace in the following stronger result.

With the notation of (5)–(7) and the twist \(e_q(\lambda u)\), let \(\Gamma=-\lambda/(4\alpha)\) and \(C_\lambda'=C'-\lambda^2/(4\alpha)\). Inserting the twist replaces the square \((a+\beta d)^2\) in (5) by \((a+\beta d+\lambda)^2\). Its extra terms shift the coefficient of 1/d and b_0 as indicated, plus a constant independent of a,d. The first two Gaussian steps in section 3 give the exact sum with \(b_0\)-coefficient \(T+\Gamma/d\) and a constant phase of modulus one. At \(t=0\) the third Gaussian branch is zero unless \(T+\Gamma/d=0\). If \(\lambda\ne0\), this determines at most one \(d\), and its total contribution is \(O(1)\). If \(\lambda=0,T\ne0\), the branch vanishes. If \(\lambda=0,T=0\), it is an ordinary Kloosterman sum in \(d\), \(O(\sqrt q)\) except when \(U=C'=0\), in which case its magnitude is \(q-1\). This last case is at most one offset, and occurs only for the zero twist.

For \(t\ne0\), the third Gauss sum gives, up to the usual unit-modulus Gaussian factors,
\[
 q^{-1/2}\sum_{d,t\in\mathbb F_q^\times}\chi(t)e_q(P_\lambda(d,t)),
\quad
 P_\lambda=\frac{d t^2}{4A}-\frac{t d^2}{4}
     +U d-R_0t+\frac{C_\lambda'}d-\frac{(T+\Gamma/d)^2}{t}.
\tag{10}
\]
Set \(u_*=dt\) (a bijective torus coordinate change). Then **exactly**
\[
 P_\lambda=d\,\mathcal A(u_*)+\frac{\mathcal B(u_*)}{d}
                 -\frac{2T\Gamma}{u_*},\qquad
 \mathcal A(u)=U-u/4-T^2/u,\quad
 \mathcal B(u)=u^2/(4A)-R_0u+C_\lambda'-\Gamma^2/u.
\tag{11}
\]
Moreover \(\chi(t)=\chi(u_*)\chi(d)\). The \(d\)-sum in (10) is therefore a Salié sum
\[
 \mathfrak S(a,b)=\sum_{d\ne0}\chi(d)e_q(ad+b/d).
\]
For \(b\ne0\) its exact evaluation is
\[
 \mathfrak S(a,b)=G(\chi)\chi(b)\sum_{z^2=4ab}e_q(z),\qquad
 G(\chi)=\sum_x\chi(x)e_q(x),\quad |G(\chi)|=\sqrt q.
\tag{12}
\]
For completeness, this identity follows by taking its additive Fourier transform in \(a\) at \(y\bmod q\). The left transform is \(q\chi(y)e_q(b/y)\) if \(y\ne0\), zero otherwise. The transform of the right at \(y\ne0\) is \(G(\chi)\chi(b)\sum_z e_q(z-y z^2/(4b))\). Completing this ordinary quadratic Gauss square gives \(G(\chi)^2\chi(-y)e_q(b/y)=q\chi(y)e_q(b/y)\), the same value. At \(y=0\) it vanishes by orthogonality in \(z\). For \(b=0\) the Salié sum is an ordinary quadratic-character Gauss sum, bounded by \(\sqrt q\), including \(a=0\) when it is zero.

Write the two polynomials
\[
 P_2(u)=u\mathcal A(u)=-u^2/4+Uu-T^2,\qquad
 P_3(u)=u\mathcal B(u)=u^3/(4A)-R_0u^2+C_\lambda' u-\Gamma^2 .
\]
The values \(P_3(u)=0\) have at most three possibilities and cost \(O(1)\) in (10) after the factor \(q^{-1/2}\). On the remainder, (11)-(12) cancel that square-root prefactor and give the following one-dimensional algebraic-curve sum up to a unit-modulus factor:
\[
 \sum_{\substack{u\ne0,\ P_3(u)\ne0\\ y^2=4P_2(u)P_3(u)}}
       \chi(P_3(u))\,e_q\!\left(\frac{y-2T\Gamma}{u}\right).
 \tag{13}
\]
Here \(y=u z\), and \(\chi(u\mathcal B(u))=\chi(P_3(u))\). This includes the cases \(\mathcal A(u)=0\), where the square-root equation has only \(z=0\). Such finitely many roots may be removed at an \(O(1)\) cost if desired.

### The curve is always geometrically nontrivial at infinity

Let \(Q(u)=4P_2(u)P_3(u)\). It has degree exactly five and nonzero leading coefficient \(-1/(4A)\) for *all* choices of the remaining coefficients. In particular \(Q\) is not a square in \(\overline{\mathbb F}_q(u)\) (its pole at infinity has odd order). The curve \(y^2=Q(u)\) is therefore geometrically integral with a smooth projective normalization of genus at most two: dividing out square factors gives a squarefree defining polynomial of odd degree at most five. Its degree-two map to the \(u\)-line has a unique point above infinity, ramified of index two because the order of \(Q\) is odd. At this point \(u\) has pole order two, \(y\) has pole order five by the original equation, and hence
\[
                  (y-2T\Gamma)/u\ \text{has pole order three}. \tag{14}
\]
This assertion is valid with repeated roots of \(Q\); it concerns the smooth normalization, not smoothness of the original affine model.

Delete the point at infinity, points over \(u=0\), and the roots of \(Q\) from the normalization. There are at most \(1+2(1+5)\) deleted geometric points. Away from these points the affine model maps bijectively to the normalization, and the discarded terms of (13) cost only \(O(1)\). On this smooth connected open curve consider the rank-one sheaf
\[
 \mathcal L_\psi\big((y-2T\Gamma)/u\big)\otimes
                 \mathcal K_\chi(P_3(u)).
\]
It is pure of weight zero. The Artin–Schreier factor is geometrically nontrivial: its local pole of order three in (14) is prime to the characteristic \(q\ge7\), so it has positive Swan conductor (indeed three) there. The Kummer factor is tame and cannot cancel this wild inertia. Equivalently, a simple Artin–Schreier coboundary cannot have prime-to-characteristic highest pole order three at this place. Thus the rank-one tensor product has no trivial geometric quotient. The Swan conductors are uniformly bounded: the Artin–Schreier rational function has pole order three at infinity, and at finite points it can have a pole only over \(u=0\), of order at most two per point from the degree-two map; the Kummer factor is everywhere tame. All other points removed for normalization or zeros of \(P_3\) only contribute bounded tame data.

Consequently \(H_c^0,H_c^2\) vanish, and the Grothendieck–Ogg–Shafarevich formula gives an absolute bound on \(\dim H_c^1\) using the genus and the bounded removed points and Swan conductors. By Deligne, *La conjecture de Weil II*, Theorem 3.3.1, https://www.numdam.org/item/PMIHES_1980__52__137_0/, the Frobenius eigenvalues on this weight-zero sheaf's \(H_c^1\) have complex absolute values at most \(\sqrt q\). The trace formula therefore bounds (13) by \(O(\sqrt q)\), uniformly in all coefficients including all vanishing or coincident roots of the polynomials. There is no Newton-face restriction; the exact odd pole at infinity is the source of the cancellation.

### Consequences

This proves for the same normalized \(d\ne0\) angular trace
\[
 \boxed{\left|\sum_{u\bmod q}F(u,\alpha u^2+\beta u+s)e_q(\lambda u)\right|
 \ll \sqrt q
 \quad\text{unless }\lambda=0,\ T=0,\ C'=0,\ U=0.}
 \tag{15}
\]
The exceptional case costs \(O(q)\), and occurs for at most one offset (and only one twist). This supersedes the generic coefficient and limited-twist bounds of sections 3 and 5 when only their magnitude conclusion is needed. In particular an actual interval of length \(U_*\le q\) in \(u\) and a bounded offset weight supported on \(\Delta\) residues yield
\[
 O(\Delta\sqrt q\log q+U_*),
\tag{16}
\]
by normalized Fourier expansion of the interval, using its \(O(\log q)\) absolute coefficient sum and \(O(U_*/q)\) coefficient at the unique possible exceptional twist. If the exceptional simultaneous conditions are absent, the \(U_*\) term is not needed.

The \(d=0\) branch of the unmasked complete trace remains explicit from the two orthogonality equations in section 3; for a twist it can be retained separately. No estimate for a real rather than modular parabola follows automatically from (15) or (16). Two independent mathematical cross-checks passed the full twisted identity, Salié formula, normalization at infinity, conductor bound, and exceptional offset count. Internal AI review only; real conormal transfer remains unproved.