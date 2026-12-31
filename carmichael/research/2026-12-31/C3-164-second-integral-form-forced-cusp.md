# A second integral quadratic form and a forced cusp direction

Research structural note, 31 December 2026. Independently AI-audited PASS by a mathematical reviewer and the root reviewer; external human review pending. All identities below are exact for actual normalized tuples; the forced-minimum conclusion is local to C^2 ≪ AM with a fixed power margin. No new global count is asserted.

## 1. Universal lattice and notation

Use the independently audited universal common triangle: an integral positive binary form Q_old with Gram S_old, H=S_old−mJ/2, discr −Δ=−(3m²+4k), and primitive vectors u,v,w satisfying
a v=c u−b w,  det(u,w)=a, det(v,u)=b, det(w,v)=−c,
u^THw=1, v^THu=1, w^THv=−1,
Q_old(u)=U_ab, Q_old(w)=U_ac, Q_old(v)=U_bc.
Here J=[[0,1],[-1,0]]. The three vectors generate Z² because gcd of their minors gcd(a,b,c)=1. Set
S=b+c, Q=bc+aS, N=am+1, h=ak−m>0, t=1+a²k=N+a h, D_t=4t−1.
Then h Q=t S+a and t bc−a²=N Q. For any integer linear functional ℓ, let x=ℓ(u), y=ℓ(w), z=ℓ(v), so az=cx−by.

## 2. A second quadratic form, integral by a divisor identity

