# C3-133: Primitive-shear projections and a direct global \(149/438\) candidate

**Internally cross-audited proof candidate, 31 December 2026.** Subject to independent human review of the full analytic chain, the following argument improves C3-132:
\[
 C_3(X)\ll_\varepsilon X^{149/438+\varepsilon}
 =X^{1/3+1/146+\varepsilon}.
\]
This transfer does not use the old affine-lattice subdivision or any conjectural energy estimate. See C3-121, C3-124, C3-127, C3-130 and [C3-132](C3-132-no-lattice-global-16-over-47.md) for the fixed-\((a,b)\) graph, auxiliary surface determinant, and four analytic regions. This note gives the strengthened persistent-curve bounds and exact global transfer.

## 1. Notation and general curve bounds

Use \(x=s-s_c,y=k,Q=A_0x+Q_c,\ A_0=a+b,\ J=s+a,\ L=a^2s-\ell Q\), with graph \(Qw=Ly+J\). Write \(\alpha_N=a^2b^2,\beta_N=a^2+ab+b^2\). Actual tuples satisfy \(Q\mid\alpha_N y+\beta_N\); \(\gcd(A_0,\alpha_N)=\gcd(Q_c,A_0)=\gcd(\alpha_N,\beta_N)=1\). The opposite basepoint is \(P_*=(-Q_c/A_0,-\beta_N/\alpha_N)\). The box parameters are \(\alpha,\beta,\gamma,\mu,u\), \(K=\mu-\alpha,\ W=K+\max(0,u+2\alpha-2\gamma)\), and \(B=\beta+\gamma\).

For a primitive absolutely irreducible persistent factor \(G(x,y)\) of bounded degree \(d\) and polynomial height, if \(G(P_*)\ne0\), clear denominators after replacing \((x,y)\) with \((Q,\alpha_Ny+\beta_N)\). Then \(Q\) divides a fixed nonzero integer of polynomial height, so divisor-many \(Q\), each fixing \(x\); the congruence \(hQ\equiv s+a\bmod a^2s\) fixes \(h\), since \(\gcd(Q,a^2s)=1\) and the \(h\)-width is strictly less than the modulus throughout the certified regions (C3-127). Then \(k\) is fixed. A factor fixing \(x\) or \(y\) also costs a divisor factor.

For \(y\)-degree one and \(d\le4\), write \(y=P(x)/D(x)\) with coprime polynomials. Nonconstant \(D\) divides a fixed resultant. For constant denominator \(d_0\), primitivity and the rational root at \(P_*\) give \(\alpha_N\mid d_0\). For each \(p^e\parallel d_0\), the roots of \(P\bmod p^e\) are contained in at most \(n=\deg P\) classes mod \(p^{\lceil e/n\rceil}\): \(n+1\) distinct such classes would, by Lagrange interpolation, force every coefficient divisible by \(p\) (each denominator valuation at most \(n(\lceil e/n\rceil-1)<e\)), contradicting primitivity. CRT gives step at least \(d_0^{1/n}\gg X^{(\alpha+\beta)/2}\) with subpower-many classes. The exponent is at most \(\max(0,u-(\alpha+\beta)/2)\).

For \(j=\deg_yG\ge2\), leading coefficient \(P_j\), and \(P_j(x_*)=0\), the primitive factor \(Q\mid P_j\) gives scaled Mahler log-height exponent \(H_G\ge B+jK\). Otherwise the rational-root theorem gives \(\alpha_N\mid A_0^{\deg P_j}P_j(x_*)\), whence
\[
 H_G\ge 2\alpha+2\beta-(B-u)(d-j)+jK.
\]
The ordinary determinant exponent is \(\max(0,(d(u+K)-H_G)/d^2)\). For \(j\ge d-1\), \(d\ge3\), this is bounded by the maximum of zero and
\[
 (du+K-B)/d^2,\qquad ((d-1)u+K-2\alpha-\beta+\gamma)/d^2.
\]
For \(d=2,j=2\) the corresponding expressions are \((2u-B)/4,(2u-2\alpha-2\beta)/4\).

## 2. Primitive shear and projected curve

