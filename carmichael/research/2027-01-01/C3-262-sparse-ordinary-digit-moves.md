# C3-262 — Sparse digit moves in repeated ordinary three-label incidences
1 January 2027. Research partial estimate. This concerns actual unordered factor-pair rows, including distant slope and small cross-product gcd; it is not a global upper-bound improvement.

Definitions. A row e=(b,c), unordered, has positive integers q=bc~Q, s=b+c~B, gcd(q,s)=1, B~C. Each neighbor a~A has its unique short integer m=m_e(a)~M and k=k_e(a)~K, with h=ak−m>0, qh=(am+1)s+a. Assume M≥B, M≪Q, and AK~M; all heights are polynomial in X. Write u=s/q. Let N be the sum of degrees and J=AM/Q. Standard divisor completion yields N≪X^ε ABK≪X^ε BM, by enumerating a,s,k and then divisors q+as of (1+a²k)s+a. The target ordinary triple moment for this box is M³A/Q=M²J.

The two-sided estimate. Fix a set S of integer jumps of cardinality P≥1; S is the same for all rows and may contain large differences. For distinct rows e,e′, let R_S(e,e′) count common a with m_e(a)−m_e′(a)∈S. Then
    sum_{e≠e′} R_S(e,e′)^3 ≪ε X^ε M² P³.
In particular P≪J^(1/3) controls all repeated ordered ordinary triples for which every shared label has its jump in this fixed S. A power-strict inequality for the size of the set gives a power-strict saving for that sector.

Proof. Since a divides qm+s, fixed jump t=m−m′ forces a to divide qq′t+s q′−s′q. This is nonzero: zero implies t=u′−u, which lies strictly between −1 and 1 for large B. Then t=0 and u′=u; since s/q is reduced, q=q′, s=s′ and the unordered rows are equal. Thus R_S(e,e′)≪X^εP for every distinct row pair. Conversely fix one actual incidence (e,a,m,k). Each t leaves at most one m′=m−t. The identity
    k′=m′/a+(m′+1/a)s′/q′+1/q′
places k′ inside a fixed interval of length O(1+M/B) as e′ varies. Each fixed m′,k′ has h′=ak′−m′>0 and
    [h′b′−(am′+1)] [h′c′−(am′+1)]=(am′+1)²+a h′>0.
So it determines divisor-many actual rows e′. Summing over anchors proves sum R_S≪X^ε N P(1+M/B). Multiply by the square of the uniform bound and use M≥B,N≪X^εBM. All incidences are nonnegative and diagonal row pairs are excluded.

Sparse two-digit catalogs. For a prescribed set U of (t,w)=(m−m′,k−k′), let P be the size of its m-projection and W its cardinality. Then R_U≪X^εP while summing it over row pairs is ≪X^ε N min(W,P(1+M/B)). Thus
    sum R_U³ ≪ε X^ε N P² min(W,P(1+M/B)).
More generally each anchor and t may specify up to V candidates for k′, giving NP³ min(V,1+M/B) with a divisor loss. The admissible m-jump set must remain fixed, or have both the pair-side and anchor-side bounds independently justified. The sufficient test P³ min(V,1+M/B)≪A M²/B³ applies when Q~B². It strictly covers catalog-defined dispersed sectors but does not show a generic triple admits such a move.

Rational rays. For fixed nonzero integers α,β, replace t by αm−βm′. The positive row arguments require unchanged dyadic m′. Each t then still pins m′ uniquely for a fixed anchor even if some values are nonintegral. Each common label divides
    T=qq′t+αs q′−βs′q.
For max(|α|,|β|)=o(B), T=0 would imply t=0 and αu=βu′. The latter implies q/gcd(q,q′) divides α since gcd(s,q)=1, and q′/gcd(q,q′) divides β. Hence on distinct-edge tuples excluding these exact zero-resultant rays, or in the residual range gcd(q,q′)<min(q/|α|,q′/|β|), the same positive moment and catalog bounds hold. For α=β=1, distinct rows suffice automatically. Each fixed ray is a separate bound; summing a growing family or allowing row-pair-dependent choices costs an additional multiplicity and cannot be done for free.

