# Gap-retained product-pair L² and actual top small-gap skew sectors
January 1, 2027. Independent extension of the actual continuous-gap transfer (base note already audited). Retaining the product gap cutoff instead of separating it into two independent L4 factors improves the diagonal term N² to NL in the gap-mode average. This reaches the highest product scale on a genuine small-gap adjacent sector, not only exact balance. Generic medium/large gap remains open. Independent mathematical cross-check completed.

## 1. True separated product pair and finite-mode averaging
Use exactly the C3-377 global base-gap self-dual chart, with N=U_outer K, e₀=G/A, L=Ne₀≫1, D=ρ^{-1}. High range N/A≫D X^ζ, 1≤G and e₀≲1. The linear root phase is A√N τ(√N₃−√N₄−√N₁+√N₂). As verified in C3-377, the seven-variable normalized weight has bounded support and size; first-five derivative scale D, final two short-factor scale one. Periodic extension and Parseval give Σ_μ |c_μ|²≪1. Retain first-five indices |μ|≤M=O(D X^ζ), last two O(X^ζ); tails negligible. The fixed one-variable base cutoffs and individual N cutoffs remain. Choose the fixed enlarged Fourier box period P_η for the product gap coordinate larger than twice the diameter of the support of χ(η). This is allowed in the same smooth periodic extension, affecting only fixed constants in frequency normalization and mode counts. The gap-mode phase is e(μ_η (n₁−n₂)/(P_η L)). The actual positive ordered product differences lie in the support n₁−n₂≈L (fixed compact positive gap interval).

KEEP the product gap cutoff in the pair, and write for each retained tuple of modes
    P_j(τ)=Σ_{n₁,n₂≈N} a_{n₁} b_{n₂} χ((n₁−n₂)/L)
       e(A√N τ(√n₂−√n₁)+μ_ν n₂/N+j(n₁−n₂)/(P_η L)),     (1)
where j=μ_η, and the fixed period in the base mode may be included in μ_ν. The product coefficients contain only true factorization weights and individual cutoffs, as well as their respective fixed short-factor modes; they are X^ε-bounded by the divisor count and do not depend on j. This uses exact retention, not an artificial pulse model. The ordinary pair O_μ(τ) still removes its independently chosen gap cutoff by exact real Fourier inversion as in C3-377. C3-383's shifted reciprocal theorem gives each ordinary factor uniform L4 norm ≪X^ε√N, since each m/N=o(1) in the high range e₀≥1/A. Hence the ordinary pair satisfies ∥O_μ∥₂≪X^ε N after its absolute Schwartz gap integral. The τ mode has modulus one; a fixed nonnegative smooth majorant for the τ interval may be used for all norms. Cauchy in τ followed by Cauchy in the actual coefficient vector gives, before the common amplitude,
    ≪ X^ε N (Σ_μ ∥P_μ∥₂²)^{1/2}.                         (2)
We shall sum (2) over j before removing any gap restriction.

Choose a fixed smooth nonnegative compact W≥1 on [−1,1]. For fixed other six modes, the finite retained j-sum is bounded by Σ_{j∈Z} W(j/M)∥P_j∥₂² because each norm squared is nonnegative. Expanding in the four actual n-labels, τ integration by parts gives (up to constants)
    (1+A√N |(√n₁−√n₂)−(√n₁′−√n₂′)|)^{-J0}.
The discrete j-sum has by ordinary Poisson the kernel
    M Σ_{r∈Z} Ŵ(M[r−(d−d′)/(P_η L)]),
where d=n₁−n₂, d′=n₁′−n₂′. Since both d/L and d′/L lie in the same fixed positive gap support, the period choice guarantees |(d−d′)/(P_η L)|<1/2 uniformly. Thus no nonzero alias can be close to zero. The full kernel is bounded absolutely by
    ≪_{J0} M(1+M|d−d′|/L)^{-J0}.
