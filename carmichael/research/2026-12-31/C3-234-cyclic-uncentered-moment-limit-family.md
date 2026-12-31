Independent AI cross-audit: passed on the conditional Hölder mechanism, actual witness construction, and hard-box exponent arithmetic. The all-order positive moment hypothesis remains OPEN and is essentially a demanding uniform pointwise estimate; it is not asserted to be easier than F4 or proved.

# Conditional all-order uncentered cyclic moments: a 1/3-limit mechanism

Internal conditional theorem, December 31, 2026. This replaces the sufficient centered finite-interval fourth moment by a different, arbitrary-fixed-order positive-moment hypothesis. The transfer is rigorous, including the actual correlated witness samples and skew annuli. The underlying uncentered moment family is not proved. In fact, taken for every fixed order, it is essentially a strong uniform pointwise fiber bound; that demanding aspect is stated below.

## 1. Target

Use the exact m-only congruence a(m+bar s_q)≡−1 mod q with a≈A, b,c≈B, m≈M, q=bc, s=b+c, pairwise coprime a,b,c, A≲B, B≪M≪B², and J=AM/B²≥1. All quantities have polynomial height. Put
    V=B/sqrt(M), W=sqrt(M), L0=(A/B)W=J V.
Let F_{t,z}(q) be the positive cyclic divisor count of the centered-variance note:
    F_{t,z}(q)=#{a≈A,l∈I_y:
       gcd(a,t)=1,gcd(l,a)=1,l≡a z^(-1) mod t,q l≡t mod a},
where z is a unit modulo t and I_y is a fixed interval of length O(L_*). Set J_t=L_*/t≥1 and Q≈B²≥c A².

A sufficient hypothesis is, for each fixed integer p>2 and every eps>0,
    Σ_{q≈Q} F_{t,z}(q)^p ≪_{p,eps} X^eps Q J_t^p,       (U_p)
uniformly in these parameters, intervals and unit z in their indicated ranges. It is enough to assume the weaker joint dyadic version
    Σ_{t≈T_0} Σ_{z mod t}^* Σ_{q≈Q} F_{t,z}(q)^p
       ≪_{p,eps} X^eps Q T_0² (L_*/T_0)^p,            (JU_p)
for any dyadic t range appearing below, with a single uniform interval I_y for that range. Here the upper bound on t is polynomial and J_t≥1 on the ranges used. No subtraction of a mean and no signed Fourier cancellation is built into these hypotheses.

This is not a weaker claim than (F4) in every sense: a single fixed-p uncentered bound does not require centered Gaussian fluctuations, but if (U_p) or (JU_p) holds for arbitrarily large fixed p, it implies the strong pointwise estimate F_{t,z}(q)≪_η X^η J_t for every η>0 on the covered ranges. Indeed any single term is bounded by the whole moment and Q,T_0 have polynomial height; choose p large for the desired η. Conversely such a pointwise estimate gives the moment family. Thus the all-order hypothesis is essentially a uniform subpower upper bound for the cyclic fibers. Its advantage is a meaningful limit-family transfer and the possibility of positive upper-bound methods, not an assertion that this hypothesis must be easier than the centered fourth target.

## 2. Actual witness reduction and strengthening the lower t bound

For completeness we use the reviewed actual-witness reduction from the centered variance note, and strengthen its lower coordinate bound. Put B_s=[b^(-2)]_s, and
    Λ_s={(t,w)∈Z²:w≡t B_s mod s}.
Its determinant is s≈VW=B; use weighted max norm max(|t|/V,|w|/W). On a dyadic first minimum ell≈λ_1 with ell bounded above by a constant, the number of b,c pairs is O(X^eps B² ell²), as proved by counting shortest nonzero (t,w), nonzero residues w, and unit inverse-square roots modulo s. Very skew ell≪V^(-1/3)X^(-eta) are already controlled by the reviewed low-rational theorem below AM; hence restrict to ell≥c V^(-1/3)X^(-eta), with small fixed eta. All coordinate margins below hold in the balanced/small-adjacent hard boxes, and likewise the historical box where the preceding reduction was validated.

