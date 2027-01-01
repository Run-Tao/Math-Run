# Exact same-approximate-slope center correlation for the actual short first residue

2027-01-01. This proves the near-pair contribution of coincident **approximate slopes** in the center population, at the scale required by a prospective centered second moment. It is not a centered variance theorem for distinct slopes or a full first-residue bound.

## 1. Center formulation and sufficient variance criterion

For actual normalized pairwise-coprime distinct labels a≈A≤b,c≈B, m≈M, k≈K=M/A, set Q≈B², q=bc, s=b+c, ρ=A/B, and
    n=am+1, h=ak−m, ξ=h/n.
The full relation kabc=m(ab+ac+bc)+a+b+c gives
    q h−s n=a,
so ξ=s/q + a/(qn) and gcd(h,n)=1 (any common divisor divides a, while gcd(a,n)=1). Thus exact centers have primitive denominator n≈AM and sit O(Δ_0) above the reciprocal pair sum, with Δ_0=1/(Q M)≈1/(B²M). Since AM≫Q in the hard boxes, each center datum (a,m,k) gives at most one possible integer (q,s) in the dyadic range via the determinant equation; the actual positive factor pair is then unique up to order.

For the following variance reduction, one may overcount by all center data in the box whose ξ lies in a fixed comparable interval I⊂(0,∞) of width O(1/B) containing all actual reciprocal pair sums with their correction. For a fixed a,m the relevant k interval length is O(M/B) (rather than M/A), because ξ=(k−m/a)/(m+1/a). The center population size is O(L), L=A M²/B, including multiplicities. Define bins of width Δ_0 on I (with a fixed enlargement at the ends). Let Λ_j be the number of centers, and N_j the number of reciprocal pair sums 1/b+1/c in the corresponding bin, with harmless fixed-neighbor bin offsets accounting for the positive exact correction. Robert–Sargos for exponent −1, with comparable b,c dyadic intervals by Cauchy on difference-bucket energies, gives ΣN_j²≪X^ε(B²+B⁵Δ_0)≪X^ε B²; see the earlier near-Farey aggregate for the primary theorem.

For each a,m, the real progression in ξ has grid spacing 1/(m+1/a), so a natural unrestricted continuous reference measure is du times Σ_{a,m}(m+1/a) in I. One may use a smooth cutoff equal to one on the actual subinterval and absorb its fixed endpoints. Every reference bin has mass O(A M²Δ_0)=O(J), J=A M/B². Primitive/gcd restrictions can be taken in the actual list for the partial pair estimate below; a final variance proof must choose a consistent reference (or establish an upper-list version), not assume unchanged mean under restrictions. No variance estimate for either list is proved here. For any valid reference bins λ_j=O(J), pairing reference with N_j costs O(A M). A centered variance bound
    Σ (Λ_j−λ_j)² ≪X^ε L ρ^(−1/3)
would suffice, since Cauchy gives error O(X^ε B sqrt(L ρ^(−1/3)))=O(X^ε M A^(1/3) B^(2/3)). The actual correction is included in constant bin offsets, not dropped.

## 2. Same approximate slope, including scale changes

The independently justified high-gcd deletion permits restricting g=gcd(m,k) to g≤G with G≈max(1,ρ^(−1/3)) (subpower slack allowed). The following pair count is for that center population. It is valid for any subsets, so a primitive h,n mask may be retained.

Write the approximate slope, distinct from the exact ξ, as the reduced fraction
    t=h/(am)=k/m−1/a=u/v,  gcd(u,v)=1, u,v>0,
