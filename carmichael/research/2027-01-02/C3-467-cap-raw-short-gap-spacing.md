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

For larger d the same elementary argument gives a local formula with factor 1+sqrt(T/d)/max(1,A/(dK)), but the resulting aggregate exponent is too large. It does not establish generic raw near spacing or C3 endpoint. Same-a sector is independently covered by Geometry's exact equal k/h and rich multiple analysis; no inference from this distinct-a proof is needed there.

## 3. Actual shared-(b,c) extra relation (not used above)

For an actual normalized label h=ak−m, the full equation gives
 h bc=n(b+c)+a.
Thus two actual labels sharing b,c satisfy r(b+c)=a2 h1−a1 h2 exactly. This can only shrink the raw near pair set. Neither of the proved local subsets relies on discarding this condition and then inferring a generic full count; they are valid positive upper bounds for partial subsets. The unresolved sector has both a-gap and denominator-gap outside the ranges above, where a genuinely averaged arithmetic/spacing lemma is needed.


Independent review FULL PASS in the stated cap/scale and near-gap regimes; the raw row list is restricted to n~AM and x~B as required by actual rows. No generic all-box pair count or 1/3 proof.