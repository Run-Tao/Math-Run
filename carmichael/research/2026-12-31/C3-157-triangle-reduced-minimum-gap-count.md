# Universal lattice triangle: a stronger rational-line count for the reduced minimum

Research note, 31 December 2026. Three independent AI-assisted mathematical auditors and the root reviewer verified the proof; external human review is pending. This uses the elementary all-tuple common form and the universal third-vector lattice triangle. The divisor resultant is the standard rational-line resultant already used in V2.1; its application to the three short coordinates is new in this research sequence. This is a substantially larger restricted reduced-minimum sector, not yet a global endpoint theorem.

## 1. All-tuple triangle and coordinate widths

Assume the normalized equation
  abc k=m(ab+bc+ca)+a+b+c
with positive pairwise coprime a<b<c and m,k>0. Put t=1+a²k,N=am+1,h=ak−m, D=m²+k, Δ=3m²+4k. Then h>0, and with S=b+c and Q=bc+aS we have hQ=tS+a.

Define U=U_ab=hb−N=(Nb+a)/c, V=U_ac=hc−N=(Nc+a)/b, and W=U_bc=(m bc+b+c)/a. All are positive integers. The elementary construction in [C3-153](C3-153-unconditional-reduced-form-positive-norm.md) supplies an integral positive definite reduced binary form
  f=[r,B0,C0],  |B0|≤r≤C0, 4rC0−B0²=Δ,
and primitive integer vectors u,w with det(u,w)=a, f(u)=U, f(w)=V, u^T H w=1, where
  H=[[r,(B0−m)/2],[(B0+m)/2,C0]]
is integral. In particular w^T H u=1+ma=N.

There is a third integer vector
  v=(c u−b w)/a.
Here integrality follows already in the initial chart u=(1,0),w=(d,a), d U≡1 mod a, since cU−bN=a implies c≡bd mod a. It is preserved by the same oriented integral change of basis used to reduce f. Moreover
  v^T H u=(cU−bN)/a=1,
so v is primitive. Directly from the symmetric quadratic form and the cross term ma+2,
  a² f(v)=c²U+b²V−bc(ma+2)
          =ma bc+a(b+c)=a² W.
Thus f(v)=W. This proves the common triangle here without any ideal or discriminant hypotheses beyond the actual normalized equation.

Take positive ordered dyadic scales a≈A,b≈B,c≈C,m≈M, ABCM³≤X, and count tuples with their reduced minimum r≤R. The original equation gives k≪M/A, Δ≈M², r≪M and C0≥Δ/(4r)≫M²/r. Completing the square and using |B0|≤r≤C0 yields
  f(z1,z2)≥(C0−B0²/(4r)) z2²≥(3/4)C0 z2².
The edge norms satisfy
  U≈M A B/C, V≈M A C/B, W≈M B C/A.
Consequently the three second coordinates
  x=u2, y=w2, z=v2
have the uniform widths
  |x|≤X1=O(sqrt(A R B/(M C))),
  |y|≤Y1=O(sqrt(A R C/(M B))),
  |z|≤Z1=O(sqrt(B C R/(M A))).
They obey the exact linear relation
  a z=c x−b y.
The widths are upper limits, not assumed pointwise lower limits.

## 2. Divisor completion from the three short labels

Fix the integers a,k,x,y,z. All are of polynomial height in X. We show that these labels give only O_ε(X^ε) possible actual tuples, including all signs and zero coordinates.

First assume x+y≠0. The exact relation and S=b+c give
  b=(xS−a z)/(x+y),
  c=(yS+a z)/(x+y).
Thus
  F(S)=(x+y)²Q
      =xy S²+[a(x−y)z+a(x+y)²]S−a²z²,
a polynomial with integral coefficients of degree at most two. The positive integer Q divides tS+a, since hQ=tS+a. It also divides F(S), so substitution of tS≡−a mod Q after multiplying by t² shows that Q divides
  R0=t² F(−a/t),
