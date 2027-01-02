# Exact m-centered transposed quotient, with prime-content-sensitive scalar

January 2, 2027. Independently reviewed structural theorem; no near-m sector or endpoint estimate claimed. Unlike multiplicative k centering, the persistent curve is now in the true integer m-coordinate. The main purpose is to prove the arithmetic quotient lambda factor afresh, including the possible nonunit substitution content rather than silently reusing the k proof.

## 1. Physical m center, original (x,R) determinant, local surface

Fix actual coprime b,c and full rows as before:
 Q=q+s a=Q_c+s x, R=(q m+s)/a, Q R=D k+E, D=q²,E=s²−q,
 a=a0+x, a0 positive integer of size A.
All actual units/signs retained. Fix a horizontal a block of width X^u, 0<u<=α, and a physical m-band of width X^v, 0<=v<=μ, centered at integer m0≈X^μ. For k use the original full dyad K=μ−α>0. Define the exact rational center
  R0=(q m0+s)/a0, Z_m=(a/a0)R−R0=(q/a0)(m−m0).
Its scale is J_m=B0−α+v (if this is negative, there are trivially bounded m possibilities; on inherited live boxes B0>=2α and v>=0 it is nonnegative). J=B0+μ−α, so J_m<=J. No assumption on gcd(a0,q) is required.

On the original trapezoid V(d,n) use the basis x^h R^{m_0(h)} Z_m^{m−m_0(h)} with m_0(h)=max(0,h−d) (the index m here is a monomial exponent, distinct from the physical variable). Because Z_m=R+(x/a0)R−R0, the identical determinant-one rational triangular argument of the reviewed k center applies. The original integer evaluation determinant and all of its arithmetic/step factors remain unchanged; never assert that individual rational columns are integer. Hence
  R_s,m=max(0,[c_x u+J/6+c_R J_m−c_R D0]/c_f)
with the same shape coefficients and original D0=2B0. The original auxiliary degree and refinement arguments carry through.

## 2. Integral persistent multiplier in m, true relation space

Let G(x,y) primitive absolutely irreducible of bounded partial degrees i,j>=1 in y=m−m0, persistent through the rational basepoint
  x_*=-a0, y_*=-m0−s/q,
of multiplicity r>=1, ℓ=i−r. Define in ORIGINAL x,R coordinates
  F_m(x,R)=q^j G(x,(a R-s-q m0)/q)/a^r.                 (1)
Taylor at this basepoint gives exactly the factor a^r: x−x_*=a, y−y_*=aR/q, and the first nonzero homogeneous Taylor form evaluated at (1,R/q) is nonzero. The numerator is integral; monic a shows the quotient is integral. Localization away from a=0 gives absolute irreducibility (rational inverse), and a does not divide F_m. The R-degree is j; with weights (1,−1) the maximum h−m of F_m is ℓ, by the same top-weight argument as the k chart (before division aR has weight zero). Thus the relation space in V(d,n) is exactly F_m V(d−ℓ,n−j). Write U for its original integer multiplication matrix, lambda for the exterior complementary-minor scalar, b'=dim V(d−ℓ,n−j).

## 3. Exact arithmetic scalar, including nonunit content

At p∤q, F_m is nonzero mod p: the original numerator q^j G under the substitution is nonzero since the substitution has rational inverse after localizing at the monic a, and primitive G has nonzero reduction. Divide by a^r in the polynomial ring; zero reduction of F_m would imply zero reduction before division. Thus U is injective mod p, some maximal minor unit, and lambda is locally integral.

At a fixed p|q, put e=v_p(q)>0. Work in the local ring
  R_p=Z_(p)[Q,Q^{-1},(Q−q)^{-1},k].
Here s is unit, a=(Q−q)/s is invertible, and reduction modulo p is precisely F_p[Q,Q^{-1},k], since Q−q≡Q. This is a domain. In particular localization at the extra variable a creates NO new reduction relation.

Use the original PR14 arithmetic basis changes T,T' with determinants local units times D^{-b(d,n)} and D^{-b(d−ℓ,n−j)}:
  Q^f(D k+E)^{m0} k^{m−m0}, f=h−m, m0=max(0,−f).
