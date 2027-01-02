# Averaged Farey-cell square function and the exact scope of an exponent contraction
January 2, 2027. Independently internally audited within the stated smooth reciprocal-comb class. This note tests the requested genuinely iterative contraction in the centered reciprocal comb left by the native radical/reciprocal bootstrap. It proves a diagonal estimate and contraction for repeated *base-denominator cells*, not for the whole four-distinct-cell interaction. The generic CD hypothesis remains open.

## 1. Why the previously proved forward/reverse recursion does not itself contract
At balance in the true native centered transfer, let R_y denote radical energy normalized by N² and R_γ reciprocal-carrier energy normalized by A²K⁴. The exact scalar products in the forward/reverse double sieves give, with increasing fixed derivative orders and permissible fixed band enlargements, the schematic valid bounds
    R_y(high norm) ≪ sqrt(R_y(lower norm) R_γ(lower norm)) + O(1),
    R_γ(high norm) ≪ sqrt(R_γ(lower norm) R_y(lower norm)) + O(1).
These are homogeneous of degree one in the pair of unknown energies. Their exponent vectors have both rows summing to one. Thus if both normalized energies are of size K^β, both right sides are also of scale K^β, and any finite composition preserves that common exponent. The derivative-order recursion only contracts when one side is given a better independent bound—e.g. a true diagonal estimate R_γ≪1 (the open CD) yields R_y≪sqrt(R_y) and closes. Using previously proved positive radical spacing R_y≪K gives the unconditional centered reciprocal bound R_γ≪K, but substituting it back cannot reduce R_y past K. This is a mathematical obstruction to deriving the desired iterative exponent contraction just by cycling those inequalities. It is not a lower bound for the true variance.

## 2. Exact cell partition of the genuine reciprocal comb
Use the genuine balanced short-factor reciprocal list b~K,x~AK with A~K³,N~AK and t~T₀=N A²=A³ K. Actual compact smooth normalized label weight w(b/K,x/(AK)) is arbitrary with fixed derivative seminorms; optional actual fixed separated ratio supports are allowed. The normalized comb is
      D(t)=(1/K) Σ_{b,x} w(...) e(t b/x).
Choose one fixed compact smooth function χ on a bounded real θ interval with Σ_{n∈Z} χ(z−n)=1 for every real z. Partition x/b=n+θ, θ=r/b with integer r=x-bn. This is an exact smooth partition, not an assumed distribution of fractional residues. There are O(A) relevant cells n~A, each
      f_n(t)=(1/K) Σ_{b~K, r∈Z, |r|≤C b}
           w(b/K,(b n+r)/(A K)) χ(r/b) e(t/(n+r/b)).
Then D(t)=Σ_n f_n(t). All actual b,r labels and their multiplicities remain. Positive x/b support ensures n∼A and n+θ positive on enlarged patches. No hard splitting or arbitrary weight depending on t is introduced.

Extract the phase e(t/n) and put α=t/n²~N. The remaining single-cell phase is
     e(−α θ̃),    θ̃=n θ/(n+θ)=θ−θ²/n+O(A^-2),
uniformly for bounded θ. This Taylor is used only to infer spacing of exact phases below, not to replace the exponential. Given n∼A, normalized t integration against a fixed smooth compact positive high cutoff equals normalized α integration on a fixed comparable N dyad, with uniform derivative norms (since t/n² and n∼A). Expanding the fourth moment exactly and using Fourier decay shows it suffices to count indexed θ quadruples, with each θ=r/b, satisfying
      | θ̃₁+θ̃₂−θ̃₃−θ̃₄ | ≤ C 2^j/N .
All coefficients after the 1/K normalization are bounded by O(1/K), so each such indexed tuple costs O(K^-4). Smooth shells give arbitrary rapid decay in j, uniformly in n. Substituting the exact Taylor estimates and multiplying by n yields the necessary relation
      |n Δ₁−Δ₂| ≪ 2^j/K,
where Δ₁=θ₁+θ₂−θ₃−θ₄, Δ₂=θ₁²+θ₂²−θ₃²−θ₄². Here |Δ₂|≲1 and A^-1 is smaller than 1/K. No cancellation or equidistribution of n is assumed.

## 3. The averaged Farey-cell fourth power is diagonal
We use an elementary exact indexed Farey energy bound. Each θ is a rational in a fixed bounded interval with reduced denominator d≤C K; by the original b multiplicity the number of representations is O(K/d), including d=1 integer shifts. For exact additive equality of four such rationals with fixed reduced d₁,d₂,d₃,d₄, let L=[d₁,d₂,d₃,d₄]. The map of numerator residue groups to their signed rational sum mod1 is surjective onto Z/L (by the definition of lcm), so the zero fiber has cardinality ∏d_i/L. Dropping the reduced-numerator masks and allowing O(1) representatives of each residue in the fixed bounded interval only increases the count. Restoring the four b representations thus gives O(K⁴/L) actual indexed tuples per denominator quadruple. Sum over L≤(C K)^4 and its divisor quadruples to obtain O_ε(K⁴ X^ε) by ∑ τ(L)^4/L ≪ X^ε. No citation to a stronger unproved Farey spacing theorem is needed.

