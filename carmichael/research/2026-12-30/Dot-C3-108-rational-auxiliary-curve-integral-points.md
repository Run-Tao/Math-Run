# C3-108 — Uniform subpower actual counts on geometrically rational auxiliary curves

**Status.** Independently derived and cross-checked by AI reviewers. This handles the geometrically rational auxiliary curves in the isolated-top approach, with a fixed degree and polynomial coefficient height. It does not assert a general elliptic or higher-genus integral-point bound; the isolated top and global counting problems are not solved by this lemma alone.

Fix positive integers \(a,k,\ell\) of polynomial height in \(X\), and put \(t=1+a^2k\), \(s=b+c\), \(Q=bc+a(b+c)\), \(N=t(b+c)+a\), \(L=c-a\), and
\[
S_b=tb^2+ab+a^2.
\]
In the isolated other-vertex top chart, actual points have \(b,c,h,u\) positive integers of polynomial height, \(a<b<c\), satisfying
\[
h=N/Q,\qquad u=\ell S_b/(LQ).
\]
Here \(\ell=(c-a)/G\), \(u=U_{ab}/G\) for a positive divisor \(G\mid g_b\). The first relation alone will exclude the one-pole case below. This note refers to actual points, so all these exact identities and divisor counts apply.

## 1. Uniform rational-curve counting lemma

Let \(F(b,c)=0\) be an irreducible curve over \(\mathbf Q\) with geometrically rational normalization, bounded degree \(d\), and integer coefficient height at most \(X^{C_0}\), where \(d,C_0\) are fixed.
The number of actual points above this curve, with all coordinates of polynomial height in \(X\), is \(O_{\varepsilon,d,C_0}(X^\varepsilon)\).

### Polynomial-height parametrization, with uniformity in the curve

If there are fewer than three smooth rational projected actual points, the count is bounded by a degree-dependent constant: singular projected points are finite and uniformly bounded, and \(h,u\) are uniquely given by \(b,c\). Otherwise mark three such points of polynomial height.

The normalization of the projective rational curve is then \(\mathbf P^1_{\mathbf Q}\); the marked smooth points have rational lifts. There is a unique normalization map \(\mathbf P^1\to\overline C\) carrying \(0,1,\infty\) to these three points in the prescribed order. It is represented by a basepoint-free triple of homogeneous binary forms \(F_0,F_1,F_2\) of degree \(d=\deg \overline C\), since the normalization is generically degree one and the pullback of the hyperplane class has degree \(d\). The coefficients can be chosen rational.

We record why all coefficients may be bounded by a fixed power of \(X\), not merely by an unspecified curve-dependent constant. Treat the form coefficients as unknowns; impose the coefficient equations \(F(F_1,F_2,F_0)\equiv0\) for the homogeneous plane equation, the three projective point conditions, and one nonzero coefficient normalized to 1. Basepoint-freeness can be expressed in a fixed affine chart by the nonvanishing resultant of two bounded-integer linear combinations of the three forms, introducing a variable inverse to the resultant. Such combinations exist: take a nonzero form, then avoid the finitely many linear conditions that the second combination vanish at one of its roots, choosing from a bounded integer grid depending only on \(d\). This works also when one of the forms vanishes identically. Thus all these equations have bounded number of variables and degrees, and coefficients of polynomial height.

Any solution in this chart is a basepoint-free degree-\(d\) morphism onto the degree-\(d\) plane curve, hence birational by the degree of the hyperplane pullback. The marked smooth points make it unique. In particular this chart has an isolated rational solution. The elementary fixed-degree elimination height bound gives coefficients of polynomial height. One way to justify uniformity of this elimination is to use a graded-order Gröbner algorithm: with bounded numbers and degrees of input polynomials, each adjoined nonzero remainder contributes a leading monomial outside the previous leading ideal. The maximum possible degree is bounded at each fixed step, and the finite-branching tree of possible strictly increasing monomial ideals has no infinite branch by the ascending chain condition on monomial ideals. Therefore its depth, the degrees, and the number of field operations in this fixed-size computation are bounded independently of coefficient height. The resulting zero-dimensional quotient has a bounded standard-monomial basis. Multiplication matrices give univariate characteristic polynomials of bounded degree and polynomial height for the coordinates of the solution; the rational root theorem supplies the desired rational coefficient height bound. This argument applies to the chart with the inverse-resultant variable, and does not assume a height bound on a freely chosen parametrization.

An actual projected point has a primitive parameter pair \((x,y)\in\mathbf Z^2\) up to sign, with polynomial height: take a nonconstant coordinate function \(F_i/F_0\); the homogeneous equation \(F_i(x,y)-b_i F_0(x,y)=0\) for its given affine value has bounded degree and polynomial-height coefficients. It is not identically zero, so the rational root theorem bounds the two primitive parameter coordinates (the point at infinity in the parameter is treated separately).

### At least two different geometric poles

Compose the normalization map with the rational functions \(h=N/Q,\ u=\ell S_b/(LQ)\). This gives a projective parametrization of the graph by bounded-degree binary forms of polynomial height, after clearing denominators and removing the common homogeneous factor. All these operations are of fixed bounded degrees, so preserve polynomial height. Denote its affine denominator and numerators by \(G_0,G_1,\ldots,G_r\), made homogeneous of the same degree, with no common projective zero.

