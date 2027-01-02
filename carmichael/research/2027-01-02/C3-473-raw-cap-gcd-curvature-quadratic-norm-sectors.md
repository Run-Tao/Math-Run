# Raw cap near-fraction spacing: exact short denominator and short a-gap sectors

2 Jan 2027. Independent elementary partial contraction of the raw positive close-pair count at C3-448 cap. No global raw spacing theorem. It uses the actual numerator shape a²k+1−ah, not arbitrary rational labels; no (b,c) factor shape needed in these sectors.

Let X=Z^99 and raw scales A=Z13,K=Z5,H=Z16,T=Z12, all dyadic up to fixed constants, B=Z15, δ=T/H²=Z^-20. Labels (a,k,h) with a~A,k~K,h~H,
 n=a²k+1−ah ~BH, gcd(n,h)=1, x=n/h~B.
There are at most N=AKH=Z34 labels. A near pair has integer determinant r=n1 h2−n2 h1, |r|≪T. The target leading raw near-pair count is Z34+ε (expected off-diagonal diffuse Z33). We count subsets below, not all pairs.

## 1. Denominator-gap divisor lemma

If r=0, primitive positive denominator fractions imply h1=h2,n1=n2. For fixed first label a2 divides the nonzero positive n2−1=a2(a2 k2−h2) and then k2 fixed; divisor-many. This gives ≪N X^ε such pairs even if multiple labels share a fraction.

Now let l=h2−h1 nonzero, |l|≤G. Mod h1,
 r≡l n1≡l(a1² k1+1) mod h1.
The integer l(a1² k1+1)−r is nonzero since A²K≫T. Fix a1,k1,l,r: at most AK G T choices. The divisor bound gives X^ε possible h1; then h2=h1+l, n1 fixed,n2=(n1 h2−r)/h1 fixed. Again a2|n2−1 and k2=(n2+a2h2−1)/a2² fixed. Count ≪X^ε AK G T, hitting N exactly when G≤H/T=Z4. No need to enumerate h’s or a2 independently.

General rational gap: choose positive coprime p,q≤D0 with p~q, and define l=q h2−p h1. If 0<|l|≤G, then
 q r≡l n1≡l(a1² k1+1) mod h1.
For qT≪A²K, l(a1² k1+1)−q r nonzero. Counting p,q as O(D0²) and as above yields ≪X^ε AK D0² G T. Thus target whenever D0²G≤H/T. If l=0 and qT≪H, then h1|q r forces r=0; primitive duplicates already counted. Generic Dirichlet ratio approximation does not ensure this small D0²G condition. These are structured near-denominator-slope sectors only.

## 2. Distinct a, short a-gap via curvature plus rational secant denominator

Put d=a1−a2 nonzero, |d|~D_a with D_a≤Z4 (dyadic). Fix a1,a2,k1,k2 and set U_i=a_i² k_i+1~A² K. The near determinant is exactly
 r=U1 h2−U2 h1−d h1 h2.
Since |d|H≪A²K, h2 lies within
 ε0 ≪ T/(A²K)
of the smooth positive graph
 f(y)=U2 y/(U1−d y), h1~H.
For all relevant y, f''(y)=2 U1 U2 d/(U1−d y)^3 has fixed sign and absolute magnitude κ~|d|/(A²K). All h_i integer.

Partition h1 range into intervals of length L0=c (A²K/|d|)^(1/3), with a sufficiently small fixed c. Three points (h1,h2) in one interval have integer area determinant bounded by C(κ L0³+ε0 L0), by Taylor's theorem after subtracting the affine approximation to f at the first point. The first term is made <1/2 by c; the second is o(1) uniformly, since T/(A²K)^(2/3)≪1 at this cap. Therefore any three in an interval are collinear. Two different h1 values give distinct points, and there is at most one h2 for each because ε0≪1.

For any two such integer near-graph points, the secant slope is f'(ξ)+O(ε0) by mean value (h1 gap ≥1). Crucially it is NOT k2/k1. Indeed
 f'(y)=(U2/U1)(1−dy/U1)^(−2)
 = (k2/k1)(a2/a1)²(1+O((A²K)^−1))(1+O(|d|H/(A²K))).