No continuous-mode fiction or near-alias deletion is used; the discrete period is fixed large enough once, and all terms of its exact Poisson expression are bounded. Coefficient modulations in n₂ remain harmless unit phases in this norm expansion.

## 2. Exact two-coordinate spacing for true positive gap pairs
Let both gaps d,d′≈L in fixed positive comparable intervals, s=n₁+n₂,s′=n₁′+n₂′≈N and e=L/N with 0<e≲1, Ae=G≥1. For widths U≥1,H≥1 suppose
    |(√n₁−√n₂)−(√n₁′−√n₂′)|≪ U/(A√N),
    |d′−d|≪ H.
For U≤cA with a sufficiently small fixed c, the count is
    ≪_ε X^ε [N L (1+U/G)+N H²+U N²H/A].                   (3)
Here all four labels are true positive integers, and no factorization weight is yet used.

Proof: put F=(√n₁−√n₂)²≈L²/N=Ne², F′ similarly, so |F′−F|≪ e U/A (use d,d′≈L and U/(A√N)≲L/√N). The exact identities d²=2Fs−F² and d′²=2F′s′−F′² give, with h=d′−d and g=s′−s,
    d′²−d²=2F g+O(LU/A).                                 (4)
If h=0, (4) implies |g|≪U/(Ae)=U/G. There are O(NL) choices s,d and O(1+U/G) choices g. If h≠0, d+d′≈L implies |d′²−d²|≈L|h|. For U≤cA the error in (4) is smaller than a fixed fraction of this, so |g|≈|h|/e and g≠0. Fix h, then choose d in O(L) ways and g in O(1+|h|/e)≪O(|h|/e) ways. Equation (4) forces F into an interval of length O(LU/(A|g|)). On F≈Ne² the exact function s=(F²+d²)/(2F) has derivative bounded by O(e^{-2}); hence the allowed integer s occupy an interval of length O(NU/(Ae|g|))=O(NU/(A|h|)). Multiplying the three choices for fixed h costs O(N|h|+U N²/A). Sum 0<|h|≪H; each s,d,g,h determines the original four labels uniquely if they have correct parity. This proves (3). The h=0 branch is where keeping the actual gap cutoff improves the diagonal term.

Summing the two kernel decays of §1 in dyadic widths U and R H₀, H₀=max(1,L/M), using (3) for U≤cA gives X^ε times N L + N H₀² + N² H₀/A. Larger U tails are negligible against the polynomial number of labels, since A grows by a power and the τ kernel has arbitrary decay. Restore the X^ε divisor coefficients. Because L≫1 and e≥1/A, the contributions from the +1 in H₀ are absorbed by NL. Thus for fixed remaining modes we obtain
    Σ_{|j|≤M}∥P_j∥₂²
       ≪_ε X^ε M N² [e₀+N e₀²/M²+N e₀/(A M)].          (5)
This bound includes all finite gap shifts: no assertion of a pointwise fourth bound or of independent frequencies.

## 3. Actual normalized result and scope
There are O(M⁴ X^{2ζ}) remaining mode choices. Sum (5), take the square root in (2), and absorb arbitrary small exponent losses. The true mixed-main bound before common amplitude is
    ≪_ε X^ε D^{5/2} N² sqrt(e₀+N e₀²/D²+N e₀/(A D)).   (6)
The C3-339 common amplitude, retained unchanged in C3-377, is (H²/B) A/(ρN), and the target is P A K H ρ^{-1/3}, where H=BKρ². A mixed N² gives normalized relative factor ρ^{-2/3} P′/P (P′=Nρ²). Therefore (6) gives actual ratio
    ≪_ε X^ε ρ^{-19/6}(P′/P) sqrt(e₀+N e₀²/D²+N e₀/(A D)). (7)
This improves only the diagonal 1 to e₀ in the base continuous-gap-modulation theorem; it does not improve the generic larger-gap dense term.

