# Cheap leading root does not imply large projective infinity multiplicity

2 Jan 2027. Explicit primitive absolutely irreducible algebraic counterexample to inferring full infinity multiplicity from the top coefficient alone, even when that coefficient is a pure power of a cheap projective root. This is NOT a counterexample to actual C3 estimates or to the full taper/concentration theorem; no abundance of genuine integer points on this curve is asserted.

Take coprime a=3,b=5, L=8,v=15,D=225,E=49. The rational basepoint in absolute (c,k) is c*=-15/8,k*=-49/225. Put
 F(k)=k+1, B(k)=30k+8, V(k)=225k+49,
 W(c,k)=c F(k)+B(k), G(c,k)=W(c,k)^2+c V(k)^2.
Then W(c*,k*)=0 (F(k*)=176/225, B(k*)=330/225) and V(k*)=0. The linear Taylor forms of W,V there are independent since ∂W/∂c=F(k*)≠0 and ∂V/∂k=225. The first nonzero Taylor form of G is W_1²+c* V_1², nonzero homogeneous degree 2. Thus its multiplicity is exactly r=2 and its partial degrees are (i,j)=(2,2).

The polynomial is primitive (coefficient of c²k² is 1). As quadratic in c, its discriminant is
 V²(V²+4FB) = V²(50745 k²+22202 k+2433).
The latter quadratic has nonzero discriminant -921536, hence is squarefree and not square in C(k). Therefore G is irreducible over C(k)[c]. The coefficient gcd in C[k] is one since the top coefficient is F², constant coefficient B² and gcd(F,B)=1 (B(-1)=-22≠0). Gauss's lemma gives absolute irreducibility.

The highest c-coefficient is C(k)=F(k)^2, a pure double root. Its primitive linear factor F(k*+LT)=176/225+8T has 2-adic coefficient content precisely v_2(L)=3, so per-factor deficit zero and allocated scalar 1. For any scaling X^K≥1 its normalized Mahler surplus is U=log_X max(1,1/X^K)=0. This is an exactly cheap leading root in the sense of allocation/rigidity.

But in reciprocal c-coordinate z=1/c,
 z²G(1/z,k)=(F(k)+zB(k))²+z V(k)².
At (z,k)=(0,-1), derivative in z is V(-1)²=(-176)²≠0. Thus the projective infinity multiplicity is ONE, not the leading-root multiplicity TWO. A common cheap pure-power top coefficient alone is insufficient to infer its multiplicity at the projective point or subtract its full multiplicity product in a Bezout intersection argument. A genuine taper-wide concentration theorem supplying the required orders of all lower coefficients is necessary. Even a proved fixed-fraction infinity intersection contribution would only subtract a constant fraction of the n² nonpersistent count unless one obtains asymptotically full cancellation or a different geometric count.

Computed explicit quadratic discriminant can be verified by expansion; no reliance on numerical evidence.


Internal independent mathematical cross-audit FULL PASS within the stated scope; no generic endpoint proof or external human review.