The dominant difference from k2/k1 has size ~|d|/A and sign −sgn d: a2=a1−d, a_i~A, d≪A; the other errors are smaller since H/(A²K)=1/B≪1/A and |d|≥1. The approximation ε0≪|d|/A as well. Thus the reduced rational secant slope p/q satisfies
 0<|p/q−k2/k1|≪|d|/A,  hence q≳ A/(|d|K).
Every h1 gap between points on a common such rational line is a positive multiple of q.

For three collinear near-graph points with ordered first coordinates y1<y2<y3, convexity (or concavity) and the lower bound |f''|≫κ give
 | f(y2)−[(y3−y2) f(y1)+(y2−y1) f(y3)]/(y3−y1) |
 ≥ c κ (y2−y1)(y3−y2).
One can prove this by subtracting a quadratic of curvature cκ and using convexity. The left side is O(ε0) because the nearby integer points are collinear. Therefore the product of adjacent gaps ≪ ε0/κ ≪T/|d|. For L_count collinear points, choose first, middle, last; each adjacent gap is ≥q times the number of intervening consecutive integers on that line. Hence L_count≪1+sqrt(T/|d|)/q ≪1+K sqrt(T |d|)/A.
At this cap the latter is O(1) for |d|≤A²/(K²T)=Z4. Thus per fixed a_i,k_i the count is
 ≪ (1+H(|d|/(A²K))^(1/3)) (1+K sqrt(T|d|)/A).
In our selected dyads the second factor O(1). Sum a1 choices A, d choices O(D_a), k_i choices K²:
 ≪ A D_a K² (1+H(D_a/(A²K))^(1/3)).
Writing D_a=Z^g, 0≤g≤4, the main exponent is
 13+g+10+16+(g−31)/3=(86+4g)/3≤34,
while the first term exponent 23+g≤27. O(log Z) gap dyads absorbed. This gives target for all distinct-a near pairs with |a1−a2|≤Z4. It is genuinely a spacing argument (strict curvature + integer triangle determinant + rational secant denominator) independent of smoothness of arithmetic phases.

For larger d the same elementary argument gives a local formula with factor 1+sqrt(T/d)/max(1,A/(dK)), but the resulting aggregate exponent is too large. It does not establish generic raw near spacing or C3 endpoint. For completeness the same-a OFF-diagonal pairs have a direct count: the determinant identity r=a²(k1h2−k2h1)+(h2−h1) and T,H≪A² force equal k/h. Write (k_i,h_i)=(j_i e,j_i d0), gcd(e,d0)=1. Then d0≍(H/K)e, j_i≍K/e, and |j1−j2|d0≤T; a nonzero difference requires e≪KT/H. For given e there are O((H/K)e) choices of d0, with O((K/e)(KT/(He))) ordered off-diagonal multiples per d0. Summing e gives O(KT log X) per a, hence X^ε A K T=Z30+ε, below target. The exact duplicates/diagonal were counted in §1. This extends Geometry's rich-vertex deletion to the raw same-a pair count.

## 3. Actual shared-(b,c) extra relation (not used above)

For an actual normalized label h=ak−m, the full equation gives
 h bc=n(b+c)+a.
Thus two actual labels sharing b,c satisfy r(b+c)=a2 h1−a1 h2 exactly. This can only shrink the raw near pair set. Neither of the proved local subsets relies on discarding this condition and then inferring a generic full count; they are valid positive upper bounds for partial subsets. The unresolved sector has both a-gap and denominator-gap outside the ranges above, where a genuinely averaged arithmetic/spacing lemma is needed.


## 4. High common denominator gcd, with k-divisor transfer

Assume a1≠a2 and r≠0 (other cases already treated), g=gcd(h1,h2)~G, so g≤|r|≪T≪A. Write h_i=g u_i with (u1,u2)=1, u_i~H/G, r=g t with nonzero |t|≪T/G. Let A1=a1² k1+1 as before. The exact reduced determinant is
 t=n1 u2−n2 u1 = A1 u2−a1 g u1 u2−n2 u1.
