# Gcd-free norm recovery and rational reduced-minimum Pell sectors

Research note, 31 December 2026. Uses the unconditional reduced chart of [C3-153](C3-153-unconditional-reduced-form-positive-norm.md). Independently audited by the review and root lanes; external human peer review pending. These are exact refinements and restricted endpoint sectors, not a generic high-minimum estimate or a global exponent improvement.

We retain a normalized box a≈A,b≈B,c≈C,m≈M, ordered, ABCM³≤X, k≪K=M/A, and restrict to reduced minimum r≈M and P=u2 w2≠0. Recall the integral reduced Q=[r,B0,C0], |B0|≤r≤C0, discriminant −Δ=−(3m²+4k), H=[[r,(B0−m)/2],[(B0+m)/2,C0]], primitive vectors u,w with det(u,w)=a and u^THw=1. Put x=u2,y=w2,P=xy,Z=u1 y+x w1,Y=rZ+B0P. The widths give |P|≪A in this high-minimum sector. The exact positive norm completion is
  Y²=r²a²+2rmaP+4rP−(3m²+4k)P²,
equivalently
  (3mP−ra)²+3Y²=4r²a²+12rP−12kP².

## 1. Gcd-free representation recovery (also applies to small minimum)

Fix a,r,k,P≠0 and a positive-norm representation (X0,Y), which determines m. Instead of counting B0 residues first and paying gcd(P,r), choose the signed factor pair x y=P (divisor-many) first.

Let g=gcd(x,y)>0. The integer solutions p=u1,v=w1 to p y−x v=a, if any, form the progression
  p=p0+(x/g)j,   v=v0+(y/g)j,
so Z=Z0+2P j/g. For every actual representation gcd(g,r)=1: otherwise a prime dividing r,x,y would annihilate all terms of the integral bilinear relation u^T H w=1 modulo that prime. Thus
  B0=(Y−r Z0)/P−2r j/g.