Distinct rational pair sums θ_i+θ_j have reduced denominator at most O(K²), so their positive spacing is ≳K^-4. Weighting each sum by its true indexed multiplicity, the elementary close-pair bound is at most O(1+D K⁴) times its exact squared multiplicity sum (each distinct rational has O(1+D K⁴) neighbors, use 2ab≤a²+b²). Consequently the positive indexed quadruple count in any tolerance |Δ₁|≤D satisfies
     ≪ X^ε K⁴(1+D K⁴).
This is an exact rational-list fact, not a presumed density.

Now sum the required spacing count over n∼A. The exact Δ₁=0 quadruples contribute O(X^ε A K⁴). Otherwise Δ₁ has magnitude ≥c K^-4; partition into dyads D=|Δ₁|. The necessary relation above gives D≲(1+2^j/K)/A. For each specific θ quadruple of that dyad, the moving real interval restriction on n is linear with nonzero slope, so admits O(1+2^j/(K D)) actual integer n choices. The Farey close-pair bound on D≥c K^-4 is O(X^ε K⁸ D). Their product is
     O(X^ε [K⁸ D+2^j K⁷]).
Since D≤C(1+2^j/K)/A and A∼K³, the first term is also O(X^ε 2^j A K⁴), and K⁷∼A K⁴. The same trivial inequality covers the very wide dyadic shells, whose weights are rapidly decaying. Sum the O(log X) Δ₁ dyads, add Δ₁=0, divide by K⁴, and sum the original Schwartz shell weights in j. This proves
 \[
   \boxed{\displaystyle
   \sum_{n\sim A}\frac1{T₀}\int W(t/T₀)|f_n(t)|^4\,dt
                    \ll_\epsilon X^\epsilon A .}             \tag{1}
 \]
All n-specific original smooth weights and bounded modulations independent of t inside the cell are permitted (uniformly smooth t/T₀-dependent modulations can also be separated by rapidly decaying Fourier expansion) (the proof bounds indexed tuples positively after exact high-band Fourier decay in t). We have not assumed a uniform individual-cell bound; (1) genuinely averages the integer n slope. The same argument applies to conjugate or other fixed weighted combs.

By pointwise Cauchy over the O(A) cells, (1) gives the diagonal square-function bound
 \[
   \frac1{T₀}\int W(t/T₀)\left(\sum_n|f_n(t)|²\right)^2 dt
                  \ll_\epsilon X^\epsilon A².               \tag{2}
 \]
The kernel W can be any fixed nonnegative smooth cutoff on a comparable high band; band enlargements only change constants.

## 4. A genuine exponent contraction for repeated-base-cell terms, and why it is not the full theorem
For illustration write M=(1/T₀)∫ W|D|⁴ and expand D D conjugate(D) conjugate(D) with the true cell partition. Terms that repeat at least one cell index can be bounded as a signed union at scale
        O_ε(X^ε [A sqrt M + A²]).
Indeed for any prescribed equality between one positive and one conjugate index, sum unrestricted over the other positions first to obtain (Σ_n |f_n|²)|D|². Its integral is bounded by Cauchy and (2), giving A sqrt M. For an equality between two positive positions, the partial sum is (Σ f_n²) conjugate(D)², whose absolute magnitude is bounded by the same expression; analogous conjugate positions are identical. The six equality patterns therefore all obey that bound. Intersections of two or more distinct equality constraints have at most two free cell classes. For multiplicities (2,2) or (4) the summed absolute integrand is bounded by (Σ |f_n|²)² and obeys (2). For multiplicities (3,1) crucially retain the signed unrestricted singleton sum D or its conjugate, as required by the inclusion-exclusion intersection: its magnitude is at most (Σ |f_n|²)^{3/2} |D|. Holder in t and (2) give O(X^ε A^{3/2} M^{1/4})=O(X^ε[A²+A sqrt M]). Do not replace that singleton by Σ|f_n|. Inclusion-exclusion controls the union. This is genuine signed cancellation for repeated denominator cells, rather than treating those as arbitrary tuples.

Thus the repeated-cell contribution, normalized by A², is ≤X^ε(1+sqrt(M/A²)), a true exponent contraction from the overall unknown M. For a mixed product of two differently weighted combs, the same argument uses two square-function bounds (2), Cauchy on their crossed sums and a maximum of the involved mixed/unrestricted fourth norms. On fixed separated ratio bands many cross-equality patterns are even empty. Any conclusion is only for the repeated-base-cell portion of the actual expansion.

The remaining piece is the four-distinct-base-cell interaction. Neither (1) nor (2) bounds this contribution. A reverse L⁴ square-function inequality for arbitrary contiguous frequency cells does not follow from their disjoint interiors or the available L² estimates; standard orthogonality only proves the L² statement, and generic adjacent-cell trigonometric sums demonstrate why a reverse inequality at L⁴ would require extra arithmetic. At the current scales a four-distinct rational near relation is still a genuine weighted dense product-root/reciprocal-comb fluctuation. The smooth positive near density is predominantly in many distinct labels, so it cannot simply be assigned to the repeated-cell piece. One cannot apply the contraction bound above to the distinct-cell term without a new signed correlation estimate. Consequently the full unknown M has no proved inequality M≲A² sqrt(M/A²) from this argument; that would additionally require the distinct-cell interaction to be bounded at this scale (or an independent asymmetric centered estimate). This is the precise unresolved step. The local cell estimate and the actual repeated-cell contraction are valid structural progress, not a proof of CD or an endpoint.