Thus u1|u2 A1−t, a nonzero polynomial-height integer. Fix a1,k1,u2,t, choose u1 by a divisor bound, and set integer
 C0=(u2 A1−t)/u1−1.
Then n2=(u2 A1−t)/u1−a1 g u2, and its raw numerator condition is precisely
 a2² k2−C0=(a2−a1)g u2.                                (A)
Now fix k2~K, write d=a2−a1≠0. Mod d, (A) gives d|a1² k2−C0. If the divided integer is nonzero, there are divisor-many possible signed d (hence a2) and g is fixed from (A).

The zero divided integer is IMPOSSIBLE here. If C0=a1² k2, then
 t=a1²(u2 k1−u1 k2)+(u2−u1).
Since |t|+|u2−u1|≪(T+H)/G≪A², this forces u2 k1=u1 k2. By coprimality of u1,u2, k_i=ℓ u_i with positive integer ℓ. Equation (A) and d≠0 give
 g=(a1+a2)ℓ ≥A,
contrary to g≤|r|≪T≪A. This checks the essential zero-integer exclusion, so no indeterminate divisor step.

The total for this common denominator gcd dyad is therefore
 ≪_ε X^ε AK (H/G)(T/G) K = X^ε N KT/G².
In particular the entire high-gcd sector G≥(KT)^(1/2)=Z^{17/2} has target Z34 up to X^ε (sum dyads). This is a stronger arithmetic deletion than merely g≤T or counting g directly, and does not require |a1−a2| or |h1−h2| small. It is still only a sector: for g small the bound N KT/G² is too large. The raw near determinant condition and exact numerator shapes are the only inputs; actual (b,c) integrality not used.


## 5. High common a-gcd, completing a different hyperbola

Assume a1≠a2 and write a_i=g u_i with (u1,u2)=1, g~G, u_i~A/G, d_u=u1−u2≠0. For the same raw determinant r,
 r=h2−h1+g²(u1²k1h2−u2²k2h1)−g d_u h1h2.
Hence
 t=(h2−h1−r)/g=d_u h1h2−g(u1²k1h2−u2²k2h1)
is an integer with |t|≪H/G because T≪H. Instead of enumerating r separately, complete the hyperbola
 (g u1² k1−d_u h1)(g u2² k2+d_u h2)
      =g²u1²u2²k1k2−d_u t.                              (B)
Both left factors are positive ~A²K/G, since |d_u h_i|≪AH/G is smaller by H/(AK)=Z^-2. Thus the polynomial-height right side is nonzero; also d_u≠0, so each factor pair determines h_i uniquely. Given g,u1,u2,k1,k2,t the divisor bound suffices.

Count those fixed variables by
 G (A/G)² K² (H/G) = A²K²H/G² = N AK/G² .
Therefore the high common a-gcd sector G≥(AK)^(1/2)=Z9 reaches target Z34+ε. Sum dyads. This is distinct from the high h-gcd lemma in §4; either high gcd suffices. No implication for small common gcds, and no actual b,c condition was required.


## 6. Individual numerator-term gcds and central-fraction resonance

This uses individual g_i=gcd(a_i²k_i,h_i), NOT the common denominator gcd. Write the reduced central fraction
 x_i^0=a_i² k_i/h_i−a_i=p_i/q_i>0,   h_i=g_i q_i,
so x_i=x_i^0+1/(q_i g_i). Fix g_i~G_i dyads. For the near raw pair,
 |x1^0−x2^0| ≤ δ+|1/h1−1/h2| ≪1/H.
Thus the integer central determinant w=p1 q2−p2 q1 has size O(H/(G1 G2)). Given first label, for each w, q2 belongs to a single residue class mod q1 (gcd(p1,q1)=1), and q2~H/G2. Hence at most
 O((1+H/(G1 G2))(1+G1/G2))
possible central fractions x2^0=p2/q2; once q2 is chosen p2 follows. This includes w=0.

The number of raw first labels in G1 dyad is ≪X^ε N/G1: fix a1,k1, divisor-many g1|a1² k1 of size G1, then O(H/G1) h1 multiples. To bound second labels per central fraction p/q, first fix k2. From
 g2(p+a2 q)=a2² k2, gcd(p,q)=1,
