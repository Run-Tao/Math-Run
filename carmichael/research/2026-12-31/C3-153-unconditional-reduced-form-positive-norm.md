# Elementary unconditional reduced-form chart and positive norm completion

Research note, 31 December 2026. This removes the fundamental-discriminant and ramification-coprimality hypotheses from the reduced chart used in C3-148 and C3-150. The counting bound is unconditional for normalized actual tuples in the indicated nonzero-coordinate sector. No new global exponent is asserted. The elementary construction and counting argument passed two independent AI-assisted mathematical audits; external human peer review is pending.

## 1. Construction without ideal classes

Let
  abc k=m(ab+bc+ca)+a+b+c
be the normalized equation, with positive pairwise coprime a<b<c, m,k>0. Put
  D=m²+k, Δ=3m²+4k, N=am+1, h=ak−m.
Then h>0 and
  hbc=N(b+c)+a.
Define
  U=hb−N=(Nb+a)/c,
  V=hc−N=(Nc+a)/b.
These are positive integers. The usual factorization is
  UV=N²+ah=D a²+ma+1,
and consequently gcd(a,U)=gcd(a,V)=1 and
  4UV−(ma+2)²=a² Δ.

Choose any integer d satisfying dU≡1 (mod a) (for a=1 the congruence is vacuous; one can take d=0). Define integer binary-form coefficients
  r0=U,
  B0=m+2(1−dU)/a,
  C0=[V+d² U−d(ma+2)]/a².
The coefficient B0 is integral and congruent to m modulo 2. The numerator defining C0, multiplied by U, is exactly
  D a²+(dU−1)²−ma(dU−1),
which is divisible by a². Because U is a unit modulo a², C0 is integral. Direct expansion gives
  4r0 C0−B0²=Δ>0.
Since r0>0, the form Q0(X,Y)=r0 X²+B0 XY+C0 Y² is positive definite.

Take the primitive integer column vectors u0=(1,0)^T and w0=(d,a)^T. They are primitive because gcd(d,a)=1, with the a=1 case automatic. They satisfy
  det(u0,w0)=a,
  Q0(u0)=U, Q0(w0)=V.
Writing H0=[[r0,(B0−m)/2],[(B0+m)/2,C0]], an integral matrix, the definition of B0 gives
  u0^T H0 w0=dU+a(B0−m)/2=1.

Reduce the positive definite integral binary form by an orientation-preserving unimodular change of basis. Thus choose S∈SL2(Z) so that
  Q(X,Y)=Q0(S(X,Y)^T)=r X²+B0' XY+C0' Y²,
