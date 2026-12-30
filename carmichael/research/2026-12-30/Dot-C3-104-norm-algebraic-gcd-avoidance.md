# Algebraic gcd avoidance for the first norm

**Scope.** Unconditional restricted-sector pruning for actual normalized three-prime Carmichael tuples in the critical box X=T^35, (A,B,C,M,H,K)=(T^4,T^5,T^5,T^7,T^6,T^3). In particular any fixed polynomial tolerance in the bounds gives a power saving on the stated sector. These are gcd avoidance conditions for prescribed expressions, not a proof that the generic tuple has a large such gcd; no global exponent improvement is asserted.

Use pairwise coprime a,b,c, h=ak-m>0, s=b+c, t=1+a^2 k, p0=am+1=t-ah, Q=ab+ac+bc. The exact actual identities are

    hbc=p0s+a, hQ=ts+a,
    U=hb-p0, V=hc-p0, P=p0^2+ah=p0^2-p0+t=UV,
    UQ=t b^2+ab+a^2,    VQ=t c^2+ac+a^2.

All U,V positive. We have gcd(P,ah)=1 (p0 coprime a and h), and gcd(a,bc)=1. Two useful divisor bounds used repeatedly: fixed a,k,h leaves divisor-many U,V (then b,c), and fixed a,k,b or c leaves divisor-many Q by the last positive identity (then other vertex and h,m uniquely). Fixed a,k,s also leaves divisor-many h|ts+a (then bc and ordered b,c). These are X^epsilon bounds, uniformly for each fixed epsilon>0. In particular fixed a,k leaves at most C X^epsilon actual tuples.

## 1. Discriminant gcd removal

Let D_t=4t−1=4a^2k+3. For any fixed eta>0, the actual tuples with gcd(P,D_t)>=T^eta are strictly power sparse. Specifically for eta small the following proof gives X^epsilon T^{12−eta/4} plus smaller terms.

Let r|gcd(P,D_t), r>=T^eta. It is odd, and gcd(a,r)=1. Since 4P=(2p0−1)^2+D_t, define

    d = product_{p^e||r} p^ceil(e/2) >= sqrt(r).

Then d|r|D_t and 2p0=1 mod d. The inverse of 4 exists modulo d, so t=1/4, p0=1/2, ah=t−p0=−1/4 mod d. Multiplying the actual hQ=ts+a by 4a modulo d gives −Q=a s+4a^2, whence

    (b+2a)(c+2a)=Q+a s+4a^2=0 mod d.

For d~D0<=K (dyadic endpoints harmless), enumerate O(D0) d and divisor-many splits d=d1 d2 with d1|b+2a,d2|c+2a, possible primewise without a coprimality requirement. Fix a,d: since d|4a^2k+3 and a unit, k occupies a single class modulo d, giving O(K/D0) choices. At least one split factor >=sqrt(d) fixes b or c to −2a in that modulus, leaving O(C/sqrt(D0)) options (the endpoint is absorbed since sqrt(D0)<<C). Fixed a,k,b/c leaves divisor-many actual completions. The result is

    N(d~D0) <<_eps X^eps AK C / sqrt(D0).

For d~D0>K, fix a,k instead: d|D_t is divisor-many, and 2p0=1 mod d fixes h in one class mod d since p0=t−ah and 2a is a unit. Count O(1+H/D0) h, with divisor-many completions. This costs X^eps AK(1+H/D0) <=X^eps (T^7+T^10), strictly smaller. In the small-d case D0≳T^{eta/2} and the first bound saves eta/4. Sum dyadic ranges, absorbing logarithms.

## 2. Arbitrary prescribed nonzero function independent of h

Let F(a,k) be any prescribed integer-valued function such that F is nonzero at every relevant base pair (a,k) and |F|<=X^C for a fixed constant C. No regularity or polynomial condition is needed in this section. For every fixed delta>0,

    #actual tuples with gcd(P,F(a,k)) >= T^delta

is O_{eps,delta,C}(T^{12-c+eps}) for some c>0. This extends to any fixed finite list of such functions.

Proof: first delete the sector gcd(P,D_t)>=T^eta using Section 1, where eta is fixed sufficiently small with 0<eta<delta (e.g. eta=min(delta/2,1/2)). For each fixed a,k there are divisor-many possible positive witnesses r|F(a,k), r>=G=T^delta. An actual r|P requires

    p0^2−p0+t=0 mod r.

