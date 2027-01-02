# Diagonal two-parameter root fourth with genuine reciprocal modulation
January 2, 2027. Balance A=K³,N=AK=K⁴. Reviewed elementary spacing theorem, relevant to exact smooth reciprocal cell Poisson and its diagonal-subtracted Gram. It is an actual two-parameter averaged estimate, NOT a bound at fixed reciprocal modulation η=0 and not a generic reciprocal CD or product mixed endpoint.

Let e(t)=exp(2π i t). On fixed comparable compact positive s intervals and bounded real η intervals put
 S_η(s)=Σ_{m∼N} a_m e(A√N s(2√m+η/√m)),
with divisor-bounded actual product coefficients |a_m|≲X^ε (or any coefficients with this bound). Smooth nonnegative compact integration weights in s,η. Allow joint pair coefficients with the same bound, independent of s,η or having uniform fixed derivative budgets. Factors 2 are immaterial. We prove
  ∫∫ W(s,η)|S_η(s)|⁴ ds dη ≲X^ε N².                 (1)
More specifically the pair sum retaining positive gap L=N e₀ (use e₀ for gap ratio, to avoid confusing exponential notation) has squared average ≲X^ε NL on e₀≥1/K, even generic far gaps. For small gaps the established one-coordinate C3-394 pair count suffices at N² scale.

## 1. Two-coordinate spacing, positive comparable gaps

For two ordered pairs (m1,m2),(m3,m4) with positive gaps ≈L and endpoints ≈N, let δ₁=√m1−√m2, δ₂=√m3−√m4, κ₁=1/√m1−1/√m2=−δ₁/(√m1√m2), κ₂ analogously. The change σ=sη, s=s leaves compact smooth weights with s bounded away from zero. Fourier decay in both coordinates yields rapid product decay unless
 |δ₁−δ₂|≲Q/(A√N), |κ₁−κ₂|≲Q/(A√N)            (2)
on dyadic tolerance shells Q≥1; constants 2 absorbed. No positivity assumption about the Fourier transform needed for this upper bound. Sufficiently large Q (e.g. ≥c A) are discarded by rapid decay against polynomial label counts, using enough integrations; below this we may take Q/A sufficiently small fixed constant, and transition at constant ×A also negligible. We prove a polynomial-Q bound for the near count.

As δ_i≈√N e₀, P_i=√m_{2i−1}√m_{2i}≈N, the identity κ_i=−δ_i/P_i and (2) imply
  |P₁−P₂|≲ QN/(A e₀)=QK/e₀.
Since P₁=m2+δ₁√m2, P₂=m4+δ₂√m4 and derivative of v+δ₁√v comparable 1 on comparable positive range, (2) implies
  |m4−m2|≲ QK/e₀.
Write m2=n,m4=n+h. δ equality within tolerance forces m3 within O(Q/A) of (√(n+h)+δ₁)^2 by squaring on positive compact ranges. On Q/A small there are O(1) m3 possibilities and the latter center must be O(Q/A)-close to an integer. If h=0, this means m3=m1 up to O(1), counting O(NL). If h nonzero, subtract the integer m1+h from the center. The necessary condition is
  || 2(√m1−√n)(√(n+h)−√n) || ≲ Q/A.             (3)
For fixed n,h, the expression as function of real m1 in its dyad gap interval length O(L) has monotone derivative of fixed sign, magnitude ≍ |h|/N (since n,n+h,m1 comparable positive). Its range length O(e₀|h|). Each integer level contributes a preimage interval of length O(QN/(A |h|))=O(QK/|h|), so at most
  O((1+e₀|h|)(1+QK/|h|))
possible integer m1. Summing n=O(N) and both signs 1≤|h|≲QK/e₀ (enlarging beyond actual H only increases the formula) gives
  E_two ≪ X^ε [NL + N Q² K²/e₀].