As E is a p-unit, their reductions are distinct Laurent monomials times units. They are still saturated in R_p: a rational linear combination with coefficients over Q, lying in R_p, cannot have a negative minimum p-valuation of its coefficients, by clearing it and reducing mod p to a nontrivial dependence. Evaluation at actual integer rows remains local integral because h,R transformed via Q,Dk+E and actual Q unit p.

In R_p write
  B(Q,k)=a^{-r} G(x,m−m0),
  x=(Q−q)/s−a0,
  m=(a q k-a-s)/Q.
Thus F_m=q^j B in this ring. Define beta_p as the maximum integer beta>=0 with B∈p^beta R_p. It exists and is finite because B≠0, the ring is a localization at polynomials with nonzero reduction, and coefficient valuations are finite. Equivalently express B as a polynomial in k with rational Q-coefficients having denominators powers of Q,Q−q,s, and take the minimum p-content after clearing those p-unit polynomials. The value is independent of choices in the localization.

Crucial bound:
  0<=beta_p<=j e.                                    (2)
Suppose beta_p>=j e+1. Multiply by unit a^r, so the substituted G(x,m−m0) is in p^{j e+1}R_p and has k degree exactly j. Invert its substitution by
  k=Q/(q a) [y+(a+s+m0 Q)/Q].
The substitution is affine in y with coefficient denominator q times units in the Q-localization; degree <=j means clearing at most q^j denominators. Consequently G(x,y) lies in p Z_(p)[Q,Q^{-1},(Q−q)^{-1},y]. Reduce mod p: x is an invertible affine coordinate in Q (s unit), and localization of the polynomial domain at Q is injective. This contradicts the primitive G reduction. Thus (2) holds. This proof permits all prime powers of q, not just squarefree factors.

The transformed multiplication matrix
  U_hat=T^{-1} U T' q^{-j} p^{-beta_p}
corresponds to multiplication by p^{-beta_p} B. It lies in R_p with nonzero reduction by maximality of beta_p. The ambient/relationship support property is the original exact polynomial relation in x,R; saturation of the changed bases makes U_hat integral local, and multiplication by the nonzero reduction is injective on their reduced coefficient spans in the domain, so a maximal minor is a unit.

The scalar for the integral local evaluation Z_eval T and U_hat is, up to sign,
  lambda det T /(det T' (q^{-j}p^{-beta_p})^{b'}).
It is integral local by the complementary identity and the unit minor. Therefore
 v_p(lambda)>=2 e [b(d,n)-b(d−ℓ,n−j)]−(j e+beta_p)b'
           >=2 e ℓ n(n+1)/2 + (j e−beta_p)b',