If two j give integral B0, then g divides 2(j−j'), since gcd(g,r)=1. Distinct admissible B0 values are consequently separated by at least 2r/gcd(g,2)≥r. The reduced interval |B0|≤r contains at most three. Recover C0 from Δ and B0, and recover u,w. Hence fixed a,r,k,P and representation (X0,Y) have X^ε recoveries with NO gcd(P,r) factor. The same holds if m,Y are supplied directly.

To recover actual tuples, compute U=Q(u),V=Q(w),N=am+1,h=ak−m, then b=(U+N)/h,c=(V+N)/h, accepting only actual positive integral solutions. This is an upper count, not an assumption of integrality for arbitrary representations. Signs of P,x,y are included. This proof also makes the C3-153 A R² bound immediate from the number of nonzero P in |P|≪Ar/M, without a gcd average.

## 2. Rational minimum ratio: exact Pell equation

Fix positive polynomial-height integers q,ell, and the integer gap d=q m−ell r. Substitute m=(ell r+d)/q into the first norm equation and multiply by q²:
  (qY)² = A0 r²+B1 r+C1,
where
  A0=(qa−ell P)(qa+3ell P),
  B1=2q d aP+4q²P−6ell d P²,
  C1=−(3d²+4q²k)P²<0.
All coefficients are integers of polynomial height.

### Nondegenerate case: A0≠0

Completing the square gives
  (2 A0 r+B1)²−4A0(qY)²=B1²−4A0 C1.
For fixed a,k,P,q,ell,d, there are O_ε(X^ε) possible r,Y with polynomial height.

Indeed, if A0>0 the right side is strictly positive because C1<0. If A0 is a positive square, this is a difference of two integer squares with fixed nonzero product, so divisor-many. If A0>0 is nonsquare, embed it as the norm equation for (2A0 r+B1)+2(qY) sqrt(A0) in the maximal order of Q(sqrt(A0)). A fixed nonzero integer norm has divisor-many integral ideals (unique factorization of ideals, at most two prime ideals over each rational prime); for a fixed principal ideal, generators differ by units. In a real quadratic field the fundamental unit in absolute value is uniformly ≥(1+sqrt(5))/2. Both embeddings of any counted element are of polynomial height, and their nonzero product is an integer, hence their absolute values are also bounded below by an inverse polynomial. There are therefore O(log X) admissible unit multiples per ideal, uniformly in the field. This gives the stated subpower estimate without any assumption of unique factorization of elements.

If A0<0 the expression is positive definite. A negative right side gives no solutions, zero forces both coordinates zero, and a positive value is an imaginary-quadratic norm equation with the same ideal divisor argument and finite unit group. In all cases each norm pair determines r uniquely and qY determines Y.

By Section 1, r,Y produce divisor-many actual recoveries. For fixed q,ell and |d|≤D0, summing a,k,P,d gives
  ≪_ε X^ε M A (D0+1)
in the nondegenerate high-minimum sector.

### Degenerate case: A0=0

For each a,q,ell, this forces P=qa/ell or P=−qa/(3ell), hence at most two nonzero integral possibilities. Now
  (qY)²=B1 r+C1.
Since C1<0 and r>0, no solutions exist if B1≤0. Otherwise put Z1=qY. Its absolute value is O(sqrt(B1 M)), and
  Z1²≡C1 (mod B1).
The roots of this congruence lie in O_ε(X^ε) residue classes modulo a modulus at least sqrt(B1). Here is the exact prime-power justification. For p^e||B1, if v_p(C1)≥e, every root is divisible by p^ceil(e/2). If 0≤v_p(C1)<e is odd, there are no roots. Otherwise v_p(C1)=2f<e and a root has Z1=p^f u with u a unit satisfying u²≡C1/p^(2f) mod p^(e−2f). There are at most two unit-root classes for odd p and at most four for p=2, and each lifts to one class for Z1 modulo p^(e−f)≥p^ceil(e/2). CRT gives the claim, including B1=1. Therefore the Z1 interval contains O_ε(X^ε(1+sqrt M)) possible roots, each fixing r and Y.

By gcd-free recovery, summing a,k,d with the at most two P labels yields
  ≪_ε X^ε M^(3/2)(D0+1).
In the balanced hard regime M≤A² this is no larger than M A (D0+1). Without that regime the additional degenerate term must be retained.

## 3. Weighted rational-minimum endpoint sectors

Put G=(ABC)^(1/3). Under M≤A² and r≈M, the combined estimate for each fixed q,ell and |q m−ell r|≤D0 is
  ≪_ε X^ε M A(D0+1).
In particular this has endpoint size X^(1/3+ε) when D0≪G/A.

For a weighted union, take fixed η>0 and
  q≤Q0≤(G/A)^(1/2),
  D_q=min(M,G/(A q^(2+η))).
Since m≈M and r≈M, |q m−ell r|≤D_q implies only O(q) positive integer ell labels (all q,ell polynomial height). Thus the union is bounded by
  ≪_ε X^ε M A Σ_{q≤Q0} q(D_q+1)
  ≪_{ε,η} X^ε M A [ (G/A) Σ q^(−1−η)+Q0²]
  ≪ X^(1/3+ε).
This is a genuine endpoint sector for unusually close rational ratios m/r. No assertion that typical high-minimum forms fall in this union; an ordinary Dirichlet cover would have much larger gap and label entropy.

## 4. Exclusion of near-hexagonal reduced minimum

If k=o(M), then reduction implies r≤sqrt((3m²+4k)/3)<m+1 for large occupied boxes, so r≤m. Suppose r≈M and write δ=m−r≥0, u=C0−r≥0, v=r−|B0|≥0 (v≤r). The discriminant identity gives
  3r²+4ru+2rv−v²=3(r+δ)²+4k,
or
  r(4u+2v−6δ)=3δ²+v²+4k.
The right side is strictly positive. Also 2rv−v²≥rv, whence
  v≤6δ+3δ²/r+4k/r.
If δ≤c sqrt r for a sufficiently small absolute c and k=o(r), the right side in the rearranged identity is strictly between zero and r for large r. This is impossible because its left side is an integral multiple of r. Consequently m−r≫sqrt M in this high-minimum regime. Both k=o(M) and M≤A² hold with fixed margins in the balanced hard neighborhoods under study. In particular the rational-minimum sector around m/r=1 with a bounded or sufficiently small gap is empty there.

The exclusion concerns the very top edge r close to m; it does not remove r≈M with ratio bounded away from 1.

## 5. Scope

Gcd-free recovery is an exact strengthening of the representation counting step for all P≠0 reduced charts. The rational-minimum Pell argument gives endpoint bounds on the stated major-arc union, including both signs of P and degenerate slopes under M≤A². The near-hexagonal gap is a separate exact exclusion. None of these statements controls generic high-minimum ratios m/r or the generic C3 endpoint. No global exponent improvement is asserted.