Scales. With S={0}, the M² bound is T^(8+2δ/3) in adjacent boxes versus T^9, and T^14 in the historical box versus T^15. Here the largest permitted P=J^(1/3) is T^(1/3−2δ/9) in the adjacent family and T^(1/3) historically. The catalog threshold when V=O(1) is P≲(AM²/B³)^(1/3), i.e. T^(2/3−δ/9) and T historically. This treats every repeated triple meeting its conditions; it gives no estimate for generic dispersed jumps or a lower bound on what fraction is eliminated.

Audit. The arithmetic lane independently checked the fixed-jump theorem, its exact bound and its restrictions. The catalog and ray variants are immediate once the explicitly stated projection bounds and nonzero-resultant condition hold.
## Nonconstant lifts, coded digits, and a coverage check

Polynomial profiles. Fix W prescribed integer polynomials f_j(a) of bounded degree and polynomial height, and define P to be the number of distinct f_j(0). Allow αm−βm′=f_j(a) for any one of these charts. Since f_j(a)≡f_j(0) mod a, the constant integer to which the divisor bound is applied is qq′ f_j(0)+αs q′−βs′q. Thus on row pairs where none of those constants is zero, R≪X^ε P. Notice the sharper sufficient test independent of the size of α,β: a zero constant requires q/gcd(q,q′) to divide α and q′/gcd(q,q′) to divide β, by reduction modulo q and q′ respectively. At an anchored incidence at most W values of m′ result (require β≠0); its possible k′ and completion are unchanged. Hence the triple cost is ≪X^ε N P²W(1+M/B). Prescribing also a bounded list of possible k′ per move replaces the last factor by the sharper bound from the catalog theorem. Requiring only that all jumps have a small set of residues modulo their varying a does not in general control how many lifts an anchor admits.

The h profile. For a shared a, qh≡s mod a, so the identical divisor step with the reversed sign of the slope term applies to h−h′=f_j(a). A fixed h′,a admits O(K) values k′ with m′=ak′−h′, and each such choice still has only divisor-many factor pairs. For α=β=1 and distinct rows the nonzero divisor condition holds. Thus the cost is ≪X^ε N P² W K (or ≪X^ε M² W³/ρ when P≤W, ρ=A/B, and B~C). The endpoint threshold P²WK≪M³A/(QN) is sufficient. The special case W³≤Jρ follows with N≪X^ε BM.

Oblique codings. Fix an integer j≠−1 (of polynomial height), and put z=m+j a k along every incidence. One has z≡m mod a and, from the exact digit equation, k−m/a=O((1+M/B)) uniformly. Consequently fixed a and z′ admit at most O(1+(1+M/B)/|j+1|) possible k′: they lie this close to z′/((j+1)a). Then m′=z′−j a k′ is determined, and actual pair completion is divisor-bounded. For moves z−z′=f_l(a) the triple cost is therefore ≪X^ε N P²W[1+(1+M/B)/|j+1|]. The same proof works for fixed nonzero multipliers αz−βz′, outside their explicitly specified zero-resultant rays. These statements do not estimate arbitrary functions of all four moving digit values.

Limits of packing. For ordinary three-label recurrence alone, forcing a common jump in each of three m-coordinates by elementary box pigeonholing at H=J^(1/3) would need order (M/H)³=M²Q/A rows, far above O(Q) in the hard scales. Even a one-dimensional list of O(M/H) vectors separated by H+1 in the first coordinate can have size much greater than D*=M³/(A²Q) while avoiding every short common triple. This only refutes size-only forcing, not arithmetic forcing for actual incidences. No density, full endpoint, or global bound is claimed.

**Independent review:** Review14 and the arithmetic lane passed the base, finite catalog, polynomial-profile, h-profile, oblique coding and exact nonzero-resultant restrictions; coordinating review passed. No human peer review. The results control only pre-specified move families, not generic recurrent triples.