an integer of polynomial height. This resultant is NONZERO regardless of the signs of x,y,z: at the real argument S=−a/t, the recovered real b,c still sum to S, so
  bc+aS≤S²/4+aS=a²/(4t²)−a²/t<0
because t≥1. Since (x+y)²>0, F(−a/t)<0. Thus R0 is a negative nonzero integer, and its positive divisors Q are divisor-many.

For an actual tuple F(S)=(x+y)²Q>0. The polynomial F cannot be constant in any occupied cell, because its constant term −a²z² is nonpositive. Hence for each possible Q the equation F(S)=(x+y)²Q has at most two solutions S. The displayed formulas recover b,c uniquely if integral and ordered; h=(tS+a)/Q, m=ak−h then recover the tuple, discarding nonadmissible choices.

If x+y=0, then x≠0: otherwise both u2,w2 would vanish, contradicting det(u,w)=a>0. The relation becomes a z=x S, so S is fixed by the labels. If it is not a positive integer no tuple exists. Otherwise Q is again a positive divisor of tS+a, and b,c recover from sum S and product Q−aS (at most one ordered pair). The same h,m recovery applies.

This is the rational-line divisor argument without positivity assumptions on its slope coefficients. It neither uses primality nor reconstructs missing tuples.

## 3. Improved local count and endpoint sector

There are O(A·M/A)=O(M) choices of (a,k), and O((1+X1)(1+Y1)(1+Z1)) choices of the signed coordinate labels. Thus the all-tuple bound, with zero coordinates retained, is
  N(r≤R)≪_ε X^ε M (1+X1)(1+Y1)(1+Z1).

In a balanced critical logarithmic neighborhood all three second coordinates are nonzero. Indeed if a primitive vector has second coordinate zero its first coordinate is ±1, hence its norm is r. But U,V,W all exceed M by a fixed power when AB/C, AC/B, BC/A do so; in particular this holds in sufficiently small neighborhoods of the historical T35 and balanced T21 scales. Since r≪M, none of their second coordinates can vanish. On a nonempty such box each width is bounded below by an absolute positive constant, so the additive ones are absorbed. Multiplying the three displayed widths gives
  X1 Y1 Z1=O(sqrt(ABC) (R/M)^(3/2)).
Therefore
  N(r≤R)≪_ε X^ε M sqrt(ABC) (R/M)^(3/2).
This is unconditional and genuinely stronger than the previous A R² estimate over a substantial range.

The desired endpoint box bound M(ABC)^(1/3) follows whenever
  R≤M (ABC)^(-1/9),
up to strict power margins for logarithmic neighborhoods.

Examples:
* Historical T35 scales A=T⁴,B=C=T⁵,M=T⁷: ABC=T^14, so endpoint cutoff R≤T^(49/9) (~T^5.444), above the former T^(23/6). Strict saving below the old T^12 local count already holds for R<T^(17/3) by a power.
* Balanced T21 endpoint scales A=B=C=T³,M=T⁴: cutoff R≤T³, above the former T².
* In both cases the lower feasible P≠0 scale is roughly M/A, so these are nonvacuous wide windows.

All estimates count actual normalized tuples (or overcount via admissible reconstruction) without requiring primality, fundamental discriminant, or coprimality of norms with the discriminant. The generic high minimum r≈M remains open: this triangle count is then M sqrt(ABC), larger than the endpoint. No global exponent change is asserted.

## Audit status

Root independently checked the signed resultant, negativity at the real pole, F nonconstancy, widths and endpoint scales. Three additional independent mathematical audits returned PASS for the complete argument. The universal common form and [lattice triangle](C3-155-universal-common-lattice-triangle.md) had previously passed independent audits.

## Formal algebra verification

[C3TriangleAlgebra.lean](C3TriangleAlgebra.lean) contains eight universal integer polynomial identities for the triangle inertia, null-cone identities, plane discriminant, and rational-line resultant, kernel-checked using Lean 4.19.0 with Std, exit code 0 and no `sorry`. The real sign arguments, geometric lattice count and analytic divisor bounds are proved in the mathematical text; they are not asserted to be formally verified by this file.