Indeed Σ1 term QK/e₀, Σe₀|h| term Q²K²/e₀, ΣQK/|h| term QK log X, Σe₀QK term Q²K². This bound is diagonal O(X^ε Q² NL) whenever e₀≥1/K, because K²/(N e₀²)≤1. Actual factorization labels incur only divisor multiplicity. Dyadic Q rapid decay sums the bound. This is a positive two-coordinate estimate after the true η integration; no claimed cancellation in a fixed η mode.

## 2. Assemble averaged fourth on all gaps

For e₀≤1/K, the previously reviewed C3-394 direct global positive root pair-spacing estimate with R=A already gives at most X^ε N² near-count at normalized δ tolerance 1/(A√N) on these gap dyads (here L≤A and √A L^(7/2)/N≤A⁴/N=N² at A=K³,N=K⁴); it only improves to impose the second coordinate. Enlarged δ shells with Q multiply bounds by at most fixed powers, rapid decay suffices. Zero gap terms contribute squared mass≪X^ε N². Negative gaps by conjugate orientation; for square of S, decompose the pair expansion into positive and negative smooth gap dyads and exact zero gap, triangle in averaged L², logarithmic losses. By §1 all larger gap dyads have norm squared ≪NL≤N²; smaller dyads same. This proves (1).

The result also extends to mixed two independent bounded reciprocal modulations if desired: for S_{η1}(s) conj(S_{η2}(s)), independent η1,η2 integrations impose separately inverse-root near relations m1,m3 and m2,m4 at tolerance 1/(A√N), giving individual shifts O(K); the same elementary derivative (3) count or small-gap estimate completes. This extension has the same averaged (not pointwise) nature.

## 3. Connection and exact limitation

For the actual smooth reciprocal cell f_n of C3-427, perform Poisson in r (integer fractional numerator with denominator b) at fixed n,b. The exact positive central m=−bℓ label is a true product of short factor b and long integer −ℓ. Phase t/(n+θ)+mθ has θ_* =sqrt(t/m)−n, stationary parameter K, action 2√(tm)−mn with mn integer. Thus
 f_n(T0 s²) ≈ K^-1/2 Σ_{m=bℓ} smooth_weight·χ(A√N s/√m−n) e(2A√N s√m),
with finite smooth stationary expansions and negligible errors. Uniform derivatives in s cost A due to moving width-K product window. This preserves actual b and its quotient; grouped m weights may be divisor-only. The χ matching in cell Gram K(s,s′)=Σ_n f_n(s)conj f_n(s′) introduces, when Fourier-expanded in the difference of the two fractional cell arguments, exactly continuous modulations multiplying s/√m and s′/√m′. This is the natural reason to examine (1), not an artificial time shift designed to center at zero.

However (1) is an averaged diagonal estimate in a genuinely additional parameter and DOES NOT imply the required fixed η root fourth, including η=0. One cannot introduce this η independently into the native forward/reverse CD recurrence if it is not an actual variable of that chart. In the exact TT* Gram of distant cell pairs, the extra modulations occur in coupled s,s′ kernel, not freely averaged in the original single-time moment; a trace bound obtained from averaged (1) does not automatically bound the spectral norm. Thus (1) is a possible ingredient for a future genuine operator contraction, not one by itself. The exact twist-family transfer below has been separately audited.


## Part II. Exact smooth cell-twist average and signed affine-index contractions
January 2, 2027. Reviewed structural extension of C3-427 using the two-coordinate reciprocal-root modulation estimate above. Balance A=K³,N=AK,T0=A²N. Actual raw reciprocal comb, fixed compact smooth normalized label weights; no arbitrary artificial phases across n. This does not give pointwise η=0 or generic four-distinct endpoint. 

## 1. Exact cell Poisson with smooth global coefficients

Recall C3-427's actual reciprocal cells
 f_n(t)=(1/K)Σ_{b~K,r} w(b/K,(bn+r)/(AK)) χ(r/b) e(t/(n+r/b)),
where χ fixed compact smooth with Σ_n χ(Y−n)=1. Write t=T0 s², s in fixed compact positive intervals. For fixed physical b,n, Poisson on r/b lattice:
 (b/K) Σ_{ℓ∈Z}∫ w(b/K,b(n+θ)/(AK)) χ(θ) e(t/(n+θ)−bℓθ) dθ.
