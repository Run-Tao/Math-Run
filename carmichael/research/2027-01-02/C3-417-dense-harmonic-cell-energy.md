# C3-417 — Dense arithmetic harmonic envelopes in reciprocal unit cells
Independently reviewed, January 2, 2027. Local energy estimates for all reduced numerators and conductors occurring in the exact short-factor expansion of the signed smooth radical stationary main (C3-405 / Codex23). They do not bound the global sums across reciprocal cell carriers. In particular no generic C3(X) endpoint claim.

Notation: A,N,K as before, D=1/rho, X0=A²N. At highest exact balance, A=K³,N=K⁴,D=1. For the actual adjacent high rays, y=N/A≫D by a fixed power, and A²/N≫1 by a fixed power. All heights polynomial, all compact positive dyads fixed up to constants. Let ℱ be all reduced fractions α in [0,1), denominator d(α)≤C K, including 0 as denominator 1. A short-factor expansion groups r/k at α with coefficients of absolute derivative in t of order j bounded by O_j(D^j/d(α)), since there are O(K/d) allowable k and each initial coefficient is O(1/K). Joint coefficients of two harmonics have O_j(D^j/(d(α)d(β))) bounds, even when not products, by applying the count to both coordinates. For vector coefficients the same statements in Euclidean norm suffice. The estimates below hold for any coefficients with these bounds, smooth compact in t on fixed interval. They are thus no-mask estimates for the entire actual harmonic envelope at the appropriate stage. In actual Poisson the common X0 factor may have a fixed nonzero numerical multiplier or use t=τ²; a fixed smooth reparametrization does not change the proof.

## 1. Elementary weighted exact additive counting

Write w(α)=1/d(α). For signed four-variable additive sums, define E(h)=Σ_{α_i in ℱ, |α₁+α₂−α₃−α₄|≤h} ∏w(α_i). Then
 E(h)≪_ε X^ε(1+K⁴ h).
Indeed freeze denominators d_i≤CK and enlarge each numerator list to all residues mod d_i. With L=lcm(d_i), the map from the product cyclic groups to Z/LZ by the signed sum is onto and has ∏ d_i/L preimages per atom. Modulo 1 there are O(1+hL) possible atoms for h≤1; for larger h use total mass. After weights the bound per tuple is O(1/L+h). Sum 1/L by at most τ(L)^4 denominator choices per L≤C⁴K⁴ and the elementary divisor bound. Summing h gives hK⁴. Independently, for the weighted difference measure μ(a)=Σ_{α−α′=a}w(α)w(α′), each atom with reduced denominator s≤C²K² has mass ≪X^ε/s, by the same cyclic image formula and summing lcm multiples of s. Real a∈[-1,1] may be reduced mod 1 only for this upper estimate. Hence μ(0)≪X^ε, each nonzero a has |a|≳K^-2, and total mass in |a|~q (q≳K^-2) is ≪X^ε K² q, by summing 1/s over O(1+qs) possible numerators.

## 2. One-cell signed fourth averaged over the actual integer cell label

For u~A positive integer put
 E_u(t)=Σ_{α∈ℱ} c(u,α;t) e(X0 t[(u−α)^−1−u^−1]).
Then ∑_{u~A}∫|E_u(t)|⁴ dt ≪X^ε A(1+DK⁴/N).
To prove, expand fourth and integrate by parts in t (insert a smooth nonnegative compact cutoff at least one on target interval if needed). This yields arbitrary rapid decay when
 |F_u(α₁)+F_u(α₂)−F_u(α₃)−F_u(α₄)|>2^j D/N,
 where F_u(α)=u²[(u−α)^−1−u^−1]=α+α²/u+O(A^-2), uniformly (also adjusting tolerance by fixed scale factors u²/A²). Since A²/N≫1, the error is smaller than δ=D/N. For each shell tolerance δ'=2^jδ write R=α₁+α₂−α₃−α₄ and Q=α₁²+α₂²−α₃²−α₄². If |Q|≤C Aδ', near matching forces |R|≲δ', and §1 directly bounds weighted mass by X^ε(1+K⁴δ'). If |Q|~q>Aδ', then |R|≲q/A, and the derivative in u of R+Q/u is of magnitude ≍q/A² with fixed sign. Thus among u~A the interval of matching integer u has O(1+A²δ'/q) entries. Since A²δ'≫1 and q≲1, normalize by A and bound it by O(Aδ'/q). Multiply by §1's E(Cq/A), giving ≪X^ε(1+K⁴δ'). Sum logarithmically many q dyads and all rapid δ' shells. If δ'≫1 trivial total also fits. Inner products in vector fourth expansions obey the same derivative bound by Cauchy. No assumption on u-derivatives of harmonic coefficients is required.

## 3. Joint two-cell signed energy, averaged over both actual integer cell labels

For u,v~A positive integers put
 E_{u,v}(t)=Σ_{α,β∈ℱ} c(u,v,α,β;t) e(X0 t[((u−α)^−1−u^−1) −((v−β)^−1−v^−1)]).