If all affine graph coordinates have only one geometric pole on \(\mathbf P^1\), move that pole to infinity over \(\mathbf C\). Then \(b,c,h\) are polynomials in that coordinate. If both \(b,c\) are nonconstant, \(\deg Q=\deg b+\deg c>\max(\deg b,\deg c)\ge\deg N\). The nonzero polynomial \(h\) cannot satisfy \(hQ=N\). If one of \(b,c\) is constant, any actual point makes that constant a positive integer. The fixed-\((a,k,b)\) or fixed-\((a,k,c)\) identity
\[
U_{ab}Q=tb^2+ab+a^2
\]
(or its cyclic analogue) already allows divisor-many completions. It follows in the remaining case that \(G_0\) has at least two distinct geometric roots.

### Divisibility of the binary denominator and a uniform norm bound

Use bounded-coefficient linear combinations of the homogeneous forms to avoid common projective roots, and the homogeneous resultant identities on both coordinate charts. After clearing denominators these give a nonzero integer \(R_0\) of polynomial height such that \(R_0 x^n\) and \(R_0 y^n\) are integer polynomial combinations of the \(G_i(x,y)\), for a fixed bounded \(n\). (This is the standard binary resultant Bézout identity; all its determinants have fixed dimensions.) Since \((x,y)=1\), their common divisor divides \(R_0\).

At an integral graph point \(G_0(x,y)\) divides every other evaluated coordinate, hence the nonzero integer \(G_0(x,y)\) divides \(R_0\). Any primitive integer factor of \(G_0\) likewise has a value dividing \(R_0\), after adjusting the fixed content if necessary.

If \(G_0\) has two nonproportional rational linear factors, enumerate their two nonzero divisor values; the linear system has a unique rational parameter and so gives at most divisor-many primitive pairs. Otherwise, because there are at least two distinct geometric roots, some irreducible binary factor \(H(x,y)\) has degree \(n\ge2\). Let \(A_H\ne0\) be its leading coefficient in \(x\), and let \(\theta\) be \(A_H\) times a root of \(H(X,1)\). Then \(\theta\) is an algebraic integer of degree \(n\), and
\[
\operatorname{Norm}(A_Hx-\theta y)=A_H^{n-1}H(x,y).
\]
The right side is a nonzero divisor of the polynomial-height integer \(A_H^{n-1}R_0\). All conjugate absolute values are bounded above by a fixed power of \(X\), because the parameter and coefficients have polynomial height (Cauchy's root bound suffices), and bounded below by the inverse of a fixed power from the nonzero norm.

Uniformly in degree \(n\), there are divisor-many candidate integral ideals having norm dividing \(|A_H^{n-1}R_0|\): at each rational prime the at most \(n\) prime ideals have bounded allocations of exponents. Generators of the same principal ideal differ by units. In degree at most the fixed \(d\), the logarithmic vectors of nontorsion units have a uniform positive lower separation: if all logarithms approach zero, the monic integer minimal polynomials of the units have bounded coefficients, hence there are only finitely many such units of bounded degree; the zero logarithmic vector occurs only for roots of unity. Roots of unity of bounded degree have bounded order. Thus elementary packing in the \(O(\log X)\)-sized logarithmic box bounds the number of eligible generators per ideal by a fixed power of \(\log X\). This is uniform in the varying number field; no regulator or class number estimate is needed. Each \(A_Hx-\theta y\) determines \(x,y\) uniquely since \(\theta\notin\mathbf Q\).

The divisor bound and packing complete the \(X^\varepsilon\) estimate for the rational curve.

## 2. Explicit low-degree/base-point reduction

There is also an elementary specialization useful for the isolated-top determinant approach. If an auxiliary plane polynomial \(F\) does not pass through the two conjugate points \(Q=N=0\), then \(S_b\) and the integer polynomial \(t^d F(b,-b-a/t)\) clearing denominators have nonzero resultant. At actual points \((t,Q)=1\) from \(hQ=ts+a\) and \((a,t)=1\); \(Q\) divides both the two evaluated polynomials since \(c\equiv-b-a/t\bmod Q\). Thus \(Q\) divides that fixed nonzero integer of polynomial height, and \((a+b)(a+c)=Q+a^2\) gives divisor-many pairs.
If \(F\) avoids the two conjugate points \(L=S_b=0\), then \(G=(c-a)/\ell\) divides \(S_b\) and \(F(b,a)\), giving divisor-many \(G\) by their nonzero resultant, then fixed \(c\) and divisor-many actual completions.

In the remaining case \(F\) passes through all four distinct points
\[
(\beta,\bar\beta),(\bar\beta,\beta),(\beta,a),(\bar\beta,a),
\qquad t\beta^2+a\beta+a^2=0 .
\]
The ideal is the complete intersection generated by \(S_b\) and \(J=L N\). One can see the bounded-degree representation explicitly: divide \(F\) by \(S_b\) as a polynomial in \(b\); the remainder is linear in \(b\), and vanishing at \((\beta,a),(\bar\beta,a)\) makes it divisible by \(c-a\). The remaining polynomial vanishes at \((\beta,\bar\beta),(\bar\beta,\beta)\). Reduce by the linear \(N\), substituting \(c=-b-a/t\); the resulting polynomial of \(b\) is divisible by \(S_b\). This gives
\[
F=A_1 S_b+B_1 J,\qquad \deg A_1,\deg B_1\le\deg F-2,
\]
with rational coefficients of polynomial height, by fixed-degree divisions. At actual points \(A_1u+\ell B_1h=0\). In degree two, \(A_1,B_1\) are constants. Since the actual \(u\mid U_{ab}\) and \((h,U_{ab})=(h,t)=1\), this gives divisor-many \(h\) after clearing denominators, with divisor-many completions. The relaxed relation \((h,u)\mid\ell\) also follows from \(uL=\ell(h(a+b)-t)\).

This verifies a direct conic argument and shows why all other plane factors passing the four geometric base points require attention. The rational-curve lemma above applies beyond degree two. It does not settle arbitrary curves of positive genus through those points.