Central ℓ<0, m=−bℓ≈N, exact θ*=Y−n with Y=√(t/m)=A√N s/√m. Normalized stationary parameter K (second derivative in θ ≈K, higher derivatives bounded at that scale), signature fixed, exact action 2√(tm)−mn≡2√(tm). Smooth stationary expansion through sufficiently many fixed orders gives finite sums of
  K^-1/2 K^-j Σ_{m=bℓ′} a_{jr}(b/K,m/N,s) χ^{(r)}(Y−n) e(2A√N s√m)             (2)
in f_n, with r bounded per j and all a_{jr} smooth, bounded derivatives of any fixed order in the displayed normalized coordinates. The factor b/K and normalized curvature are included in a_{jr}. To check the decisive lack of n-dependence: all phase derivatives at stationarity depend on n+θ*=Y, not n, and derivatives of original w depend only on b(n+θ*)/(AK)= (b/K)s√(N/m); product-rule derivatives of χ evaluated θ*=Y−n are precisely the displayed χ^{(r)} factors. Thus every stationary symbol separates this way, including finite higher terms; no derivative claim of smoothness in integer grouped product weights. Uniform smooth extension by zero at stationary support is inherited from χ; noncentral dual tails summable by ordinary nonstationary integration. Sufficiently long expansions make total remainder after O(A) cells and polynomially many labels power-small uniformly in s. No need to differentiate remainder in s for the L4 assertion; true raw b,m symbol derivative bounds are explicit. This argument is only for actual smooth weights; arbitrary label modulations would break the n-independent separation.

## 2. Cell twist converts exactly to reciprocal root modulation average

Define D_η(s)=Σ_n e(nη) f_n(T0 s²), η∈[0,1]. This is not an additional free variable in actual D₀; it is a precisely defined twist. Poisson/Fourier series of the fixed smooth χ^{(r)} gives the exact identity
 Σ_n e(nη) χ^{(r)}(Y−n)
    = Σ_{p∈Z} χ̂^{(r)}(p+η) e((p+η)Y).
Indeed factor e(ηY) and periodize χ^{(r)}(u)e(−ηu). All Fourier coefficients decay rapidly uniformly in η∈[0,1], including stationary correction derivatives of χ. Inserting into the finite expansion (2), D_η is K^-1/2 times a rapidly converging sum over p and finite j,r of χ̂^{(r)}(p+η)K^-j S_{p+η}^{j,r}(s), plus negligible remainder, where
 S_γ^{j,r}(s)=Σ_{m=bℓ′} a_{jr}(b/K,m/N,s) e(A√N s[2√m+γ/√m]).
Group true factor labels if desired with divisor multiplicity; s-derivatives remain bounded up to X^ε after grouping, exactly sufficient for the two-coordinate estimate. There is no arbitrary dependence on η in those a coefficients.

The averaged spacing theorem for reciprocal modulation applies on each unit interval γ=p+[0,1], with at most fixed polynomial loss in (1+|p|). Indeed in its s,σ=s(γ−p) transform the necessary inequalities become |Δκ|≲Q/(A√N), |2Δδ+p Δκ|≲Q/(A√N), hence |Δδ|≲(1+|p|)Q/(A√N). The same count with enlarged tolerance multiplier gives polynomial loss, and very large shifts/tails can simply use trivial polynomial bound against Schwartz p decay. This check avoids claiming uniform pointwise bounds in η or p. Minkowski in L4(s,η) and rapid decay of χ̂ then yield from the independently checked averaged spacing input
  ∫₀¹∫ W(s)|D_η(s)|⁴ ds dη ≪_ε X^ε K^-2 N² = X^ε A².             (3)
Any fixed compact positive W(s) is allowed; choose nonnegative. Different actual smooth w in each factor can be handled separately by the same estimate and Hölder. No actual D₀ bound follows simply from averaging η.