The weighted curve determinant input of C3-130/132 in general form is as follows. If the leading monomial of a primitive absolutely irreducible curve with box exponents \((u,V)\) is \(x^iz^j\) in the filtration \(pi+qj\), write \(t=p/q>0\) and let \(H\) denote its scaled Mahler log-height exponent. The bound is
\[
 P\le\max\left(0,\frac{iVt^2+ju+(iu+jV-H)t}{(it+j)^2}\right).
\]
Indeed multiplication by the curve in the filtered monomial spaces gives a primitive relation lattice (injectivity modulo every prime). The normal dimension is \((it+j)D/p+O(1)\); the relation-wedge Mahler bound and normal exponent sums give Archimedean coefficient \([iVt^2+ju+(iu+jV-H)t]/2\) times \((D/p)^2\log X\). Smooth-prime evaluation minors have valuation at least \(n(n-1)/2\). A finite prime pool avoiding the nonzero gradient at each point, followed by Bezout on each smooth class, gives the stated exponent. With \(t\) arbitrarily close to \(u/V\) and \(H\ge iu+jV\), this gives \(uV/(iu+jV)\). All exponents allow arbitrarily small positive slack for the bounded degree and polynomial height.

Choose integer \(\ell\) in an interval of length \(X^\epsilon\) starting at the ceiling of the centering slope, excluding \(\ell=0\bmod p\) for primes \(p\mid a\) and \(\ell=a\bmod p\) for primes \(p\mid b\). Inclusion-exclusion gives \(X^\epsilon\prod_{p\mid ab}(1-1/p)+O(2^{\omega(ab)})=X^{\epsilon-o(1)}\) admissible choices. Also exclude the bounded number for which the root of \(L\) is a root of \(P_j\). The width increases by only \(X^\epsilon\). Since \(\operatorname{Res}(Q,L)=\pm a^2b^2\), any prime dividing the content of \(L\) divides \(ab\), but its linear coefficient \(L_1=a^2-\ell A_0\) is nonzero modulo every such prime. Thus \(L\) is primitive. Moreover \(|L_1|\gg X^{2\alpha+\beta-\gamma}\) (the one-sided choice makes \(L_1\le-a^2b^2/Q_c\)).

For a smooth basepoint, substitute \(y=(Qw-J)/L\) and form
\[
 N=\sum_{i=0}^j P_i(x)(Qw-J)^iL^{j-i}.
\]
It is primitive: \(Q,L\) are nonzero in every \(\mathbb F_p[x]\), and this substitution is injective over \(\mathbb F_p(x)\). It has no factor \(L\) by choice of shear. At \(x=x_*\), substitution gives \(y_*\), hence \(Q\mid N\). The first derivative of \(N\) there is a nonzero multiple of \(G_x+G_y\) times the affine first-order variation of \(y\), more precisely \(G_x+G_y(A_0 w-1-L_1y_*)/L(x_*)\), which is not identically zero in \(w\) by smoothness. Hence exactly one \(Q\) factor. The residual \(T=N/Q\) is integral, primitive, and absolutely irreducible by birational localization away from \(QL=0\); exceptional \(L=0\) fixes \(x\) and costs a divisor factor. Its highest \(w\)-coefficient is \(P_jQ^{j-1}\), without content loss.

## 3. Complete persistent envelope

The degree-two/three, and degree-four \(j\ge3\) cases are covered by section 1. For a quartic \(j=2\), write \(p_{22}\) for the leading coefficient of \(P_2\).

* If \(p_{22}\ne0\) and \(P_2(x_*)=0\), the factor \(Q\) and degree-one quotient give \(H\ge u+2K+B\); bound \((3u+2K-B)/16\).
* If \(p_{22}=0\), \(P_2(x_*)\ne0\), the degree is at most one; bound \((3u+2K-2\alpha-\beta+\gamma)/16\).
* If \(p_{22}=0\), \(P_2(x_*)=0\), \(P_2=t_0Q\). The specialization \(G(x_*,Y)\) is a nonzero linear polynomial with the indicated root, so the basepoint is smooth. The projected residual has degree 4 or 5, and \(w^2\)-coefficient \(t_0Q^2\) gives height \(2B+2W\); ordinary bounds \((4u+2W-2B)/16,(5u+3W-2B)/25\).
* If \(p_{22},P_2(x_*)\ne0\) and the basepoint is singular, the repeated-root rational-root theorem gives \(\alpha_N^2\mid A_0^2P_2(x_*)\); bound \((2u+2K-4\alpha-2\beta+2\gamma)/16\).
* In the remaining smooth case, the residual LM is \(x^3w^2\) under \(3:4\); the full coefficient Mahler product gives \(H\ge2u+2W+B\), bound \((44u+27W-12B)/289\).

