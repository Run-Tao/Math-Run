# Distinct-pair full-anchor obstruction: high raw modes retain the positive difference density

January 2, 2027. Independent clean-room diagnostic for the distinct actual pair target S2≪X^ε(A⁴M²/Q²+A²M²/Q). This is a restriction on proofs based only on positive necessary difference data or absolute Fourier coefficients (including the new high total raw conductor support); it is NOT a lower bound for actual full-equation S2 or an impossibility result for signed cancellation. It complements the exact pair CRT/trace reductions of C3-438/439 and the earlier triple difference-density barrier.

## 1. A positive necessary-difference lower bound with actual factor shapes and prime labels

Work in a genuine ordered dyadic box A≤B≤C, q=bc≈Q=BC, M<Q, A growing by a fixed power of X, and G>1 (the strict-low-gcd problem is empty if G=1). Assume AM/(Q log A) is larger than a sufficiently large absolute constant. Each actual coprime b,c in the boxes gives s=b+c. Choose prime labels a in [A,2A) avoiding q s and with a<b, as is possible when B≥4A for large X or on smaller fixed subintervals where order allows ≫A/log A primes. The omitted primes dividing qs number O(log X), so there are ≫A/log A available labels under these growing scales. For distinct such primes all mutual gcds and individual gcds with s equal 1.

For each label use only its exact relaxed residue
    m_a^rel ≡ −a^{-1}−s^{-1} (mod q).
Partition the residue circle into J=O(Q/M) bins of length at most M/2. In a fixed fiber with S≫A/log A available labels, the count of ordered distinct same-bin pairs is
    Σ_j n_j(n_j−1) ≥ S²/J−S ≫ A² M/(Q log² A),
by Cauchy and the condition on AM/(Q log A). No randomness of the inverse centers is assumed.

For any same-bin distinct pair take the signed ordinary difference d=m_2^rel−m_1^rel along that bin, |d|<M, and
    t=(a_1 a_2 d+a_1−a_2)/q.
It is an integer by the exact mod-q relation. It is nonzero since 0<|a_1−a_2|<a_1a_2, has |t|≪A² M/Q, and satisfies
    q t ≡ a_1−a_2 (mod a_1 a_2)= (mod a_1 a_2 gcd(a_1,a_2)).
Thus it satisfies the full Codex24 pair difference congruence, not just an arbitrary relaxed t, and all the low-gcd necessary pair conditions, including the physical q=bc and |d|<M. There is no assertion that the relaxed m_a individually obey the mod-a condition or lie in the desired M dyad.

Summing over ≫BC coprime pairs b,c in positive comparable boxes gives a genuine necessary-difference pair population
    D_pair^rel ≫ A² M / (log A)².                    (1)
The lower bound for coprime (b,c) follows for growing comparable dyads by standard Möbius counting (or by taking fixed-order subintervals if b<c). At the endpoint-live family used below B=C and A<B by a fixed power, choose b,c in disjoint positive subintervals of [B,2B) to ensure b<c and preserve ≫Q coprime pairs.

The requested S2 target is
    (M/Q) T(A²+Q) ≍ A² M (M/Q)
because A²≤Q and T≈A²M/Q.
Thus (1) is larger by ≫Q/(M log² A). This is an exact positive barrier for the full pair difference data before the m1 anchor.

The regime is genuinely relevant near the known endpoint obstruction, not a box already disposed of by an old strict inequality. For the corner family
    (α,β,γ,μ)=(1/7−3δ,1/7,1/7,4/21+δ),
with sufficiently small fixed δ>0, volume is 1, A/B=X^{−3δ}, M/Q=X^{−2/21+δ}, AM/Q=X^{1/21−2δ}>1 by power; B1=F=E=1/3+δ, other old-live conditions hold, and G>1 by the continuous Codex26 formulas. In particular A<B,C<M for small δ. This is an actual relaxed-difference population on real factor boxes, not a fabricated phase field.

## 2. The high-total full-anchor support does not remove this absolute obstruction

For every pair label counted in (1), the exact full joint anchor construction applies: L=lcm(a1,a2)=a1 a2≈A² since the labels are distinct primes, and there is a well-defined common residue r mod qL satisfying the two necessary anchor congruences. It is a residue irrespective of whether its positive lift lies in the actual M interval. Let fixed nonnegative compact smooth w≥1 on [1,2], and use the exact full qL anchor window
    W= (M/(qL)) Σ_{n∈Z} w_hat(nM/(qL)) e(n r/(qL)).
This accepts one common lift, never two independent anchors.

For each such fixed label, its entire ABSOLUTE Fourier coefficient mass has lower bound ≫1: w_hat(0)>0 and continuity imply |w_hat(u)|≥c for |u|≤c' with fixed positive constants. There are ≫qL/M integer n in that window, each coefficient of size ≫M/(qL). This uses no phases.

Now delete the exact low total raw conductor sector
    (qL)/gcd(n,qL) ≤ H_pair,   H_pair=C_* M A²