with |B0'|≤r≤C0', r>0, and discriminant −Δ. Ordinary Euclidean reduction of positive definite integral forms works whether or not the form is primitive. Put u=S^{-1}u0,w=S^{-1}w0. Both remain primitive integer vectors, with det(u,w)=a and Q(u)=U,Q(w)=V. The symmetric matrix of Q transforms by congruence, and the skew part (m/2)[[0,−1],[1,0]] is invariant under SL2 because S^T J S=J. Hence
  H=[[r,(B0'−m)/2],[(B0'+m)/2,C0']],
  u^T H w=1.
This is exactly the reduced chart needed for the positive norm completion. No fundamental discriminant, maximal order, ideal class, unit, or coprimality with Δ assumption was used. The reduced form may be imprimitive, which causes no issue.

In what follows write B0,C0 for the reduced coefficients B0',C0'.

## 2. Uniform widths

Use ordered dyadic boxes a≈A,b≈B,c≈C,m≈M, A≤B≤C, ABC M³≤X. The exact equation gives k≪M/A, so Δ≈M². Reduction implies 3r²≤Δ, hence r≪M, and C0≥Δ/(4r)≫M²/r.

Completing the square gives
  Q(z1,z2)≥(C0−B0²/(4r))z2²≥(3/4)C0 z2².
Also Q(z1,z2)≥(r z1²+C0 z2²)/2 by |B0|≤r≤C0. Since
  U≈M A B/C,    V≈M A C/B,
we obtain, for x=u2,y=w2,
  |x|≪sqrt(A r B/(M C)),
  |y|≪sqrt(A r C/(M B)),
and therefore |P|=|xy|≪Ar/M.

The nonzero-coordinate restriction is automatic whenever min(U,V)>R or, in particular, throughout any logarithmic neighborhood where r≪M but AB/C and AC/B grow by fixed positive powers. To see this, if x=0 then primitive u implies u1=±1, hence Q(u)=r=U; similarly y=0 implies V=r. In the historical T35 box A=T⁴,B=C=T⁵,M=T⁷ and the balanced T21 endpoint box A=B=C=T³,M=T⁴, both U,V≫M by a fixed power. Thus P≠0 for every actual tuple in sufficiently small balanced critical neighborhoods, without any discriminant or ramification restriction. Outside this condition the theorem below expressly counts the P≠0 sector.

## 3. Exact positive norm completion

Put x=u2,y=w2,P=xy≠0, Z=u1 y+x w1. The determinant condition gives
  Z²−a²=4u1 w1 P.
The bilinear condition gives
  2r u1 w1+B0 Z−ma+2C0 P=2.
Multiplying by 2P,
  r(Z²−a²)+2B0PZ+4C0P²−2maP=4P.
Set Y=rZ+B0P and use 4rC0−B0²=Δ. Completing the first square gives
  Y²=r²a²+2rmaP+4rP−ΔP².
Multiply by 3 and complete the remaining square with Δ=3m²+4k:
  (3mP−ra)²+3Y²=4r²a²+12rP−12kP².
All quantities are integers; P may have either sign.

## 4. All-tuple counting in the P≠0 sector

Fix a,r,k,P≠0. The right side of the last equation is an integer of polynomial height. If negative there are no representations; if zero only (0,0); if positive its representations X0²+3Y² are O_ε(X^ε). For completeness view X0+Y sqrt(−3) as an algebraic integer in the maximal order of Q(sqrt(−3)); it has the specified norm. Unique ideal factorization gives divisor-many ideals of that norm (at most two prime ideals over each rational prime), and each principal ideal has at most six generators of a given norm because the unit group is finite. This bound is uniform and does not assume the constructed form is primitive.

Each representation gives m=(X0+ra)/(3P), discarded unless admissible. The congruence B0P≡Y mod r and reduced range |B0|≤r give O(gcd(P,r)) possible B0, since a soluble linear congruence modulo r has gcd(P,r) residue classes. Recover Z=(Y−B0P)/r and C0=(B0²+Δ)/(4r). The signed integer factor pairs x y=P are divisor-many; then u1=(Z+a)/(2y), w1=(Z−a)/(2x), if integral. Recover Q(u)=U,Q(w)=V and
  h=ak−m, N=am+1, b=(U+N)/h, c=(V+N)/h.
Every counted representation thus completes to at most divisor-many actual tuples, after discarding nonpositive, nonintegral or otherwise invalid values. Every actual tuple in the sector supplied a reduced chart by Section 1, so accepting all admissible representations cannot undercount. No choice-of-class multiplicity is paid.

Consequently for r≤R the count is
  ≪_ε X^ε A K sum_{1≤r≤R} sum_{0<|P|≤C1 A r/M} gcd(P,r),
where K=M/A and C1 absolute. For any real L>0,
  sum_{0<|P|≤L} gcd(P,r)
    =2 sum_{d|r} φ(d) floor(L/d)
    ≤2 L τ(r)≪_ε X^ε L.
There is no extra endpoint term because zero P is excluded. Summing r≤R and using K=M/A gives
  N(P≠0,r≤R)≪_ε X^ε A R².
This bound is now unconditional on the normalized tuples, rather than restricted by discriminant or norm factors. In balanced critical neighborhoods P≠0 is automatic as established above.

The endpoint threshold is R≤M^(1/2)(BC/A²)^(1/6), up to strict power margin, since A R²≤M(ABC)^(1/3). The previously identified nonvacuous reduced-minimum windows at T35 and T21 therefore apply to all actual tuples there. The generic large minimum r≈M remains uncontrolled; the direct bound A M² is much too large for the endpoint. This removes hypotheses and simplifies the proof but by itself does not improve the global exponent.

## 5. Audit status

Independent AI-assisted reviewers passed the elementary construction and absence of hidden ideal-class dependence; the root reviewer separately checked the norm identities and count. [C3ElementaryForm.lean](C3ElementaryForm.lean) contains eight universally quantified algebraic theorems (numerator, scaled discriminant, norm, pairing, basis determinant, norm transform, bilinear transform and discriminant transform), kernel-checked with Lean 4.19.0 using Std, exit code 0, without `sorry`. The number-theoretic norm counts and reduction are classical mathematical steps, not claimed formally verified here.
## Subsequent strengthening

[C3-155](C3-155-universal-common-lattice-triangle.md) supplies the universal third vector and proves that all three vertex charts have exactly the same reduced minimum. [C3-156](C3-156-rational-minimum-pell-sectors.md) removes the gcd(P,r) recovery weight entirely by solving the determinant equation first, and applies Pell norm counting to certain high-minimum rational-ratio sectors. Neither establishes the generic endpoint.