At odd prime powers complete the square, with discriminant −D_t. The number of roots is <=2 p^{min(floor(v_p(D_t)/2),e/2)} at p^e|r (zero in the insufficient odd-valuation case; the case p^e|D_t has at most p^{floor(e/2)} roots). At 2 the derivative 2p0−1 is odd and the number of roots is bounded by two. CRT therefore gives <=X^eps sqrt(gcd(r,D_t)) <=X^eps T^{eta/2} possible p0 residue classes; if gcd(r,D_t) exceeds the generic threshold no such retained tuple is counted. For each root, q=t−p0=ah must be a unit mod r from gcd(P,ah)=1 (otherwise discard). Split r=r_U r_V with r_U|U,r_V|V, divisor-many splits, and use

    q b−a p0=a U,     q c−a p0=a V.

Thus the larger split factor >=sqrt(r) gives b or c in a single residue class. Count O(1+C/sqrt(G)) choices, and fixed a,k,b/c leaves divisor-many actual completions. Summing a,k and the divisor-many witnesses yields

    N_retained <<_eps X^eps AK T^{eta/2} (1+C/sqrt(G)).

At the wing this is T^{7+eta/2}+T^{12−(delta−eta)/2}; combine with Section 1 to get a fixed strict saving. All endpoints, including moduli above C^2, are covered by the +1 term. The constants depend on the polynomial-height bound, delta and eta, but not on the values of F otherwise. A fixed finite union does not affect a power saving. If F has zeros, the tuples on those base pairs require a separately proved bound; one cannot apply the divisor estimate to F=0. A growing family also requires an explicit cardinality loss.

For example F=t or D_t can be taken; gcd(P,t)=gcd(m,t) also has the separate elementary proof of C3-102. This theorem prunes the norm gcd, not the full squarepart of F nor a square divisor of P automatically. The fact that it applies to an arbitrary *prescribed* function does not permit choosing F=P itself after seeing an actual h.

**Alternative direct proof (quarter-power, no preliminary discriminant deletion).** From r|P, project the roots of the monic quadratic p0^2-p0+t=0 modulo r to residue classes modulo d=product_{p^e||r}p^ceil(e/2)>=sqrt(r). There are divisor-many such projected classes: at odd p, complete the square; if the discriminant valuation is at least e the root is unique modulo p^ceil(e/2), if it is 2j<e the unit root is fixed modulo p^(e−2j) so the original root is fixed modulo p^(e−j)>=p^ceil(e/2) with at most two choices, and odd insufficient valuations have no roots. At 2 the monic polynomial has odd derivative and at most two roots at every level. CRT gives the projected bound. Now d|P, q=t−p0 is a unit on actual points, split d between U,V. Its larger factor is >=sqrt(d)>=r^(1/4), and fixes b or c modulo it for each projected root p0. Thus direct enumeration of the divisor-many r|F(a,k) gives

    AK X^eps (1+C/G^(1/4))

for r>=G. This already yields the same qualitative theorem without any discriminant-gcd deletion, though the preceding proof also isolates and controls that separate discriminant resonance and gives a stronger retained-sector estimate.

## 2a. The full squarepart of the fixed-(a,k) discriminant

Write D_t=4a^2k+3>0. The actual tuples for which f^2|D_t with f>=T^delta, any fixed delta>0, are strictly power-sparse. This is a statement about the squarepart of D_t itself, not gcd(P,D_t).

For f~F, fixed k,f, the congruence 4k a^2=-3 mod f^2 has only divisor-many a residue classes modulo f^2, uniformly. No factor 2 occurs. At odd p other than 3, a solution requires k,a to be units and there are at most two unit roots. At p=3 with e=v_3(f)>0, the congruence forces v_3(k)=1 and a a unit; dividing by 3 reduces the modulus to 3^(2e−1), with at most two unit roots and a bounded factor three for lifting. Thus the number of base pairs (a,k) is <=X^eps K(A/F+F), by summing (A/f^2+1) roots. Fixed a,k gives C X^eps actual tuples. For T^delta<=F<=T^(15/4) this is

    X^eps (T^12/F + T^8 F) <= X^eps (T^(12−delta)+T^(47/4)).

For F>T^(15/4), put D0=D_t/f^2<=O(T^11/F^2). Fix k,D0 and solve

    (2ak)^2−kD0 f^2=−3k.

The right side is a fixed nonzero integer. If kD0 is square, factor the difference of squares. Otherwise the algebraic integer 2ak+f sqrt(kD0) in the real quadratic maximal order has norm −3k. There are at most divisor-many integral ideals of norm 3k by prime ideal factorization (at most two prime ideals above each rational prime). All generators of a principal ideal differ by units; both embeddings have polynomial height and are bounded below by a negative power of X using the nonzero norm. The absolute value >1 of any real quadratic nontrivial unit is at least the golden ratio by integer trace and norm ±1. Thus there are O(log X) allowed unit associates uniformly over fields, giving X^eps pairs (a,f) per k,D0. Multiplying by C X^eps actual completions per a,k gives

    X^eps K C (T^11/F^2) <= X^eps T^(23/2)