p+a2 q divides p² k2 by reducing q a2≡−p (multiply by q²). Since p/q~B>0, nonzero polynomial height p² k2, divisor-many a2 and h2 determined. This gives O(K X^ε) labels for each p/q.

A stronger alternative in some ranges: write d2=gcd(a2,p), a2=d2 u2, p=d2 v2. Then gcd(u2,v2)=1 and
 g2(v2+u2 q)=d2 u2² k2, hence v2+u2 q|d2 k2.
As p/q~B and q~H/G2, this implies d2²≫Bq/K≈A²/G2. Choosing divisor d2 of p, there are therefore at most O(√G2) u2 (times X^ε), i.e. at most that many a2. Furthermore x2=x2^0+1/(q g2) must lie in the δ-neighborhood of the first raw x. For g2~G2, derivative magnitude of 1/(q g2) is ≍1/(H G2), so the allowed g2 interval length is O(δ H G2)=O(TG2/H). Thus at most O(1+TG2/H) integer g2 for each a2, then k2 determined. Combining,
 # second labels per central fraction ≤X^ε min{K, √G2(1+T G2/H)}.

Relabel the first as the member with larger gcd (so G1≥G2), allowing factor two if needed. The factor 1+G1/G2 then cancels the larger first denominator count, giving the symmetrical bound with Gmin=min(G1,G2):
 E_{G1,G2} ≪_ε X^ε (N/Gmin)(1+H/(G1G2)) min{K, √Gmin(1+TGmin/H)}.    (C)
It reaches the cap target for example whenever both G_i≥Z7; if Gmin≥Z5 and Gmin²·Gmax≥Z21 it also suffices (min K bound). Other asymmetric sectors follow directly; no claim for both small.

In particular the entire exact central equality sector w=0 is target-bounded. Indeed with same reduced q, h-gap=|r|≤T, so if h1≠h2 then G1≈G2≈G≥H/T (else q>T precludes a nonzero multiple gap). In w=0 one counts only ONE central fraction per first label and retains the preceding partner bound; hence
 E_G(w=0)≪X^ε (N/G) min{K,√G(1+TG/H)}.
If G≥K use the first term; if H/T≤G≤K the second is ≤N(1+T√K/H)=O(N) here. Exact duplicate h1=h2 already counted. This also covers the combined-gcd resonance gcd(a1,a2)·gcd(h1,h2)≫H: after dividing the determinant by gcd(h1,h2), the difference between reduced h gap and reduced determinant is divisible by gcd(a1,a2), and has magnitude O(H/gcd(h1,h2)); the strict size condition forces r=h2−h1, exactly central equality. These positive lemmas are still structured sectors, not the generic raw pair energy.


## 7. Mixed individual-gcd / common k-gcd curvature sectors

The short-a-gap argument extends without changing its analytic structure. Fix a_i,k_i, a-gap |d|~D_a>0, individual denominator gcd g_i=gcd(a_i²k_i,h_i)~G_i (divisors of fixed a_i²k_i, so X^ε choices), and common gcd(k1,k2)~G_k. Points (h1,h2) lie in the rectangular lattice g1 Z×g2 Z. The integer triangle determinant in §2 is therefore a multiple of g1 g2, not just an integer. Choose interval size
 L0=c (A²K G1 G2 / D_a)^(1/3)
(or the entire H interval if shorter). The same Taylor area upper κ L0³+ε0 L0 is less than g1 g2 for small c: ε0 L0/(G1G2)≪ T/(A²K)^(2/3)·(G1G2)^(-2/3) D_a^(-1/3)=o(1). Thus all near points in each interval collinear. The secant slope still differs from k2/k1 by nonzero size ~D_a/A, since for dyadic a_i∼A, the ratio (a2/a1)²−1 has that size even for D_a comparable to A; the correction D_a/B is smaller. Now the reduced denominator of k2/k1 is O(K/G_k), so any reduced rational secant slope has denominator q≳A G_k/(D_a K). Every h1 gap on this line is also a multiple of g1, and at least c g2 because the slope is bounded above and below by positive constants. Hence each gap is
 ≳ max{G1,G2,A G_k/(D_a K)}.
