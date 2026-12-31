# Universal elementary common binary form and lattice triangle

Research note, December 31, 2026. Independently AI-audited by the arithmetic and root reviewers. This strengthens the earlier common ideal class formulation by elementary identities valid for every normalized tuple. It does not imply that the common reduced minimum is small.

Let a<b<c be positive pairwise coprime integers, m,k positive, and suppose
kabc=m(ab+bc+ca)+a+b+c.
Put D=m²+k, Δ=3m²+4k, h=ak−m>0, N=am+1, and
U=U_ab=abk−m(a+b)−1=h b−N,
V=U_ac=ack−m(a+c)−1=h c−N,
W=U_bc=bck−m(b+c)−1.
All three U,V,W are positive by the normal equation; in particular U c=N b+a, V b=N c+a. We have
UV=N²+a h=1+ma+a²D.
Consequently gcd(UV,a)=1.

## 1. Elementary pair chart

Choose any integer d satisfying d U≡1 mod a (if a=1 there is no restriction). Define
r0=U,
B0=m+2(1−d U)/a,
C0=(V+d² U−d(ma+2))/a².
The coefficients are integers: set j=(d U−1)/a. Multiplying the numerator of C0 by U gives
UV+(d U)²−d U(ma+2)=a²(D+j²−jm).
Since gcd(U,a)=1, C0 is integral. Moreover B0=m−2j and
4 U C0−B0²=4(D+j²−jm)−(m−2j)²=3m²+4k=Δ.
Thus Q(X,Y)=U X²+B0 XY+C0 Y² is integral positive definite, with discriminant −Δ. It need not be primitive, and no fundamental-discriminant or conductor assumption is needed.

Let S be its symmetric Gram matrix, J=[[0,1],[-1,0]], H=S−mJ/2. H has integral entries and det H=D. For u=(1,0), w=(d,a) we have
Q(u)=U, Q(w)=V, u^T H w=1, det(u,w)=a.
The identities follow immediately from the displayed formulas (Q(w)=V by cancellation). Both vectors are primitive by the bilinear integer value one.

All choices of d modulo a yield SL₂(Z)-equivalent forms, because replacing d by d+na changes the basis by an integral shear. Under any oriented integral basis change T, S transforms by T^T S T and J is preserved; the same is true of H, while u,w transform by T^-1. Reduction of positive binary forms is therefore legitimate even if Q is nonprimitive. The strong positive Eisenstein completion (see [C3-153](C3-153-unconditional-reduced-form-positive-norm.md)) applies without ideal-class hypotheses, giving the universal local AR² count in balanced hard boxes where P=u2w2≠0. The P=0 argument uses only primitivity of u,w and sizes U,V≫M≥r.

## 2. Third vector is automatically integral

Define v=(c u−b w)/a. In the original chart this is v=((c−bd)/a,−b). From c U−b N=a, reduce modulo a: c U≡b, and dU≡1, hence c≡bd mod a. Thus v is integral.

Since w^T H u=u^T H w+m det(u,w)=1+ma=N, the recovery relations give
v^T H u=(c U−b N)/a=1,
w^T H v=(c N−b V)/a=−1.
Also det(v,u)=b and det(w,v)=−c. Both v and the other vectors are primitive by integer pairing one. By the two-dimensional Gram determinant identity,
Q(v)Q(u)=[v^T S u]²+det(S) det(v,u)²
=(1+mb/2)²+Δ b²/4=1+mb+D b².
This last expression is Norm(A_b)=U_ab U_bc, either by direct expansion or the original normal equation. As Q(u)=U>0, Q(v)=W.

We now have the exact integer triple:
  a v=c u−b w,
  det(u,w)=a, det(v,u)=b, det(w,v)=−c,
  u^T H w=1, v^T H u=1, w^T H v=−1,
  Q(u)=U_ab, Q(v)=U_bc, Q(w)=U_ac.
This is the elementary lattice equivalent of the oriented common ideal-class triangle, for all actual normal tuples, independent of conductor or ramified primes.

## 3. All three vertex charts are the same lattice class

For the cyclic vertex b chart use ordered pair (v,u): pairing one, positive determinant b, norms U_bc,U_ab. Since v is primitive, extend it to an oriented integer basis, so in those coordinates u=(d_b,b). Its pairing condition gives U_bc d_b+(B_b−m)b/2=1, hence d_b U_bc≡1 mod b. The norm Q(u)=U_ab then forces exactly the C coefficient in the elementary construction in section 1, with a replaced by b and neighbors cyclically ordered.

For vertex c likewise use ordered pair (w,−v): pairing one, determinant c, norms U_ac,U_bc. Extend primitive w to an oriented integer basis and recover the same canonical formula. Therefore all three cyclic vertex charts are properly SL₂(Z)-equivalent. If the order of the two neighbors is reversed, one may pass to the inverse/orientation-reversed class; the reduced minimum is unchanged.

In particular, the three reduced minima are equal, not three independent class parameters, and composing their classes gives no new inequality forcing one of them small. This is a structural obstruction to a strategy that hopes to average or pigeonhole three independent minima.

## 4. Positive lattice triangle identity

For any integer linear functional ℓ, put x=ℓ(u), y=ℓ(w), z=ℓ(v). Then a z=c x−b y. With ℓ viewed as a column vector, Jℓ is its perpendicular. Inverting the basis (u,w) (determinant a) gives
a² Q(Jℓ)=U y²+V x²−(ma+2)xy.
Substitute U=(mab+a+b)/c and V=(mac+a+c)/b. Use
a² z²=(c x−b y)²
to obtain the exact positive identity
2abc Q(Jℓ)=(m a²+2a) z²+(m b²+2b) y²+(m c²+2c) x².
For ℓ selecting second coordinates this is the identity for the leading coefficient r; for first coordinates it gives C0. Polarization gives the full symmetric matrix equality
2abc J^T S J=(ma²+2a) v v^T+(mb²+2b) w w^T+(mc²+2c)u u^T.

Geometrically, a v,b w,−c u are the three side vectors of a lattice triangle, with contents exactly a,b,c (primitive underlying vectors) and area abc/2. The common quadratic form records a weighted positive second-moment tensor of those side directions. This may be useful for further arithmetic packing, but the identity alone provides no upper bound on generic reduced minimum r.

Open issue: show a meaningful proportion or suitable average of actual hard tuples have r below the Eisenstein threshold, or control the high-minimum class by a different counting method. Equality of the three minima rules out an unsupported independent-class heuristic.

## Formal algebra verification

[C3TriangleAlgebra.lean](C3TriangleAlgebra.lean) contains eight universal integer polynomial identities for the triangle inertia, null-cone identities, plane discriminant, and rational-line resultant, kernel-checked using Lean 4.19.0 with Std, exit code 0 and no `sorry`. The real sign arguments, geometric lattice count and analytic divisor bounds are proved in the mathematical text; they are not asserted to be formally verified by this file.
