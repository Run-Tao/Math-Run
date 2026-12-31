# Complementary cubic norm product and a small-kernel rotation theorem

Independently AI-audited research note, December 31, 2026. This is a distinct arithmetic sector of the rational equal-diagonal matrix labels in the corrected anisotropic stationary transfer. The complementary product combines the three principal-minor norm relations into a single near square. Square products and a power-large range of small nonsquare kernels of this complementary product admit strict savings, the latter by an elementary quadratic irrational rotation. No assumption on or bound for generic large complementary kernels is made.

## 1. Exact complementary cubic identity

Use the same label chart as the forced-squarepart and edge-Pell notes: d=p/q≈A/λ in reduced terms, q≤O(K), p>0; u,v,w are d minus the three offdiagonals (the order of the labels is immaterial here). They are positive integers of size d. Write
    S=u+v+w, Q=uv+vw+wu, P=uvw,
    L_u=2p−qu, L_v=2p−qv, L_w=2p−qw.
Every L_i is a positive integer in the compact triangle branch, including the small one of size q d λ² in the anisotropic case. Their product need not have a small kernel in general. The integer ell=q det B satisfies
    ell=p(4Q−S²)−2qP.
In this chart S is exactly the sum S_d of the three positive Hadamard coordinates; hence S−4d≈A>0 by the explicit null-line formulas and the persistence of signs/scales on significant shells from the corrected stationary proof.

Define
    a'=q S−4p≈q A>0, T=p a'.
Expansion gives the independent exact complementary identity
    p(q S−4p)²+q² ell = 2 L_u L_v L_w,
or
    T²+q² p ell = 2p L_u L_v L_w.                    (1)
For example, combining the two terms on the left of the first version gives p[16p²−8pq S+4q² Q]−2q³P, exactly the expansion of 2L_uL_vL_w. This is valid for all labels, not just determinant zero.

One may also see (1) directly as the product of the three quadratic-field norms. Set U_i=u_i L_i, m_{ij}=−q(d x_k−x_i x_j), where x_i=d−u_i are the three offdiagonals. Thus m_{ij}=q u_i u_j−p(S−2u_k). Put Δ=p ell, s²=−Δ, and Z=∏_{i<j}(m_{ij}+s). Write V_0=U_1U_2U_3, Z=R_0+I_0 s. Each m_{ij}²+Δ=U_i U_j, so R_0²+Δ I_0²=V_0². The elementary expansions give
    I_0=Σpairs m_i m_j−Δ = qP(qS−4p).
For the real part, view the matrix C=q adj B with diagonals U_i (suitably permuted) and offdiagonals m_i. Its determinant is q ell² and each principal two-by-two minor is Δ. Thus, expanding det C and R_0,
    V_0−R_0=(Δ(Σ U_i+2Σm_i)−q ell²)/2
            =(p ell q(4Q−S²)−q ell²)/2=q²P ell.
If ell≠0, the norm identity now yields V_0+R_0=pP(qS−4p)². Consequently
    Z/V_0=(t+s)/(t−s), t=(V_0+R_0)/I_0=p(qS−4p)/q,
with t²+Δ=2p L_u L_v L_w/q² by (1). This offers a deformed-field interpretation of the same polynomial identity, in either sign of Δ. The counting arguments below need only (1), not any class-number assumptions.

Throughout the significant corrected endpoints, put
    L(q)=C q (d² W/(bN)+d/K)
with a sufficiently large fixed C; the shell gives |ell|≤L(q) uniformly over all k≈K multiples of q. Here b and W are the Fejér block and radial shell parameters. Exact ell=0 is separately covered by the weighted Cayley estimate O(X^ε A/λ). The significant upper dyads and W≤X^η from the corrected stationary analysis ensure
    |q² p ell|=o(T²)
uniformly: T≈p q A, so this amounts to |ell|/(p A²)=o(1). Away from the endpoint b=1 and N≥T_hard^(19/5−η0) (where T_hard is the scale base in the hard box); near it b≥1/J, N≈JK. All parameters are polynomial-height. The total original twist weight for a fixed rational d and integer offdiagonal shifts, over the k multiples of q, is O(1/q), as before.

## 2. Complementary square product