For each ℓ define the integer polynomial
F(S')=(x S'−a z)(y S'+a z)+a(x+y)² S'.
At S=b+c the relation az=cx−by gives F(S)=(x+y)² Q, also when x+y=0. Since Q|t S+a, substitution in this degree≤2 polynomial gives Q|t² F(−a/t). Expanding the latter and using gcd(Q,a)=1, one gets
Q | xy+t z(y−x)−t²z²−t(x+y)².
The negative of four times this integer is exactly
(2t z+x−y)²+D_t (x+y)².

Define L1=u+w, L2=2t v+u−w, and the quadratic form on linear functionals
  Q_t(ℓ)=[ℓ(L2)²+D_t ℓ(L1)²]/(4Q).
The divisor identity shows Q_t(ℓ)∈Z for every integer ℓ, not merely for selected primitive directions. Its three binary coefficients are therefore integers (evaluate at e1,e2,e1+e2). Also
det(L1,L2)=2t(det(u,v)+det(w,v))+det(u+w,u−w)
          =−2(t S+a)=−2hQ.
Thus Q_t is positive definite, with real Gram determinant D_t h²/4 and discriminant −D_t h². No conductor assumption.

## 3. Exact pencil and relative eigenvalues

Let r(ℓ)=Q_old(J ℓ) be the old form in functional coordinates; its discr is −Δ. Write U=U_ab=h b−N,V=U_ac=h c−N. In coordinates x,y as above,
a² r(ℓ)=V x²+U y²−(N+1)xy.
Using t c²+a c+a²=V Q (and t b²+a b+a²=U Q), direct expansion of Q_t yields
a² Q_t(ℓ)=t(V x²+U y²)−(a h+2t N)xy.
Since m t+h=a k N, the exact pencil is
  Q_t(ℓ)=t r(ℓ)−k N xy
        =N(r(ℓ)−k xy)+a h r(ℓ).
Here r(ℓ)=an old quadratic value, not necessarily the reduced minimum. In particular this identity concerns the signed resonance from the separate [common-triangle note](C3-162-common-triangle-resonance.md).

The old Gram matrix in the (x,y) coordinates is (1/a²)[[V,−(N+1)/2],[−(N+1)/2,U]]. Let B_xy=[[0,1/2],[1/2,0]]. The trace and determinant of S_old,xy^{-1} B_xy are 2(N+1)/Δ and −a²/Δ. Since (N+1)²+a²Δ=4UV, its two eigenvalues are (N+1±2√(UV))/Δ. Hence the relative eigenvalues of Q_t vs r are
  t−k N (N+1±2√(UV))/Δ,
with product D_t h²/Δ, both positive. This identifies the anisotropy without imposing an ideal class model.

## 4. Forced shortest direction when C²≪AM

Let ℓ be an integer vector of minimum positive Q_t-value. It is primitive (otherwise dividing its coordinates strictly decreases the value). By Gauss reduction or the usual two-dimensional lattice bound,
  Q_t(ℓ) ≤ sqrt(D_t h²/3).
Consequently
  |ℓ(L1)| ≪ sqrt(Q h / sqrt(D_t)),
  |ℓ(L2)| ≪ sqrt(Q h sqrt(D_t)).
Now h Q=t S+a≈t S, D_t≈t, and t≈AM by the normal equation a k≈m. Thus
  |ℓ(L1)| ≪ sqrt(C sqrt(t)),
  |ℓ(L2)| ≪ sqrt(C t^(3/2)).
The relation az=cx−by and x+y=ℓ(L1) gives
  x−y=(2a z+(b−c)ℓ(L1))/S,
  ℓ(L2)=2(t+a/S)z+((b−c)/S)ℓ(L1).
As |b−c|<S, we get
  |z|≪sqrt(C) t^(−1/4).
If C²/t is smaller by a fixed positive power of X, this forces z=0 for all sufficiently large occupied boxes. This includes both historical T35 A=T4,C=T5,M=T7 and balanced T21 A=T3,C=T3,M=T4 (in either case the displayed z exponent is −1/4), with margin stable in small neighborhoods.

With z=0 the relation is c x=b y, so coprimality of b,c gives x=b j,y=c j. Because u,v,w generate Z² and ℓ is primitive, gcd(x,y,z)=1, hence j=±1. Thus the shortest primitive functional is exactly ℓ0=(−v2,v1) up to sign, with x=b,y=c,z=0. Direct evaluation gives
  min Q_t=((b−c)²+D_t S²)/(4Q)=(t S²−bc)/Q=h S−1.
This is an exact reduced minimum r_t, not just a test-vector upper bound. In particular Q_t's shortest direction is forced even if the old minimum r is generic high.

For any ℓ with z≠0, the same inequality with Q_t(ℓ) variable yields
  Q_t(ℓ) ≫ t² z²/Q.
The reduced second coefficient of Q_t is ≈t²/Q when C²≪t: its discriminant is D_t h², leading coefficient hS−1≈t S²/Q, and the reduced cross coefficient is ≤the leading coefficient. Thus the two-form geometry is genuinely elongated, not merely an arbitrary representation of the old Q.

## 5. Cross-coefficient relation in the forced cusp basis

Choose a primitive complement ℓ1 to ℓ0 with ℓ1(v)=1, possible since v primitive. Put s1=ℓ1(L1), d0=c−b>0, r_t=h S−1 and W=U_bc. Then x1=(a+b s1)/S, y1=(c s1−a)/S, ℓ1(L2)=2h Q/S−d0 s1/S.

The cross coefficient of Q_t in the basis (ℓ0,ℓ1) is
  B_t=(2 r_t s1−h d0)/S.
The congruences b s1≡−a mod S and h bc≡a mod S imply s1≡h b mod S, so
  B_t≡h(2h b−1) mod 2 r_t.
Shearing ℓ1 by nℓ0 shifts B_t by 2n r_t.

The old form r(ℓ) in the same basis has leading coefficient W. To see its cross coefficient, put e=Jℓ1 and note det(v,e)=−1, u=x1 v−b e, v^T H u=1. Thus v^T H e=(W x1−1)/b, and 2v^T S_old e=2(W x1−1)/b−m. Substituting x1 and W=(mbc+S)/a gives
  B_old=(2W s1+m d0)/S.
Eliminating s1 and using Wh+r_t m=k N S gives the exact relation
  W B_t−r_t B_old=−k N d0.

This provides two linked discriminants, large-congruence cross coefficients, and a common explicit cusp basis. It does not itself force the old class minimum small. In the historical T35 generic comparable b,c sector, the normalized cross-coefficient difference is of scale kN d0/(W r_t)=T^(−5), while an old reduced-basis transformation can have denominators T³ (requiring T^-6 closeness for a full continued-fraction prefix), so naive shared-prefix descent cannot be asserted.

An auxiliary positive form of smaller discriminant follows directly:
  G0=[[h S−1,h(c−b)],[h(c−b),h S−4N+1]],
  det G0=D_t.
Indeed hbc=NS+a. Its difference of diagonals determines h from a,k via N=t−ah, and
  G0+diag(1,D_t)=h [[S,c−b],[c−b,S+4a]].
The gcd of the three entries on the right is h or 2h because gcd(S,c−b) divides2. G0 is a positive form in the fixed-(a,k) field with a large shifted congruence divisor. Counting these additional conditions is a possible new route, but no improved estimate has been proved.

## Scope

The form construction, pencil, discriminant and cross-coefficient identities are universal in the old common lattice. The forced minimum and cusp estimates require the stated strict C²≪AM neighborhood, not all boxes. The second form changes quadratic discriminant and generally has large conductor h; the identities do not supply a small-conductor hypothesis, a canonical descent, or a global C3 bound.