in this large range. The overlapping choice of split point absorbs all endpoints. Consequently for every fixed delta>0 the full squarepart f_t of D_t satisfies f_t<T^delta outside a strictly power-sparse actual sector. Since D_t≡3 mod 4 and f_t is odd, the positive squarefree part D_sf=D_t/f_t^2 is 3 mod 4. The order Z[(1+sqrt(−D_t))/2] inside the maximal order of Q(sqrt(−D_sf)) has discriminant −D_t and conductor f_t. Thus this fixed-(a,k) imaginary quadratic order has subpower conductor after the deletion. No statement about the class group distribution follows.

## 3. Prescribed polynomial relations in h by resultant

Let f(a,k,h) be a fixed integer polynomial relatively prime over Q(a,k)[h] to

    P(a,k,h)=(1+a^2k-ah)^2+ah.

Its resultant R(a,k)=Res_h(P,f) is a nonzero fixed polynomial. (The norm polynomial P itself is irreducible there: its discriminant in h is −a^2(4a^2k+3), whose nonconstant linear-in-k factor has odd divisor valuation and is not a square in Q(a,k).) The integral Sylvester resultant identity expresses R as a polynomial combination of P and f, so on actual tuples with R(a,k) nonzero, gcd(P,f(a,k,h)) divides R(a,k). The latter has polynomial height independent of h, and Section 2 applies.

The base locus R(a,k)=0 has O_f(A+K+1) integer pairs in the critical box: view the nonzero polynomial as polynomial in k; outside finitely many a at which all coefficient polynomials vanish, there are at most its degree in k roots, while the finitely many exceptional a give O(K+1) pairs. For each base pair there are at most C X^eps actual tuples by the fixed a,k,s divisor bound. Thus the whole base locus is O(X^eps(A+K)C)=O(X^eps T^9), strictly sparse. This yields the same high-gcd deletion for any such f(a,k,h), or for any fixed finite list satisfying the nonshared-factor hypothesis. If f shares P as a factor over the rational function field, this reasoning does not apply; e.g. f=P itself is not allowed.

Example: f0(p0) for any nonzero fixed univariate integer polynomial f0. In the variable X=p0, the resultant Res_X(X^2−X+t,f0(X)) is a nonzero polynomial in t, since t is indeterminate (equivalently a hypothetical common factor would force t=X−X^2 for a root X of a fixed polynomial). Since t~T^11, this resultant is eventually nonzero; Section 2 applies. Arbitrary fixed algebraic expressions in (a,k,h) with the stated nonshared-factor condition are treated by the same argument.

## 4. Edge-specific polynomial corollaries

Let J(a,b) be a nonzero fixed homogeneous polynomial of degree j. If r divides both U and J(a,b), r divides P and gcd(r,a q)=1 for q=ah=t−p0; the identity q b=a p0 mod r gives

    q^j J(a,b)=a^j J(q,p0) mod r,

so r divides J(t−p0,p0). This polynomial in p0 does not share the norm factor X^2−X+t over Q(t)[X]: on that factor t=X−X^2, its value is J(−X^2,X)=X^j J(−X,1), a nonzero polynomial in the transcendental X. Hence its resultant with the norm factor is nonzero, and the preceding theorem deletes any fixed-power gcd(U,J(a,b)). Similarly gcd(V,J(a,c)) is subpower on retained tuples. This is edge-specific: for r|V the congruence fixes c, not b, so gcd(P,J(a,b)) does not follow by simply replacing U with P.

More generally, for a fixed polynomial f(a,k,h,b), substitute b=a p0/(t−p0) and clear the denominator by its degree in b, obtaining a polynomial f_U(a,k,h). Any r|gcd(U,f(a,k,h,b)) divides f_U because q is a unit and the edge congruence holds. If f_U is nonshared with P over Q(a,k)[h], Section 3 applies. The analogous statement holds for V and c. This is an algebraic criterion to prune specific degeneracy or resultant gcds, not a proof that all possible witnesses occur.

All strict power margins above persist in a sufficiently small neighborhood of the critical box by the explicit exponent comparisons. The discriminant and arbitrary prescribed F(a,k) arguments were independently audited by English/Paper, Blind and root; the resultant and edge corollaries use only the stated exact polynomial identities. No empirical model or unproved norm-root distribution is used. These results exclude specified arithmetic resonances but do not assert any mandatory high-gcd witness in the remaining generic set.