At the highest determinant product scale U_outer≈B and P′/P≲1, N≈BK, D=ρ^{-1}. A sufficient endpoint condition from (7) is
    e₀≲ min(ρ^{13/6}/√N, ρ^{19/3}/K).
(The extra bound e₀≤ρ^{19/3} from its first term is subsumed by the second displayed bound since K≥1.) On adjacent rays X=T²¹, A=T^{3−δ}, B=T³, K=T^{1+4δ/3}, N≈T^{4+4δ/3}, 0≤δ≤.1, the first bound is the stricter, as 2+17δ/6≥1+23δ/3. Hence genuine top-scale gap dyads
    G=A e₀ ≲ T^{1−23δ/6}
are now endpoint-compatible, positive-power width throughout these adjacent δ. At exact balance this agrees with G≲K in the continuous-modulation base theorem; on skew rays it adds the previously missing factor from keeping the diagonal pair count NL. It does not reach general medium/large gaps on the top product scale, and does not modify the global C3 exponent. It also requires the same reviewed smooth dyad and high-range hypotheses as C3-377; no claim for arbitrary masks or product weights.

Independent mathematical cross-check passed the stated exact Fourier transfer.

## 4. Stronger retained-gap spacing by a second derivative (joint refinement: Energy)
Energy observed that fixing the two actual positive gaps before counting s,s′ gives a monotone-curvature fractional-part problem, improving the NH² term of (3). The following proof uses this curvature observation with the alias-free actual product-pair transfer above.

Keep d,d′≈L=Ne, and put k_g=d′−d≠0, J_g=d′²−d²≈L k_g with sign retained (not the original Korselt digit k). With F=(√n₁−√n₂)² and F′ corresponding to the other pair, exact reconstruction is
    s'=(F'²+d'²)/(2F'),   s=(F²+d²)/(2F),   1/F=(s+√(s²−d²))/d².
Because F,F′≈Ne², ∂s′/∂F′=O(e^{-2}), and the root-difference tolerance gives |F′−F|≪eU/A as before for U≤cA, the integer s′ lies within O(η) of
    f(s)=s+[J_g/(2d²)](s+√(s²−d²)),   η=U/(Ae).          (8)
Here the actual s interval is the intersection of fixed comparable ranges for n₁=(s+d)/2 and n₂=(s−d)/2. Thus s²−d²≈N² throughout its convex admissible interval, uniformly even when d≈N; no spurious near-pole domain is used. Different fixed label cutoffs can be enlarged finitely within comparable positive intervals. The exact second derivative is
    f″(s)=−J_g/[2(s²−d²)^{3/2}]≈± e|k_g|/N²,              (9)
constant sign and comparable absolute size λ_g=e|k_g|/N². The s term in (8) is integer-linear and may be removed from exponential phases if desired.

If η is sufficiently small (absorb the fixed tolerance constant), a nonnegative Fejér majorant of the event ||f(s)||≪η has zero frequency O(η) and Fourier support frequencies 1≤|r|≲1/η, coefficients O(η). For example normalize a Fejér kernel of degree ≍1/η on the circle, choosing its main-lobe width wider than the indicated tolerance. The usual second-derivative estimate on the interval of length O(N) yields
    |Σ_s e(r f(s))| ≪ N√(r λ_g)+(r λ_g)^{-1/2}
for positive r, with even negative r handled by conjugation. Thus the number of usable s is
    ≪ Nη+√(e |k_g|/η)+N√(η/(e|k_g|)).                    (10)
Indeed ηΣ_{r≤C/η}√(r e|k_g|) ≪√(e|k_g|/η) and ηΣ_{r≤C/η} N/√(r e|k_g|) ≪N√(η/(e|k_g|)). Each usable s determines O(1) integer s′ because η is small. For η bounded below by a fixed positive constant use the trivial O(N(1+η))=O(Nη) count for ordered s,s′, already permitted by (10). This treats all tolerances and parity only decreases the count.