Choose a reduced basis v_1=(t_1,w_1),v_2=(t_2,w_2) of Λ_s with v_1 a shortest vector up to a fixed constant and respective normalized lengths O(ell), O(1/ell). In dimension two such a basis follows by extending a primitive shortest vector and reducing the second by integer multiples of the first. Orient the vectors so t_1,t_2≥0. Their t-coordinate gcd is one, because the projection of Λ_s to the t-axis is all Z.

We can ensure a witness with t≫V, not merely V ell, while still using only subpower candidate choices per b,c. If t_2≥c_1 V for a small fixed c_1>0, take v_2+r v_1 with r in a positive interval of subpower length. Otherwise the determinant bound |t_1 w_2−t_2 w_1|≈VW, together with |w_1|≪W ell, |w_2|≪W/ell and ell≪1, implies t_1≳V ell after choosing c_1 sufficiently small. In this case set r_0=ceil(V/t_1)≪1/ell, and take v_2+r v_1 for r in an interval [r_0+R,r_0+2R] with R subpower. The fixed shift r_0 depends only on b,c and the chosen basis, not on a,m. These choices give
    c V≤t≤X^eps V/ell,  |w|≤X^eps W/ell.
Indeed r_0 v_1 has weighted norm O(1), and the extra subpower r-range costs at most X^eps ell. This retains the previous upper coordinate bounds. If t_1=0 only the first case can occur (since the determinant is nonzero); then t_2=1 by the projection gcd, which would contradict t_2≳V for growing V and ell lower bound, so the stated hard range excludes that degenerate situation; more generally the determinant and |w_1|≪W ell with t_1=0 directly force t_2≫V/ell.

As in the reviewed witness argument, choose r in the indicated subpower interval so that gcd(t,a q s)=1. A prime dividing t_1 cannot divide t_2 and forbids no r; any other prime dividing a q s forbids exactly one residue. Inclusion-exclusion over the distinct primes gives at least R∏(1−1/p)−2^{ω(a q s)} admissible integers. Polynomial height makes the latter term subpower and the product inverse subpower; choosing R a sufficiently large subpower interval length ensures positivity. A translated interval has the same elementary inclusion-exclusion error, so the fixed r_0 does not change this argument. The combination coefficients (r,1) are primitive in the integer basis.

Thus a union of only X^eps candidate witnesses per b,c covers all actual a,m, and retains gcd(t,a q s)=1, gcd(t,u)=1 for w=t B_s−u s, and gcd(t,w)=1. The exact earlier conversion gives h=((am+1)s+a)/q and
    l=(a w+h t)/s∈Z, q l≡t mod a, l s≡a w mod t.
Consequently z=s w^(-1) modt is a unit, and l≡a z^(-1) modt with gcd(a,l)=1. The tuple is counted by F_{t,z}(q) after enlarging to a uniform interval |l|≪X^eps L0/ell, choose its length L_*≍X^eps L0/ell. Enlarge enough that L_*/t≥1 throughout the t range. This is legitimate since J=L0/V≥1, and does not depend on q or a. Each fixed witness and its a,l recovers m uniquely through h. The sample multiset of (q,t,z) has cardinality U_ell≪X^eps B² ell² and any one (q,t,z) has only subpower multiplicity, since q=bc has divisor-many ordered factorizations and the candidate r interval per pair has subpower length. Thus the sample is the actual correlated witness multiset, not an arbitrary independent choice of residue.

## 3. Conditional Hölder transfer for all dyadic t and skew annuli

Assume (JU_p) for a fixed p>2. On one retained skew annulus the t-range lies between c V and X^eps V/ell. Sum the moment hypothesis over its dyadic t blocks. Since p>2 the sum of T_0^(2−p) is bounded by a constant (depending on p) times V^(2−p). Hence the total available moment is at most
    X^eps Q L_*^p V^(2−p).