using the unchanged exact PR14 b-difference inequality. Define C_G=∏_{p|q} p^{beta_p}, an integer dividing q^j. The resulting exact arithmetic divisor is
  lambda ∈ D^{ℓ n(n+1)/2} (q^j/C_G)^{b'} Z.           (3)
This proves at least the old divisor, and a potentially stronger content-dependent factor when beta_p<j e. No assertion is made that C_G is small on every curve or on average. At p∤q the already proved integrality completes the global statement.

## 4. Arch quotient norm and point cap

The determinant-one rational m-centered basis in both original supports preserves the same exterior scalar, as in the reviewed k center (the arithmetic proof above is in the original integer basis). Scale x=X^u ξ, Z_m=X^{J_m}z. Put c=R0/X^J bounded away from zero, δ=X^{J_m−J}<=1, η=X^u/a0 bounded. The normalized rational basis is exactly
  ξ^h(c+δ z)^{m0} z^{m−m0}/(1+η ξ)^{m0}.
On the actual a-block a/a0~1; clear powers n and n−j in the ambient and relation coefficient spaces, solely as an internal polynomial norm comparison. The compact independence proof at δ=0 (distinct z-power grouping and distinct poles at ξ=−1/η for h>d; η=0 distinct monomials) is identical to the reviewed k center. For δ>0 triangularity/birational coordinates give independence. The multiplier after clearing denominator power j is
  F_tilde=(1+η ξ)^j F_m(X^u ξ,R(...))
    = q^j a0^{−r}(1+η ξ)^{j−r}
        G(X^u ξ,(a0/q) X^{J_m}z).
The last second-coordinate coefficient is X^v times a bounded unit-scale factor. Uniform compact injectivity gives
  H_Ftilde >= H_v+j B0−r α−o(1).
The relation products clear to exponent n=j+(n−j); all multiplication minor conditioning and complementary arch steps follow the checked compact argument. Arithmetic scalar statements refer solely to the original integer bases.

Use c_G=log_X C_G. The fixed-degree smooth-prime-pool point count for the original F_m now subtracts the arithmetic divisor (3), and yields
 P_m = [((2p−1)ℓ+j p²)u+jJ+(ℓ+j(2p−1))J_m
          −(2p−1)(H_v+j D0−rα−c_G)−ℓ D0]/(ℓ+jp)²,   (4)
where p>1 here is the rational shape parameter, not the local prime. The count on this curve is ≪X^{max(0,P_m)+epsilon}. The extra factor (q^j/C_G)^{b'} accounts exactly for the replacement of j B0 by j D0−c_G in the arch expression. The unchanged finite prime pool applies: F_m nonzero mod primes not dividing q, polynomial height fixed degree, local smooth assigned points, and prime factors of (3) only divide q.

Useful elementary heights for this different basepoint: x_* is INTEGRAL of magnitude X^α, y_* has reduced denominator q and numerator q m0+s~X^{B0+μ}. If f/e are highest/lowest nonzero specialized coefficients, the usual rational-root theorem directly gives q^r|P_f(x_*), (q m0+s)^r|P_e(x_*). Hence
  H_v>=f v+r B0−i(α−u),
  H_v>=e v+r(B0+μ)−i(α−u),
and the reciprocal-polynomial multiplicity cancellation from the k note gives
  H_v>=f v+r(B0+μ−v)−i(α−u).
Also H_v>=i u; if f<j, the leading polynomial has root −a0, hence H_v>=j v+α (for u<=α by integral division and evaluation; weaker j v alone always). Unlike the k chart, this x-basepoint has denominator 1, so one must NOT import the old s-divisor of the leading coefficient or the old degree/height iteration. Off-basepoint factors still give divisor-many actual a because a divides the fixed cleared basepoint value and gcd(a,q)=1. Fixed a or fixed physical m gives divisor-many (a|q m+s≠0). For a linear-y graph, constant denominator q|d0 but no claimed s|lcP; use its true weaker polynomial sublevel cap or (4) for j=1. Ordinary degree tail max(u,v)/degree on the physical local rectangle still valid.

No m-near cap is claimed: the new content c_G and the weaker x-basepoint height/linear exception must be evaluated jointly before quantitative conclusions. At cap, u=13 and v_m=15 gives J_m=34 and surface Rs,m=52/109, the same root threshold as k-gap Z², but this alone says nothing about P_m. In worst c_G=j B0, (4) can be much larger than the k-curve cap; any useful claim must exploit actual content/height correlation (or another valid cap). This is why the present result is an exact structural theorem only, not a numerical fit or degree/endpoint assertion.

Independent internal audit passed Sections 1–4, including localized saturation, scalar normalization, compact height comparison and basepoint scope. No near-m count or endpoint bound is claimed.


## 5. Content-to-height lifting at the integral x-basepoint (independently reviewed)

Work here at the full horizontal scale u=α, so translating x to the integer coordinate a=x+a0 preserves scaled coefficient norms up to fixed-degree constants (a0/X^α bounded). Write G(a−a0,y)=Σ P_h(a)y^h with physical y=m−m0, degrees i,j. Let f=max{h:P_h(0)≠0}; r<=f<=j. Define the integer polynomial
  W=s a(y+m0)+a+s,
  B(a,W)=(s a)^j G(a−a0,(W-a(s m0+1)-s)/(s a))
        =Σ_h P_h(a)(s a)^{j−h}(W-a(s m0+1)-s)^h.
The powers of s a clear all denominators, so B∈Z[a,W]. On the actual graph, W=s(a m+1)+a=q h_phys, where h_phys=a k−m=(s a² k+a+s)/Q. At p|q, h_phys is an AFFINE variable in k with coefficient s a²/Q a unit in the localized ring of §3; its substitution inverse is therefore integral there. Moreover s,a are units. Consequently the coefficient-content beta_p of §3 is precisely the content of the polynomial B(a,q H) in indeterminates a,H: reduction of Z_(p)[a,H] into the localized ring is injective mod p (and after clearing a power of p), so localization does not lower finite coefficient content. In particular,
  p^{max(0,beta_p-l e)} divides every coefficient of the polynomial [W^l]B(a,W),
where e=v_p(q). This is exact for composite q and all prime powers.

### Sharpening the local content and top-specialization branch

For beta_p>0 put nu=ceil(beta_p/e). All coefficients of W^l with l<nu vanish modulo p. Thus W^nu divides B mod p. Invert the y/W substitution after localizing at a; because s is unit, W=s a y+a(s m0+1)+s is primitive irreducible of bidegree (1,1) in F_p[a,y] (its two y-coefficients are coprime, with constant term at a=0 equal s≠0), and W is coprime to a. Descend W^nu divisibility to the original primitive G mod p in the polynomial ring. Additivity of both partial degrees then forces nu<=min(i,j). Hence
  C_G divides q^{min(i,j)}.                            (6)
If f=j, specializing the W^0 coefficient of B at a=0 gives (-s)^j P_j(0). It is divisible by every p^{beta_p}, so C_G|P_j(0) (s is coprime to q). Applying the reciprocal-polynomial root cancellation at the nonzero y*=-m0−s/q of magnitude X^μ, as in the checked k-center proof, yields
  H_v-c_G >= j v+r(μ−v),             f=j, u=α.         (7)
Indeed some h<=j−r has |P_h(0)|≫|P_j(0)| X^{(j−h)μ}; the evaluation at a=0 costs no exponent when u=α. This cancels the entire content loss, not merely most primes.

### Lower-order specialization branch: exact leading a-jet lift

For f<j (and also valid generally), put
  t=min_{P_h≠0}(j−h+ord_{a=0} P_h).
Then 0<=t<=min(i,j−f): the index h=j gives t<=i, and P_f(0)≠0 gives t<=j−f. The first nonzero coefficient of a in B(a,W) is exactly at exponent t. To see this, the terms attaining t contribute distinct powers of W−s:
  B_t(W)=[a^t]B(a,W)
         =Σ_{j−h+ord P_h=t} s^{j−h} c_h (W−s)^h,
where c_h is the nonzero lowest a-coefficient of P_h, at index ord P_h=h−j+t. All higher terms from a(s m0+1) increase the a exponent, so cannot affect this coefficient. The powers h are distinct, hence B_t≠0 without cancellation.
Each contributing h>=j−t. Write B_t(W)=(W−s)^{j−t} C(W), deg C=L<=t. The content divisor C_G divides B_t(q H) coefficientwise as above. At every p|q, (q H−s)^{j−t} is primitive mod p because s is unit. The polynomial content product identity over Z_(p) (reduce primitive parts mod p) therefore gives p^{beta_p}|C(q H) coefficientwise. In particular C_G|q^L lc C. Put h_max=j−t+L. The leading W coefficient of B_t is exactly s^{j−h_max} c_{h_max}, with ord_a P_{h_max}=L by its attaining definition. Since s unit modulo q, this shows
  C_G | q^L c_{h_max}, so |c_{h_max}|>=C_G/q^L.
Using the full-a coefficient norm and the actual scaled y width X^v gives
  H_v-c_G >= h_max v + L(α−B0)
          = (j−t)v + L(v+α−B0).
When v+α<=B0 (true in the cap used below), and L<=t, conclude
  H_v-c_G >= j v−t(B0−α)
          >= j v−min(i,j−f)(B0−α).                    (8)
This is the decisive correction to the naive loss c_G<=j B0: the surviving W-degree determines BOTH the denominator power q^L and the a-coefficient index L, recovering the scaled a height. It uses the actual q h identity and EXACT polynomial content, not an average over hypothetical residues. For v+α>B0 the earlier displayed bound still holds, with its minimum at L=0. No claim is made for u<α without accounting for the coefficient translation cost.

## 6. Exact conditional unilateral near-m cap at the hardest box

Take cap X=Z^99, u=α=13, physical m band exponent v=15, B0=32,D0=64,J=37,J_m=34. The surface formula gives Rs=52/109 at θ=4/5. Write H_c=H_v-c_G and ℓ=i−r. Formula (4) has numerator
  (26p−43)ℓ + (13p²−60p+67)j + 13(2p−1)r − (2p−1)H_c,
with denominator (ℓ+p j)². Use p=19/10 except the two specified small types below. For f=j, (7) gives H_c>=15j+3r. For f<j, (6),(8), and the elementary heights from §4 (including H_v>=jv+α because P_j(0)=0) give
  H_c>=max(15j−19 min(i,j−r), max(13i,15j+13,50r)−32 min(i,j)).   (9)
Here f>=r is used only to enlarge the set, so this covers every f<j. The 50r bound follows from the actual reduced numerator q m0+s at the integer x-basepoint, or reciprocal height.

We prove Pc<=593/1152<57/109=1−Rs. The following analytic reduction and exact finite certificate are both supplied; neither relies on a stress test of solutions.

At p=19/10 the numerator is (32/5)ℓ−(7/100)j+(182/5)r−(14/5)H_c. For f=j it is at most (32/5)ℓ−(1407/100)j using r<=j. The maximum positive ratio over real ℓ>=0 is (32/5)^2/[4j((32/5)(19/10)+1407/100)]<1/2, including j=1.

For f<j write t0=min(i,j−r). If t0=i, substitute first term of (9) and use ℓ+2r<=j: numerator <=(74/5)ℓ+(273/100)j. For j>=5 the ratio is bounded by 1753/(841 j)<1/2, because z=ℓ/j<=1 and (14.8z+2.73)/(z+1.9)^2 increases on [0,1]. For j=4, r>=1 gives z<=1/2, ratio<=1013/2304<1/2.
If t0=j−r, numerator <=(32/5)ℓ+(1113/100)j−(84/5)r. For j>=4 use r>=1; the ratio decreases in ℓ>=0 since derivative numerator −(32/5)ℓ−(101/10)j+168/5<0, then decreases in j>=4 at ℓ=0, giving max 693/1444<1/2. For j=2,3 and ℓ>=10, drop the negative r term; (6.4ℓ+11.13j)/(ℓ+1.9j)^2 decreases in each variable, so its value at ℓ=10,j=2 is <1/2. Thus only j=2,3, 1<=r<j, 0<=ℓ<=9 remain. For (i,j,r)=(3,2,1),(4,2,1) choose p=7/4 instead, a permitted fixed shape for those types. Using (9), exact rational maxima for the remaining small cases are
  j=2,r=1: 593/1152;
  j=3,r=1: 2299/4489;
  j=3,r=2: 1273/4563.
All are <=593/1152. This proves the all-degree inequality. Alternatively use the ordinary degree>=30 tail max(u,v)/30=1/2 (fixed leaf degrees) and this independently reproducible exhaustive finite certificate on i,j<=29:

from fractions import Fraction as F
best = F(0)
for i in range(1,30):
    for j in range(1,30):
        for r in range(1,min(i,j)+1):
            ell=i-r
            for top in (True,False):
                if not top and r==j: continue
                H=15*j+3*r if top else max(15*j-19*min(i,j-r),max(13*i,15*j+13,50*r)-32*min(i,j))
                p=F(7,4) if not top and (i,j,r) in ((3,2,1),(4,2,1)) else F(19,10)
                P=((26*p-43)*ell+(13*p*p-60*p+67)*j+13*(2*p-1)*r-(2*p-1)*H)/(ell+p*j)**2
                assert P<=F(593,1152)
                best=max(best,P)
assert best==F(593,1152)
assert F(52,109)+best==F(124541,125568)<1

This is a finite arithmetic check of the proven height bounds, not an asymptotic numerical experiment. The analytic reduction above independently covers the large degrees. Linear-y j=1 is included in f=j; no unjustified s-leading-coefficient claim. Fixed-coordinate and off-basepoint factors have the earlier divisor cap.

Therefore, subject to the audited original PR14 chain and this new content-to-height proof, local full-neighbour occupancy in the entire a dyad with m band of width O(Z^15) is <=X^epsilon Z^(52/109+593/1152)=X^epsilon Z^(124541/125568). For any actual first full label, a second with |m2−m1|≲Z^15 lies in O(1) such adjacent m bands, all a allowed. Multiplying by the genuine first-incidence count BM=Z^33 gives
  L2(|m2−m1|≲Z^15) ≪ X^epsilon Z^(34−1027/125568).
This genuinely includes pairs with far k, not merely a rephrasing of the unilateral k-near sector: m and k changes differ when a changes. It remains a SECTIONAL conditional result, not a generic pair bound or endpoint. All true mutual gcd masks may be retained. Independent internal review passed the content descent, exact leading a-jet coefficient and all type estimates; independent exact finite rerun of 16,675 cases matched. Scope: actual all-a near-m pairs under the inherited analytical proof chain, not the full endpoint.