Here c is any genuinely smooth compact t coefficient (possibly vector) with the stated joint derivative majorants. Then
  Σ_{u,v~A} ∫ ||E_{u,v}(t)||² dt
  ≪_ε X^ε A² [1 + DK⁴/N + K⁴/A^(4/3)].              (1)
This includes all harmonics, in particular the dense high numerator, high conductor region not covered by individual fibre mass arguments. At balance the normalized bound is diagonal-sized.

Proof. Expand each squared norm, integrate in t, and take weighted dyadic shells with tolerances δ=2^j D/N and arbitrary rapid decay. Set a=α−α′, b=β−β′, with the weights of §1. We have to count with those weights the labels satisfying
  A² | a/[(u−α)(u−α′)] − b/[(v−β)(v−β′)] | ≤ δ.       (2)
All denominators are positive comparable to A². If one difference vanishes, or their signs are different, or max(|a|,|b|)≲δ, (2) can only occur with both absolute differences O(δ) in the first two cases. The weighted mass there is ≪X^ε(1+K²δ)², which is ≤X^ε(1+K⁴δ) for δ≤1; δ≥1 is trivial using total weighted mass. In all other nonempty configurations a,b have the same sign and comparable absolute values q≫δ; change both signs if necessary. There are logarithmically many q dyads, nonzero q≳K^-2.

Write μ=(α+α′)/2, ν=(β+β′)/2. Exact equality in (2) has the unique positive comparable real solution
   (v−ν)² = (b/a)(u−μ)² + b(b−a)/4.
It is within O(q²/A) of v=ν+c(u−μ), c=sqrt(b/a)~1. Monotonicity in v on enlarged positive comparable range and (2) allow actual v within O(Aδ/q) of the exact center. Since A²δ≫1, the quadratic correction is smaller, so in all there is a strip
   |v−c u−ν+cμ| ≲ η,      η=Aδ/q.
The shifts ν,cμ may depend on all four harmonics; all strip-counting below is uniform in the offset. If η≫1, trivial strip count O(Aη) suffices. Otherwise use Dirichlet approximation to choose coprime positive p,r with r≤C A, p~r, |c−p/r|≤C/(r A) (adjust fixed A threshold by rounding). The approximation error in c u on the whole interval is O(1/r). Each residue u mod r has O(1+A/r) entries, and there are O(1+rη) eligible residues because p is invertible mod r. Allowing O(1) integer v per u yields strip count O(Aη+A/r), also for r comparable to A.

The main Aη term after division by A² and summing all a,b~q is ≪X^ε (δ/q)(K²q)² = X^ε δ K⁴ q. For the error term choose R0=A^(1/3). If r≥R0, normalized error cost is at most X^ε K⁴ q²/(A R0) by the total dyad mass. For r≤R0 we need an exact arithmetic ratio estimate, in place of removing all shifts positively. For each fixed coprime p,r~r, the near-slope condition implies
   |r² b−p² a| ≲ q r/A.
We claim the weighted (a,b) mass with this condition is ≤ X^ε(1+q r K⁴/A). Write a=m/d,b=n/e in reduced positive form, d,e≤C²K². By §1 weight bound μ(a) μ(b) ≪X^ε/(d e), so suffice to enlarge numerator choices m,n in positive q-dyads. Let d0=gcd(d,e), d'=d/d0,e'=e/d0, L=lcm(d,e). The residual integer r² d' n−p² e' m is a multiple of g=gcd(r² d',p² e'), and its absolute value is O(q r L/A). Exact elementary prime factor comparison gives
  g=gcd(d',p²)gcd(e',r²)
because gcd(d',e')=gcd(p,r)=1. Therefore there are O(1+q r L/(A g)) residual values. For fixed residual the linear integral solutions lie on an affine lattice of increments r²d'/g in m, p²e'/g in n; at most O(1+q d0 g/r²) solutions. Multiplying these bounds and 1/(de) gives four summands
  1/(de),     q g/(r² L),      q r/(A d0 g),      q²/(A r).
Their sums have precisely the asserted bound. For the second use
 Σ_{d0,d',e'} g/(d0 d'e') ≪ X^ε,
after dropping coprimality, summing d0 harmonically and using Σ_{n≤C²K²} gcd(n,p²)/n≪τ(p²)log(2K) (and correspondingly r²); this follows by expanding gcd via divisors. For the third discard d0g≥1 so Σ ≤C q r K⁴/A; the fourth is ≤C q rK⁴/A since q is bounded and r≥1. The first sums harmonically. This proof includes rational c and exactly zero residuals, with no least denominator assumption on the combined sum. The offset remains irrelevant.

There are O(r) possible p∼r. Sum the normalized strip error 1/(A r) over all 1≤r≤R0 and their rationals, paying at most
  X^ε/A · Σ_{r≤R0} [1+q rK⁴/A]
  ≪ X^ε(R0/A + q K⁴ R0²/A²).
The large-r and small-r errors are thus ≪X^ε(1+K⁴/A^(4/3)), with R0=A^(1/3), uniformly in all dyads. Sum positive dyadic q and δ shells with rapid decay. This proves (1).