When k_g=0, exact reconstruction gives |s′−s|≪η, so that branch costs O(NL(1+η)). For H_*≥1, summing (10) over O(L) possible d and 0<|k_g|≪H_* costs
    ≪ L[Nη H_* + √(e/η) H_*^{3/2} + N√(η/e) H_*^{1/2}].  (11)
The trace weight kernels of §1 have H_0=max(1,L/M). If L<M, use instead the earlier bound (3), summed over the dyadic additive-width tails, which gives diagonal NL because L≫1 and e≥1/A; this avoids an unnecessary term from using (11) with H_0=1. If L≥M, take H_*=R H_0 in the additive-width dyadic expansion and substitute H_0=L/M=Ne/M and η=U/(Ae) into (11). Divide by N². The resulting terms at R=1 are
    e U y/M,   √(AN/U) e^{7/2}/M^{3/2},   √(e U y/M),
where y=N/A, and the h=0 branch yields e(1+η)≤(1+U)e since e≥1/A. The R factors are respectively R,R^{3/2},R^{1/2}; U factors are at most U,U^{-1/2},U^{1/2}. They sum with the arbitrary dyadic kernel decay, including U>cA tails as before. Thus the retained pair estimate (5) strengthens to
    Σ_{|j|≤M}∥P_j∥₂² ≪_ε X^ε M N²
       [ e₀+e₀ y/M+√(e₀ y/M)+√(AN)e₀^{7/2}/M^{3/2} ].  (12)
For L<M this displayed estimate still holds by the elementary diagonal e term. No near-rational or endpoint alias is hidden: the Fejér in (10) counts distance to actual integers s′, and the separate Fourier-period argument in §1 handles the physical gap modes without aliases.

The actual coefficient Cauchy and mode count are unchanged. Replacing M by D conservatively, combine with C3-339 normalization to give the normalized ratio
    ≪_ε X^ε ρ^{-19/6}(P′/P)
       sqrt[e₀+e₀ y/D+√(e₀ y/D)+√(AN)e₀^{7/2}/D^{3/2}]. (13)
At balance highest product N≈K⁴,A≈K³,D≈1,y≈K, this is endpoint-compatible whenever e₀≲K^{-1}: each bracketed term O(1), including √(AN)e₀^{7/2}=K^{7/2}e₀^{7/2}. Thus G≲K², larger than the base G≲K and the ordinary two-coordinate vdC spacing result. At an adjacent highest product ray P′/P≲1, require the bracket ≲ρ^{19/3}; sufficient are
    e₀≲ρ^{38/3}/K,
    e₀≲ρ^{29/21}(AN)^{-1/7}.
Indeed e₀ y/D≈K e₀, so both that term and its square root are harmless under the first bound, which also bounds e₀ itself. The second bound follows by raising the last-term inequality to power 2/7: D³ρ^{38/3}=ρ^{29/3}. With AN≈T^{7+δ/3}, the second bound is e₀≲T^{-1−10δ/7}, the first e₀≲T^{-1−14δ}; first dominates for δ≥0. Hence for 0≤δ≤.1 this proves top-scale small/medium gap dyads
    G≲ T^{2−15δ},
uniformly over C₀≳1. Combine with the elementary G≲T^{1−23δ/6} from §3, taking the larger of those two cutoffs (the latter dominates for δ>6/67). This is an independently meaningful enlargement of the already reviewed top small-gap sector, but the full high product contribution still has uncontrolled larger gaps. No global exponent change.

Independent mathematical cross-check passed the finite Fourier period, alias-free positive kernel, coefficient L² budget, exact gap reconstruction and second derivative count, and both endpoint scales. This is a distinct Fourier-mode proof, weaker on skew boxes than C3-394 direct radial transfer; no extra global coverage claimed. Internal AI review only.