and put d=gcd(h,am), so am=dv≈AM and ξ=d u/(dv+1). It lies in a comparable enlarged I, so u/v≈1/B. For two data at the same t with d,d'≈AM/v, the exact difference is
    |ξ(d)−ξ(d')|=u|d−d'|/[(dv+1)(d'v+1)].
Consequently |ξ−ξ'|≲Δ_0 forces |d−d'|≲ρ d, since Δ_0(AM)²/u≈(A²M/B²)(B/v)≈ρ d. Include either identical or different exact centers; this estimate is not limited to exact ξ collisions.

Fix a datum at t,d. Parameterize any other datum with a' in the dyadic interval by g'=gcd(m',k')≤G, g_0=gcd(a',v), a'=g_0 j, v=g_0 v_0 and gcd(j,v_0)=1. The rational slope
    k'/m' = u/v+1/a' = (j u+v_0)/(g_0 j v_0)
has reduced denominator g_0 j v_0/e, with e=gcd(j u+v_0,g_0)|g_0. This is because gcd(j u+v_0,jv_0)=1, using gcd(j,v_0)=1 and gcd(u,v_0)=1. Therefore m'=g' g_0 j v_0/e, which determines k'. The scale of the common approximate slope is
    d'=a'm'/v=g' g_0 j²/e.
For each g'≤G and divisor choices g_0,e of v (there are divisor-many), the near condition |d'−d|≲ρ d leaves
    O(1+ρ sqrt(d e/(g' g_0))) ≪ 1+ρ sqrt(d)
integer j. Thus each fixed datum contributes at most O_ε(X^ε G(1+ρ sqrt(d))) same-t near companions.

To sum the weight sqrt(d), write m=g m_0, k=g k_0, gcd(m_0,k_0)=1 and let t_0=gcd(a,m_0). Then
    d = g gcd(a k_0−m_0,a m_0) ≤ g t_0².
Indeed dividing a,m_0 by t_0 leaves a primitive pair a_0,m_1, and gcd(a_0 k_0−m_1,a_0 m_1)=1, since gcd(k_0,m_1)=1. The remaining common factor can divide at most the extra t_0. With g,t_0 fixed, overcount a and m_0 by multiples of t_0, giving O(A/t_0) and O(M/(g t_0)) choices; the restricted k_0 interval has length O(M/(gB)), which is ≫1 throughout the adjacent/historical boxes for g≤G. Hence the number of data in this class is
    O(L/(g² t_0²)).
Consequently Σ sqrt(d) ≪ L Σ_g g^(−3/2) Σ_{t_0} t_0^(−1) ≪ X^ε L throughout the polynomial-height ranges.

Summing the per-datum bound gives
    total ordered (same t, |ξ−ξ'|≲Δ_0) pairs ≪X^ε L G(1+ρ).
At G≈ρ^(−1/3) this is exactly the error-mass scale in the sufficient centered-variance criterion. The proof allows repeated labels or repeated integer factorizations; it is an upper bound on data pairs. In particular it includes diagonal pairs.

## 3. Remaining distinct-slope correlation

If t=u/v and t'=u'/v' are distinct, closeness of exact centers forces |t−t'|≲Δ_0/ρ, since each correction t−ξ≈1/(A B M). For the nonzero integer e=u v'−u'v this yields
    0<|e|≲ v v'/(A B M)≈(A M/B)/(d d').
In exact center determinant form one requires
    |d d' e+d u−d' u'|≲ρ² M.
Thus low v below a small fixed multiple of B admits no distinct-slope near partner (v'≲AM), and very large d d' exceeding a large multiple of AM/B also forces coincident t. Most generic centers have d small and large v, so many distinct t remain possible. A justified off-diagonal main/error decomposition must still handle these distinct slopes. Same-slope control cannot by itself supply it.

Independent review requested.
## Strengthening: uncapped, unmasked same-approximate-slope energy is diagonal-order

The positivity and exact center interval yield a stronger weighted estimate, permitting the full unrestricted list (no primitive n,h condition and no upper cap on gcd(m,k)) in this resonance component.

Keep L=A M²/B and write H=A M/B, so H≈h on the positive center interval and A K H≈L. For each datum let g=gcd(m,k), m=g m_0, k=g k_0, t_0=gcd(a,m_0), a=t_0 a_0, m_0=t_0 m_1. The same gcd calculation above gives exactly
    d=g t_0 e,  e=gcd(a_0 k_0−m_1,t_0).
Since h=g t_0(a_0 k_0−m_1)>0 and h≈H, one has e | t_0 and e≲H/(g t_0). Fix g,t_0 and a divisor e satisfying this size bound. There are O(A/t_0) positive a_0 choices and O(K/g) positive k_0 choices (g≲K automatically). For fixed a_0,k_0 the positive exact center condition ξ∈I implies
    m_1=(a_0 k_0−ξ/(g t_0))/(1+t_0 a_0 ξ).
The derivative in ξ has magnitude O(A M/(g t_0)) on I, whose width is O(1/B); hence the allowed m_1 occupy an interval of length O(H/(g t_0)). The condition e | a_0 k_0−m_1 imposes one residue class modulo e. There are at most O(1+H/(g t_0 e))=O(H/(g t_0 e)) possibilities, the latter because e≲H/(g t_0) by positivity. We may overcount other gcd, coprimality and dyadic masks.

Multiplying the count by its weight d=g t_0 e gives
    d · #data at (g,t_0,e) ≪ (A/t_0)(K/g) H = L/(g t_0).
Sum the divisor-many e|t_0, then harmonic sums g,t_0 over polynomial-height ranges. This yields the unconditional first moment of the approximate-slope scale
    Σ_data d ≪_ε X^ε L.

For a fixed reduced approximate slope u/v and datum d, near exact centers have integer d' in a length O(ρ d) interval, irrespective of gcd(m',k'). Each d' determines h'=d'u and n'=d'v+1, so a' must divide n'−1=d'v and gives m'=(n'−1)/a' and k'=(h'+m')/a'. Hence divisor-many data per d', with no primitivity assumption. The same-slope near-pair mass for the unrestricted center list is therefore
    ≪_ε X^ε Σ_data (1+ρ d) ≪_ε X^ε L.
This is at ideal diagonal scale rather than merely the endpoint budget Lρ^(−1/3). It does not bound the main or error from distinct approximate slopes, nor does it itself prove centered variance. It shows that leaving gcd and primitive masks out of an upper-list Fourier formulation introduces no excessive same-approximate-slope resonance at this resolution.


Independent review PASS (review15 and coordinator) for the initial capped estimate and stronger uncapped/unmasked result, including exact positivity, divisor-summed first moment and pair multiplicities. The stronger O(X^ε L) is a diagonal-scale partial pair estimate only, not the distinct-slope centered variance.

## Direct actual removal of large approximate-slope scale
For each actual center datum (a,m,k), the integer determinant equation qh−sn=a has at most one (q,s) in range q≈Q because gcd(h,n)=1 and n≈AM≫Q. The actual factor pair is then determined up to ordering. Thus the unfiltered estimate Σd≪X^ε L also bounds the number of actual tuples with d≥D_* by O_ε(X^ε L/D_*). Taking
    D_* = L/[M A^(1/3) B^(2/3)] = K ρ^(5/3)
removes all such actual tuples at the desired endpoint budget, while allowing harmless fixed constants. On the adjacent ray D_*=T^(1−δ/3), substantial. This direct removal does not require a moment estimate, a gcd(m,k) cap, or a probabilistic assumption. The remaining center data have d≲D_*, hence reduced approximate denominator v=am/d ≳ A^(1/3) B^(5/3)=B²ρ^(1/3). In a fine bin, coincident approximate slopes then have at most X^ε(1+ρD_*)=X^ε(1+Jρ^(2/3)) possible center data near any one datum. Here J=AM/B², so this particular multiplicity is at most O_ε(X^ε(1+J)). These claims do not bound the number of *distinct* approximate slopes in a bin. Shape tuple counts include only first residues.

Independent review15 and coordinator PASS for the removal, denominator scale and same-slope cap. Distinct-slope multiplicity is not bounded.