Together with the exact conditional reciprocal/radical transfer in the other note, this tests the user's iterative idea explicitly: an actual square-root normalization appears once a genuine repeated-index or independent diagonal input is available, but the two-way generic density transform itself has exponent row sum one and no contraction. No isolated new gap cutoff or broader global claim follows.

**Independent mathematical cross-audit: PASS within the stated scope.** Verified exact partition, weighted indexed Farey energies and spacing, moving integer n count, square-function bound, all six repeated-cell equality patterns including (3,1) signed singleton intersections. Root cross-check confirms the square-root contraction applies to repeated-cell contributions only. No arbitrary time-dependent amplitudes, four-distinct-cell bound, full centered diagonal, or endpoint claimed. Internal AI cross-audit, not human peer review.


## 5. Actual-index artificial-phase obstruction to norm-only contraction
January 2, 2027. Diagnostic for C3-427. It uses the true harmonic Farey cell list and the same normalization but deliberately replaces actual smooth across-label weights by highly oscillatory label-dependent phases. Thus it is NOT a counterexample to the true product moment, actual signed covariance, or C3(X).

At balance A≈K³,N=AK≈K⁴,T0=A²N. Let fixed nonnegative smooth w(b/K,x/(AK)) be compact on positive interior rectangular subintervals of b~K,x~AK and bounded below on smaller positive rectangles. Choose the same nonnegative smooth partition of unity χ(x/b−n) as C3-427, with bounded overlap and Σ_n χ=1. Use exact raw cell labels x=bn+r, so θ=r/b in bounded range when χ nonzero. Choose fixed t_* in the interior of a positive compact normalized t/T0 band where the smooth nonnegative cutoff W is bounded below. Artificially modulate each raw label by
  e(−T0 t_* b/x)=e(−T0 t_*/(n+r/b)).
This phase is constant in t, same for all cell representations of a given actual b,x, but is not smooth with bounded normalized b/K,x/(AK) derivative seminorms. The modified comb is
  D_art(t)=Σ_n f_n,art(t)=(1/K) Σ_{b,x} w(...) e((t−T0 t_*) b/x).
The χ sum is exactly one, with no endpoint deletion. The raw rectangle contains ≳K·(AK) b,x integer pairs at polynomially large scales, each positive w≥c; hence at t=T0 t_* the total positive mass is ≍AK. Normalized frequencies T0 b/x≈A N lie in an interval of length O(A N). For |t/T0−t_*|≤c/(AN) with small fixed c, after extracting a common central phase all summands have real part at least half their nonnegative magnitudes. Therefore
  M_art=(1/T0)∫ W(t/T0)|D_art(t)|⁴ dt
        ≳ (AK)^4/(AN) = A³K⁴/N ≍ K⁹.
This is an integral over a genuine positive band, not the zero-frequency peak of an unshifted comb. No arbitrary external frequency list was introduced. Constant t derivative seminorms are bounded, and each raw coefficient after normalization has size O(1/K) exactly as C3-427.

The local Farey-cell fourth upper (C3-427 eq. (1)) applies to these t-independent bounded modulations, since that proof counts exact phase spacings after Fourier decay in t; it does not require smoothness in the discrete n,b,r coefficients. Thus the diagonal square function obeys (2) of C3-427, with normalized integral ≪X^ε A². The same reviewed inclusion-exclusion proof bounds the signed union R_rep of all terms in the fourth expansion where at least two base cells coincide:
 |R_rep|≪_ε X^ε(A√M_art+A²).
It is important to keep the signed unrestricted singleton in (3,1) intersections, as in C3-427; the conclusion applies to these arbitrary t-independent phases. From M_art≳K⁹ and A≈K³, dividing by M_art gives ≪X^ε(K^-3/2+K^-3), tending to zero for sufficiently small ε. Consequently the actual-index four-distinct-cell contribution R_dist=M_art−R_rep has real part ≥(1−o(1)) M_art ≳K⁹ (the union is real by conjugate symmetry; alternatively use absolute bound on R_rep). In particular an abstract bound |R_dist|≪X^ε(A√M+A²) cannot be deduced from local cell fourth/square-function estimates plus raw coefficient magnitude and fixed t-derivative bounds: such a bound would contradict this explicit configuration.

This is strictly a diagnostic for the larger arbitrary coefficient class. The added phase derivative in normalized x/(AK) is of order T0/A≈AN, so it violates the true across-label smooth symbol budget. It does not refute genuine smooth weighted combs or show their four-distinct contribution has any power lower bound. A valid contraction must use actual normalized label regularity or finer arithmetic signs. Independent mathematical audit: PASS. Root verified normalization and distinction from actual smooth weights.

