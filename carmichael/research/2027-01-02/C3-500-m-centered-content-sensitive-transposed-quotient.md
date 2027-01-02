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