The chord convexity argument of §2 bounds the collinear count per interval by
 O(1+ sqrt(T/D_a)/max{G1,G2,A G_k/(D_a K)}).
No additional solution can have the same h1 since ε0≪1.

Count a1,d by A D_a, k pairs with gcd dyad G_k by O(K²/G_k), individual g_i choices by divisors of a_i²k_i. The resulting mixed-sector bound is
 X^ε A D_a K²/G_k · [1+H(D_a/(A²K G1G2))^(1/3)]
 · [1+sqrt(T/D_a)/max{G1,G2,A G_k/(D_a K)}].             (D)
It covers mixed structured ranges beyond the separate bounds; for example D_a≤Z6 with G1,G2≥Z4 (even if the two individual gcds have no large common factor), or D_a≤Z7 with G_k≥Z4. With all gcds small and D_a~A, it does not achieve the raw target. Formula (D) uses actual lattice divisibility of the triangle determinant, not an assumed cancellation. No blanket near-pair assertion.


## 8. Short product-gap sector via binary quadratic norm

Let t_i=k_i h_i~K H, w_i=2 k_i a_i−h_i>0 (since a_i k_i~A K≫H). Raw formula gives
 4 t_i x_i=w_i²−h_i²+4 k_i.
Multiplying the near determinant by 4 k1 k2 yields exact
 t2 w1²−t1 w2²=J0,
 J0=t2 h1²−t1 h2²−4(t2 k1−t1 k2)+4r k1 k2.
Fix t_i, choose divisor-many (k_i,h_i), then fix integer r=O(T). For J0≠0, multiply by t2:
 (t2 w1)²−(t1 t2)w2²=t2 J0.
This binary norm equation has X^ε solutions in polynomial height, uniformly in all displayed coefficients. If t1 t2 is a square, factor a difference of squares. Otherwise write t1 t2=d0 s0², d0 squarefree ≥2, and embed (t2w1)+s0w2 sqrt(d0) in the integers of the real quadratic field Q(sqrt(d0)). Its principal ideal divides the ideal generated by the nonzero integer t2J0; the number of ideal divisors is at most τ(|t2J0|)^4 (each rational prime has at most two ideal divisors with exponents at most twice its rational exponent). This is X^ε. For any fixed principal ideal, two generators differ by a unit. Their absolute real embedding values are between polynomial lower and upper bounds (upper by coordinates, lower by nonzero norm and bounded conjugate). Any real quadratic unit of absolute value >1 has absolute value≥(1+sqrt5)/2 by its integer trace and norm ±1. Hence only O(log X) possible generators in the bounded magnitude range up to signs, uniform in d0. The norm equation count follows, with no fixed Pell discriminant assumption. Each w_i determines a_i uniquely.

If J0=0, then
 h1 h2(k2 h1−k1 h2)=4k1 k2(h2−h1−r).
The right side is O(K² H)≪H², so k2 h1=k1 h2 and r=h2−h1. The weighted square equation then gives w1/k1=w2/k2 since both positive; equal h_i/k_i means a1=a2, already handled. No zero-norm exception in the distinct-a sector.

The number of pairs with |t1−t2|≤G_t is at most
 X^ε K H (1+G_t) T
by the above divisor recovery. At cap KH=Z21,T=Z12, this reaches Z34 whenever G_t≤Z1. If t1=t2 exactly, directly factor w1²−w2²=h1²−h2²−4(k1−k2)+r0 with |r0|≪δ K H=Z1, yielding O(X^ε K H(1+δ KH))=Z22+ε off-diagonal; zero difference forces h1=h2 since H≫K+δKH, then k equal and w equal, already diagonal. These are short product-gap form sectors, not a generic raw near equation or a full-q signed mean.

## Internal audit

The algebraic identities, divisor recovery, zero-integer exclusions, integer-area curvature and rational slope bounds in §§1–8 were independently checked. In the quadratic norm argument the divisor and unit counts are uniform in the polynomial-height discriminant. These results are positive counts of structured sectors at the stated cap, not an estimate of the generic near-pair energy or the full global C3 exponent. No human peer review is asserted.