The proof crucially uses differences of the actual harmonics; it does not estimate an arbitrary density on the whole real [0,1]². In particular it charges exact rational slope coincidences by an explicit finite divisor calculation, and does not replace the average over integer u,v by a continuous integral. Actual coefficient smoothness in t alone is enough; no cross-cell derivative hypothesis is needed.

## 4. Scope and remaining issue

At fixed reciprocal cell u and v the product endpoint Poisson action has carrier e(X0t(1/u−1/v)); the envelope above removes exactly that carrier. The original full signed sum contains SUMS of these carriers times their envelopes, with ordinary reciprocal carriers too. Estimate (1) controls the diagonal sum of cell envelope energies, NOT the norm of the full carrier sum or its mixed pairing with the ordinary sum. Cross terms (u,v)≠(u′,v′) in the full squared norm have additional exact coarse reciprocal phase, not accounted for by (2). In particular there is no free Parseval in cell indices and no orthogonality asserted. A physical content-only primitive mask should first be put through the previously audited Möbius reduction; these statements as written do NOT assume or supply the corresponding all-d bound. This is a dense harmonic result uniform on actual smooth unmasked envelopes and a possible ingredient toward generic cross-cell cancellation, not an endpoint theorem.

Independent audit requested.
## 5. Why the local hypotheses alone cannot control coherent carrier sums
This diagnostic concerns the coefficient class of §§2–3, NOT the actual smooth coefficients, which have important additional regularity across cells. Choose t0 inside a compact positive t band and a nonnegative triangle of fixed small radius centered at t0 inside the band. Keep u,v in separated compact A intervals, and choose harmonics α=r/k, β=s/l with actual coprime k,l~K, (r,k)=(s,l)=1, with r/k and s/l in fixed disjoint interior subintervals such that their difference stays away from integers. The reduced additive difference has denominator kl~K² and centered numerator of size ~K². Uniform interval inclusion-exclusion gives ≫X^-ε K² coprime k,l pairs, and ≫X^-ε K numerator choices on each interval, since phi(k)/k and divisor counts are subpower. Thus there are ≫X^-ε A² K⁴ such distinct labelled positive atoms, each weighted 1/(kl)~K^-2. The mass is ≫X^-ε A² K². Let the artificial joint coefficient be this nonnegative weight times e(−t0 X0[(u−α)^−1−(v−β)^−1]). It is constant in t on the positive band (or multiplied by a fixed compact smooth cutoff equal to one on that triangle), and satisfies all the local coefficient majorants. For the full carrier sum the phases translate exactly to t−t0. The frequency range has length O(A N). Partition into O(AN) bins of fixed sufficiently small width. With the positive squared-sinc Fourier transform of the triangle the integral of the global squared norm is bounded below by a positive constant times the sum of squared bin masses, hence by Cauchy at least X^-ε (A²K²)²/(AN) = X^-ε A³K⁴/N. This is K⁹ at exact balance, compared with A²=K⁶ on the normalized reciprocal side. This obstruction to deducing global carrier estimates from local t-smooth/size bounds holds entirely in large conductor, large numerator harmonic differences. The artificial endpoint phases violate the extra across-cell/shift normalized smoothness of the *actual* stationary amplitudes; do NOT infer a lower bound for the actual coefficient, actual signed mixed covariance or C3(X). The proof here is diagnostic, not a new global result.
An additional positive mixed spacing diagnostic: for the same selected product dual frequency pairs R=(u−α)^−1−(v−β)^−1 in a fixed interior nonzero 1/A interval, consider ordinary shifted labels p−θ,q−φ with independent artificial θ,φ uniform [0,1], and p,q fixed comparable positive enlarged separated intervals. For each product frequency R restrict the ordinary q−φ to a small A interval, on which the equation 1/(p−θ)−1/(q−φ)=R has p−θ in the interior of its interval. The sum over p,q and integral over θ,φ is an exact continuous coarea strip, of measure ≫A·A²/X0=A/N at tolerance 1/X0, since the derivative in p−θ is ≍A^-2. Summing true product atom masses gives an average positive weighted mixed near count ≫X^-ε A³K²/N, at balance K⁷ instead of target A²=K⁶. Some [0,1] shifts attain this. Actual far ordinary shifts are much smaller, O(X^ε/N), so this rules out only a stronger uniform-in-all-shifts positive spacing claim; not an actual tiny-shift count or signed lower bound.

Independent audit update: the Review agent reports FULL PASS for §§1–3, confirms the exact gcd and integer strip count, and confirms all statements are local carrier-removed energies. Audit for these §5 diagnostics requested; internal review only.

Final audit update: Review agent FULL PASS also for §5 both artificial diagnostics. The true far ordinary shift size O(X^ε/N) is quoted at exact balance; on skew rays it is O(rho^-1 X^ζ/N). The dense artificial counting lower is NOT asserted for these true shifts.

Root review: PASS for exact cyclic additive mass, integer-cell averages and both artificial diagnostics in their limited coefficient classes. In particular no free cross-cell Parseval is assumed; the artificial phase and arbitrary shifted-label countermodels are not genuine C3 weights or a signed lower bound for the actual covariance.