for any fixed positive constant C_*. This is the valid pair cutoff of the reviewed joint anchor reduction. Its absolute coefficient mass is at most
    X^ε (M+H_pair)/(qL) ≪ X^ε M/Q
on these prime pairs, by ordinary Fourier lattice sampling for each divisor of qL. Since M/Q has a fixed power decay on the above family, taking sufficiently small ε shows that its deleted mass is o(1). Consequently the HIGH-TOTAL raw conductor sector alone retains absolute coefficient mass ≫1 per pair label. Summing this over (1) gives
    Σ_{diff labels} Σ_{n high-total} |(M/(qL)) w_hat(nM/(qL))|
      ≫ A²M/log² A,
still power larger than the actual pair target.

Moreover on the above near-symmetric family with small enough δ, the high-total condition e_q e_L>C_* M A² implies e_q>c M and e_L>c M A²/Q, which exceed max(B,C) and A, respectively, by fixed powers (e_L/A≈ AM/Q). Thus the q raw conductor cannot be supported on just one of the coprime factors b,c, and the L raw conductor cannot be supported on just one of the distinct prime labels. The obstruction persists with BOTH q factors and BOTH local labels present in every high raw mode on this family. Actual modular phase numerators can still cancel raw exponents; no assertion of four actual unit conductors is made. Further signed cancellation/information is indispensable.

This says precisely that an estimate using only the enlarged actual necessary difference population, absolute values of the exact full-window high Fourier coefficients, and the raw denominator support cannot meet the desired S2 bound. It says nothing against a signed full-anchor correlation theorem.

## 3. Pair L-only dual cycle (separate route diagnostic)

The reviewed coprime composite R7 dual lift transform has a direct pair counterpart. Let pairwise coprime a1=R,a2=E, L=R E, with gcd(n,E)=1. Exact pair congruence gives a unit q residue mod L. For q=q0+L z, generalized δ=δ0+R U z mod L with U≡t/R mod E, a unit; choose its lift U≡t/R mod E² and q0≡U^{-1} mod E² while preserving q0 mod R. Then d12(q0)≡R^{-1} mod E, so δ0≡R^{-1} mod E, δ0≡0 mod R. The E² stationary inverse lift is unique in its imposed residue (linear lift), with exact dual phase
    e_{E²}(Rbar[kl/(nU)+n+E(k+l)])
on support kl≡n² U mod E, after extracting the exact fixed unit e_L(−nδ0)=e_{E²}(−n Rbar E δ0), and prefactor 1/L² times the ordinary anchor-R complete inverse sum. This follows from the previously checked transform by replacing its S=a2+a3 with S=1 (or direct inverse-lift expansion). Independent Geometry review PASS of §§1–2 and confirmed this phase with its extracted unit; it has no effect on the absolute cycle.
Lifting k,l by multiples of E gives two linear frequencies with CRT numerators r',s' units modulo L satisfying r's'≡q0 mod L, bijectively as in the three-label formula. For a smooth unmasked physical weight, absolute values after the exact dual lift sums give O(X^ε(1+Q/L)) per fixed a_i,t,n, the same as the original positive q progression/divisor count. No further per-label gain comes from this particular dual-lift absolute argument. In the full qL anchor the additional q-side phase and shared s factor are genuinely coupled and cannot be inserted as arbitrary smooth weights. This is a route-cycle obstruction, not a proof that other signed transformations cannot work.

## 4. The obstruction survives the stronger direct light-fiber transfer

Arithmetic's independently reviewed direct light-fiber pair reduction supersedes the earlier K-lift target: it suffices to show actual low distinct pairs L₂(G)≪X^ε X^(2/3)/Q, the heavy fibers being handled by the previous Codex26 argument. Its joint qL anchor low cutoff is H_dir≈X^(2/3)/M. On the same genuinely live corner family v(1/3+δ) with sufficiently small fixed 0<δ<2/105, Q=X^(2/7) and M=X^(4/21+δ), A=X^(1/7−3δ), the lower bound (1) has exponent
    2α+μ=10/21−5δ
whereas the direct actual-pair target has exponent 8/21. The gap 2/21−5δ is positive. Also H_dir/(qL)≈X^(−2/21+5δ)→0 on the coprime prime label pairs; the absolute coefficient mass of the deleted direct low-total sector is still negligible, by the same divisor-frequency bound. Thus the remaining high-total absolute mass still exceeds the NEW direct target by a power. This persists while both raw q factors and both local excess labels are required, exactly as in Arithmetic's uniform high-support criterion.

This confirms the structural barrier is not an artifact of the unnecessarily strong earlier pair-to-triple K loss. It remains a barrier only to absolute methods, not to the actual signed high-total average or a proof of 1/3.


Independent mathematical audit completed, including §§1–2 and exact phase extraction in §3; the direct-target extension uses the reviewed C3-448 threshold. This is a relaxed necessary-data/absolute-method obstruction, not an actual full pair lower bound or impossibility of cancellation.