Under (U_p) the same conclusion follows by summing the at most t unit z and then t^(1−p). Sample multiplicities cost only X^eps.

Hölder over the actual witness multiset gives
    Σ_sample F_{t,z}(q)
       ≪_{p,eps} X^eps (B² ell²)^(1−1/p)
                          (Q L_*^p V^(2−p))^(1/p)
       ≪ X^eps B² L0 V^(2/p−1) ell^(1−2/p)
       = X^eps AM V^(2/p) ell^(1−2/p).
Here Q≈B² and L_*=X^eps L0/ell were used, then L0/V=J. Since ell is bounded above and p>2, the skew factor does not worsen the bound. The dyadic ell sum is absorbable. Adding the extremely skew sector already controlled below AM gives the full conditional m-only estimate
    N_m-only ≪_{p,eps} X^eps AM V^(2/p),               (L_p)
for every fixed p satisfying the uncentered moment. No low/high Fourier split, no centered variance or fourth diagonal is needed for this transfer.

Even with the weaker earlier lower coordinate t≳V ell, summing t^(1−p) instead produces ell^(2−p) inside the moment, which cancels the incidence powers exactly, yielding the same (L_p) without a favorable ell factor. The strengthened t≳V proof above makes the skew uniformity more transparent.

## 4. A genuine limit family, if the moment family is established

At the balanced endpoint X=T^21, A=B=T³, M=T⁴, V=T and AM=T^7. Thus (L_p) is
    O_{p,eps}(T^(7+2/p) X^eps),
or exponent 1/3+2/(21p)+eps relative to X. This is not a fitted exponent sequence: the same theorem at arbitrary moment order directly tends to 1/3. For a desired final error exponent η>0 choose a fixed p so large that 2/(21p)<η/2, then choose all input epsilons (including witness losses) sufficiently small relative to η and p. The constants may depend on p,η; no uniformity as p grows with X is needed.

On the adjacent ray A=T^(3−δ), B=T³, M=T^(4+δ/3), V=T^(1−δ/6), AM=T^(7−2δ/3). The exponent in T given by (L_p) is
    7−2δ/3 + (2/p)(1−δ/6) + 21 eps,
so the worst point for this mechanism is δ=0. For each fixed δ>0 a sufficiently large p gives a strict adjacency margin; for a final bound with arbitrary η the same p chosen at balance handles all nonnegative adjacent δ within the stated boxes. At the historical T35 box A=T⁴,B=T⁵,M=T⁷, V=T^(3/2), AM=T^11, and (L_p) gives T^(11+3/p) X^eps, below T^(35/3) for p≥5 with small eps.

This would provide the desired 1/3+η treatment of the balanced and adjacent hard boxes via the original relaxed m-only count, conditional on the underlying uncentered moment family and together with the preexisting other-box estimates. This note alone is not a proof of the family, the endpoint, or any new unconditional exponent.

## 5. Where the positive moment proof is still missing

Expanding the positive pth moment gives tuples of a_i,l_i with q l_i≡t mod a_i. Compatibility of any common modulus divisor g=(a_i,a_j) forces l_i≡l_j mod g, since all l_i and t are units modulo these moduli. The main density term Q/lcm(a_i) over compatible tuples is amenable to ordinary divisor/progression combinatorics. The hard term is the existence of a CRT representative in a q interval of length Q≈A² when lcm(a_1,...,a_p)≫Q. Bounding each by an additive O(1) and summing all labels loses powers. Nor can one use only pairwise large-sieve variance to deduce the higher positive moments.

A crude divisor bound for each q,l, a|(ql−t), gives F≤X^eps L_*=X^eps t J_t, not the required J_t. The fixed cyclic congruence a≡z l mod t must yield a genuine factor in high-value fibers or their moments. Simple unsigned near-frequency energy is independently ruled out by the actual coefficient obstruction. Thus a new positive arithmetic concentration/upper-bound sieve result is required. No such result, nor a counterexample in the actual growing hard ranges, is established here.