Suppose 2p L_u L_v L_w is an integer square R². From (1) and |q²p ell|=o(T²), R≈T>0. Let δ'=R−T∈Z. The factorization in (1) gives
    δ'(2T+δ')=q² p ell,
    |δ'|≪ q |ell|/A≪ (q²/A)(d² W/(bN)+d/K).
If δ'=0 then ell=0, already covered. Otherwise p divides the nonzero integer δ'^2 because T is a multiple of p. For fixed q and nonzero δ', p has divisor-many choices. Then a'≡−4p (mod q) and a'≈q A, giving O(A) possibilities. For fixed p,q,a',δ', the product L_u L_v L_w=(p a'+δ')²/(2p) is fixed; discard nonintegral values and use divisor-many ordered triples of positive factors. The shifts u,v,w are recovered from L_i=2p−q u_i, retaining their integer conditions and the actual shell afterward.

The count of nonzero δ' has no additive endpoint term: an interval of radius L'<1 contains no nonzero integers, and otherwise the count is O(L'). With weights 1/q, summing q≤O(K) gives
    M_comp,square(b,W) ≪_ε X^ε K²(d² W/(bN)+d/K).
The b² and W decay summation in the corrected stationary transfer, including the prefactor N/J, therefore costs at most
    X^ε [K² d²/J + K d N/J]
plus the exact-det sector. Relative to the sufficient target A d² K/J this is
    X^ε [K/A + N/(A d)].
At balanced scales both ratios are O(T_hard^(−2)); they remain strictly power-small on all upper dyads of the specified small adjacent ray. The generic nonsquare complementary product is not counted by this integer factorization.

## 3. Complementary nonsquare kernels and a quadratic irrational rotation

Now suppose
    2p L_u L_v L_w = D R²
with D>1 squarefree and D≤Dcut. Then from (1)
    D R²=p² a'^2+q² p ell.
Write
    p=σ² g P_0,  g=gcd(sf(p),D),  P_0=sf(p)/g.
Here g|D is squarefree, P_0 is squarefree coprime to D, and gcd(p,q)=1. Since p divides D R², prime-by-prime valuation comparison shows σ P_0 divides R, including primes of p that also divide D. Write R=σ P_0 r_0. Dividing the last equation by p gives
    (D/g)P_0 r_0²=p a'^2+q² ell.
Because gcd(P_0,q)=1, we have P_0|ell. In particular for nonzero ell, P_0≤L(q). Dividing by P_0 and multiplying by g gives the exact norm relation
    D r_0²−(σ g a')²=q² g ell/P_0.                    (2)
There is no loss of a squarefree gcd in this step.

Dyadically fix σ≈S_0 and P_0≈P_1, retaining p≈q d and P_0≤L(q). For now fix q,D,g,P_0 in these ranges. Write n=σ g a'≈S_0 g q A. By the relatively small norm error in (1), r_0≈n/sqrt(D). From (2) we obtain
    |sqrt(D) r_0−n|≪ q L(q)/(P_1 S_0 A)=:ε_0.
All r_0 and n are positive integers of polynomial height. Let M=S_0 g q A, so r_0 ranges through an interval of length O(M/sqrt(D)).

We use the elementary uniform rotation discrepancy for sqrt(D) when D>1 is squarefree. For any integer interval of length R of polynomial height, and 0<ε<1/2, one has
    #{m in interval: ||m sqrt(D)||≤ε}
       ≪ ε R+sqrt(D) log(2R+2).
For completeness, a convergent h_i/k_i of sqrt(D) satisfies the upper error <1/(k_i k_{i+1}) and, by the nonzero integer D k_i²−h_i², lower error ≫1/(sqrt(D) k_i²) (the initial bounded terms are harmless). Thus its next partial quotient is O(sqrt(D)). On a block of k_i consecutive integers, rotation by sqrt(D) differs from the rational grid rotation h_i/k_i by at most O(1/k_i), after a fixed phase shift; the discrepancy for an interval on the circle is O(1). Greedily decompose an arbitrary consecutive integer block of length R into such blocks using descending convergent denominators. At each level at most O(sqrt(D)) blocks occur, and there are O(log(2R+2)) levels, because denominators grow at least as fast as every other Fibonacci step. Summing the grid discrepancies proves the bound, uniformly in the starting point. The two intervals specifying ||x||≤ε work identically. This proof uses no unproved uniformity in quadratic irrational fields.

Consequently the number of pairs (n,r_0) in the above ranges with |n−sqrt(D)r_0|≤O(ε_0) is
    ≪_ε X^ε [M ε_0/sqrt(D)+sqrt(D)]
     ≪_ε X^ε [g q² L(q)/(P_1 sqrt(D))+sqrt(D)].       (3)
If ε_0 is bounded below by a constant, the same bound follows trivially by counting O(1+ε_0) integers n per r_0; any occupied positive r_0 range has M/sqrt(D) bounded below. If ε_0 is smaller than a fixed constant, use the rotation estimate and at most O(1) n per r_0. There is no singular rational rotation because D is squarefree >1.

For each fixed n, there are divisor-many pairs (σ,a') with n=σ g a'. Recover p=σ²gP_0, R=σ P_0 r_0, and ell from (2). The product L_u L_v L_w=D R²/(2p) is now fixed, so its integral positive possibilities give divisor-many ordered triples L_i and hence shifts u,v,w. The sign, integer congruence a'=qS−4p, and exact corrected shell may be imposed afterward; ignoring them in (3) only overcounts. In particular this argument uses the arithmetic integer product and the rotation of a single fixed sqrt(D) rather than treating an arbitrary smooth coefficient distribution as random.

Now sum (3) over P_0 in its dyadic range P_1, whose count is O(P_1) and for any occupied range P_1≲L(q). This gives
    ≪_ε X^ε [g q² L(q)/sqrt(D)+L(q) sqrt(D)].
The σ and P_0 dyadic sums cost only logarithms (one may either retain their product restriction or overcount the dyadic choices). Weight by 1/q and sum q≤O(K) to obtain, for fixed D,g|D,
    ≪_ε X^ε [(g/sqrt(D)) K³ + sqrt(D) K]
                    (d² W/(bN)+d/K).
Finally sum over g|D and D≤Dcut. Since g/√D≤√D and the divisor count is subpower,
    M_comp,nonsquare(b,W)
       ≪_ε X^ε K³ Dcut^(3/2) (d² W/(bN)+d/K).       (4)
This is a new strict counting sector for the actual complementary nonsquare kernel. It does not hold for arbitrary deformed fields without the integer identities preceding (2).

## 4. Full corrected shell scales

After multiplying (4) by b² and summing shells with arbitrary stationary decay, then including N/J, the harmonic cost is
    ≪_ε X^ε Dcut^(3/2) [K³ d²/J + K² d N/J].
The ratio to the sufficient target A d² K/J is
    X^ε Dcut^(3/2) [K²/A + K N/(A d)].
At the balanced scale A=d=T_hard³,K=T_hard,N≤JK≈T_hard⁴, this is O(X^ε Dcut^(3/2) T_hard^(−1)). Thus kernels D≤T_hard^(2/3−η1), for fixed η1>0, give strict saving. This is a different kernel from sf(UV) in the previous edge-Pell theorem. It need not be small simultaneously with that previous kernel.

On the small adjacent ray A=T_hard^(3−ρ), K=T_hard^(1+4ρ/3), J=T_hard^(3+ρ/2), λ≈T_hard^(−ρ), d≈T_hard³, the first ratio K²/A is T_hard^(−1+11ρ/3); the second is at most its top value K²J/(A d)=T_hard^(−1+25ρ/6). With fixed η1 choose adjacent ρ sufficiently small and then ε, so the same bound Dcut≤T_hard^(2/3−η1) gives a strict gap. The result holds uniformly over the relevant upper dyads on which the corrected quadratic transfer applies; the preexisting all-class lower-N estimate handles the others. The square D=1 case and exact ell=0 are separately covered as above.

No assertion is made that every upper-frequency matrix has small sf(2pL_uL_vL_w). The complementary kernel, just like sf(UV), can be genuinely large in the surviving generic arithmetic problem.


Independent mathematical audit: FULL PASS of the exact cubic norm identity, square case divisor factorization, nonsquare decomposition and uniform continued-fraction discrepancy, weighted endpoint bounds and scale ratios. External human peer review pending. Generic large complementary kernels remain open.