## 3. Genuine signed affine-index contraction

Let M=∫ W|D_0|⁴, and M_*=A²+M (or maximum over the involved smooth weights for mixed products). For any prescribed integer coefficients c₁,c₂,c₃,c₄ with at least two nonzero, and any integer h, consider the signed fourth expansion restricted to the affine cell-index relation
 c₁ n₁+c₂ n₂+c₃ n₃+c₄ n₄=h.
Here sign of each c_i chosen directly, independent of whether its factor is conjugated. Impose this equality exactly via ∫₀¹e(η(Σ c_i n_i−h))dη. The four signed sums become D_{±c_iη} or their conjugates (sign adjusted for conjugation). If c_i≠0, η→c_iη modulo1 preserves Lebesgue measure, so their L4 average in (s,η) is bounded by (3), regardless of integer magnitude. For c_i=0, use actual unaveraged unknown M. Hölder therefore yields the genuine signed affine-sector bound
  ≪ X^ε (A²)^{r/4} M_*^{(4−r)/4},     r=#{i:c_i≠0}.
In particular r=4 costs A²; r=3 costs A^(3/2) M_*^(1/4), a true exponent contraction on those restricted terms; r=2 costs A√M_*. For c=(1,1,−1,−1), this is the uniform bound on each fixed additive imbalance h, equivalently the Fourier coefficient of the nonnegative twisted fourth integral in (3).

These sectors may moreover require all four cell indices distinct. Subtract repeated-index equality patterns by the exact inclusion-exclusion used in C3-427 (do not drop signed unrestricted singleton in triple patterns). At any fixed η, a prescribed equality between two positions yields a grouped sum bounded pointwise by Σ_n |f_n(s)|² (or mixed versions), times remaining two unrestricted signed D_{±c_iη}. Integrate (s,η) by Hölder: grouped square-function L² bound ≪X^ε A from C3-427, each remaining nonzero coefficient L4 ≤A^1/2, zero coefficient L4 ≤M_*^1/4. Number of zeros among remaining positions cannot exceed total 4−r, so this is bounded by the same stated affine-sector estimate (use M_*≥A²). For intersections with pair-pair or all-equal pattern, use C3-427 square-function squared bound A². For triple+singleton retain singleton D twist; magnitude ≤(Σ |f_n|²)^{3/2}|D|, integrated gives A^(3/2) times singleton L4, also within the bound for r≥2. Phases e(η Σ c_i n_i) on grouped equality do not alter their absolute pointwise bounds. Thus a true signed contraction for fixed affine-index sectors, including four distinct cells, follows from the genuine smooth cell Poisson structure.

## 4. Limitation and scale of remaining interaction

The actual generic four-distinct reciprocal near condition is nonlinear in n_i and fractional labels; it is not shown contained in subpower many such affine hyperplanes. Even c=(1,1,−1,−1) leaves O(A) possible additive imbalances h. Summing their individual A² bounds absolutely gives A³, exactly the known density loss, not a full contraction. Local linearization of reciprocal carriers introduces coefficients A²/n_i² of high denominators, and a typical integer rational approximation gives large width/h multiplicity; no generic sparse affine decomposition established. The twisted diagonal bound (3) does not imply pointwise D₀ or an independent averaged CD in a chart where η is not present. This is an actual structured distinct-cell contraction, not a global squeeze.

All statements need the original across-label smooth stationary symbols. The artificial phase obstruction from the separate diagnostic violates this hypothesis and hence does not contradict (3). 


**Independent mathematical audit: both parts PASS at balance, within stated smooth actual coefficient scopes.** The two-coordinate spacing and derivative-level count, true product labels, actual cell-Poisson stationary symbol separation, exact twist Fourier identity and Schwartz polynomial shift costs, mixed Hölder/affine equality and repeated-index inclusion-exclusion were independently verified. The affine-sector contraction applies only to a specified integer relation, including the distinct-cell portion. No sparse covering of generic nonlinear near tuples, no fixed η=0 or full CD/global endpoint. Internal AI audit, not external human review.