For degree five \(j\ge4\), section 1 applies. For \(j\le3\) first separate \(p_{23}\ne0\) (so \(j=3\)).
* If \(P_3(x_*)=0\), the leading coefficient is an integer multiple of \(A_0\); height at least \(2u+3K+\beta\); bound \((3u+2K-\beta)/25\).
* If \(P_3(x_*)\ne0\) and singular, the repeated-root divisibility gives height \(4\alpha+2\beta-2\gamma+2u+3K\); bound \((3u+2K-4\alpha-2\beta+2\gamma)/25\).
* If smooth, use projection. The residual has degree at most seven and \(w\)-degree three; LM \(x^4w^3\) under \(3:4\), with \(H\ge2u+3W+2B\) by the whole highest coefficient. Bound \((3W+6u-2B)/48\).

If \(p_{23}=0\), the \(4:3\) weighted LM of the original curve is \(x^5,x^4y\) or \(x^3y^2\). The first two give \(K/5,(64K+9u)/361\). The third has \(p_{32}\ne0\), \(j=2\) or 3, and \(\deg P_3\le1\).
* For a singular basepoint the specialization \(G(x_*,Y)\) is nonzero and has repeated root, of actual degree \(j_*\ge2\). If \(j_*=2\), \(\deg P_{j_*}\le3\) gives height \(4\alpha+\beta-3\gamma+3u+2K\); if \(j_*=3\), degree at most one gives \(4\alpha+3\beta-\gamma+u+3K\), at least the preceding bound since \(u\le\gamma\). Thus the common cap is \((2u+3K-4\alpha-\beta+3\gamma)/25\).
* For smooth \(j=2\), the projected LM is \(x^4w^2\) under \(3:4\), highest coefficient \(P_2Q\) gives \(H\ge3u+2W+B\), bound \((36W+44u-12B)/400\).
* For smooth \(j=3\), the residual's \(w^3\)-coefficient has \(x\)-degree at most three; its \(w^2\)-coefficient \(Q(P_2L-3P_3J)\) has nonzero \(x^5\)-coefficient \(p_{32}A_0L_1\). LM \(x^5w^2\) has \(3:4\) weight 23, higher than other top terms. Height \(H\ge5u+2W+2\alpha+2\beta-\gamma\), bound \((45W+32u-24\alpha-24\beta+12\gamma)/529\).

For \(6\le d\le9,\ j\ge d-1\) use section 1; for \(j\le d-2\), actual weighted top height is at least \(\min(du,2u+(d-2)K)\), so the raw determinant gives at most \(\max(K/6,uK/(2u+4K))\). A homogeneous concave tangent bounds this by \(\max(K/6,4u/49+9K/98)\). For \(d\ge10\) use bounded-degree Pila, \(\max(u,K)/10\).

Taking the maximum of these lines and zero is the persistent envelope \(P\).

## 4. Exact direct transfer

Let \(z=149/438\). The same four compact old analytic \(U,V\) raw/optimized polyhedra of C3-124 cover all boxes not already bounded by \(X^{z+\epsilon}\). The exact base margins \((\min\alpha,\max(\beta-\mu),\max(F-E-3\alpha))\) are \((167/1752,-3/146,-3715/14016)\) and \((325/3066,-3/146,-135/511)\). Fix \(\theta=817/1000,\lambda=28071/40000\), a strict rational upper bound on the prism reciprocal. Write
\[
 r=\lambda\max(0,\theta(1+\theta)u/2+(1+3\theta)(K+W)/6-\theta(B+W)/2).
\]
The graph surface refinement of C3-121 gives total exponent \(\alpha+\beta+\gamma-u+r+\max(r,P)\). The shear cost is convex; \(r,P\) are maxima of affine expressions with nonnegative coefficient of \(W\), and hence convex in the box parameters and width. Therefore rational width witnesses at the finitely many vertices suffice by barycentric interpolation.

The [exact Fraction certificate](C3NoLattice146Certificate.py) enumerates \(5,9,5,9\) vertices, checks the base and width signs, reciprocal bound and strict target slack. Each region has identical peak \(3476062993339592161/10220000000000000000\), at \((125/1022,1/7,1/7,605/3066)\) and width \(49729/500000\). The strict margin is \(1811019981223517/30660000000000000000>10^{-5}\). This was reproduced independently by two AI reviewers and executed separately in Python by the coordinating agent. Small determinant/refinement slacks fit; summing dyadic boxes proves the stated candidate given the earlier analytic chain.

This is not a proof of the \(1/3\) endpoint. The certificate is a finite rational verification, not independent human peer review or formal verification of the analytic theorem.

The [selected-vertex Lean certificate](C3Mahler146Certificate.lean) comprises 29 finite arithmetic declarations and compiles under Lean 4.19.0 (exit status 0). It does not formalize the surface or curve determinants.
