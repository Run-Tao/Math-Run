# Transfer of the near-pair divisor sectors to the smooth far-gap mixed root expansion

January 1, 2027. This note supplies the uniform derivative and stationary-error bookkeeping for using the selected rational-comb sectors in the actual smooth high-product self-dual mixed covariance. It does not give a bound for the unrestricted mixed fourth moment. In particular, the generic large raw numerator and large reduced denominator sector is not covered.

## 1. Actual separated root factors and growing seminorms

Use the independently audited smooth self-dual radial chart at genuinely far gap G≍A. Put N=RK, R≍B (the actual long factor is R here), Xi=A√N, X_*=A²N, Q=AK. The high adjacent scales have 1≲C₀≲ρ^(-1/3). The global base-gap separation recently checked in the far regime has derivative scale D=ρ^(-1) and short-factor scale 1, absolute coefficient norm O(X^ε D^(5/2)), with real separated full-scale product modulations of size at most W=D X^ζ (ζ arbitrarily small fixed). This is the smooth self-dual chart; for the older original x chart one would instead retain its older coefficient loss and larger C₀/ρ derivative scale.

For clarity consider a product factor of the separated mixed integral:
\[
 S_\mathrm{pr}(\xi)=\sum_{r,k} w(r/R,k/K)e(\xi\sqrt{rk}),
 \qquad \xi\asymp\Xi,
\]
where the smooth modulation in rk/N and k/K has been included in w. Its absolute size is bounded, compact support stays in fixed positive normalized boxes, and every fixed normalized derivative of order j is O_j(W^j). The actual k,r remain integer labels. The analogous ordinary factor is a smooth root sum on N labels with a real full-scale modulation |m|≲W explicitly retained.

The following growing-seminorm version of the previously reviewed short-product chart is valid uniformly:
\[
 S_\mathrm{pr}(\xi)=e(-1/8)\sqrt{N/A}\,T(x)
 +O\left(W^{5/2}\sqrt{R/(AK)}+\frac{W²}{R}\sqrt{N/A}\right),
 \quad x=\xi²/4\asymp X_* .                          \tag{1}
\]
Here
\[
 T(x)=\sum_{\alpha=p/d}c_{\alpha}(x)e(\alpha x)
\]
is the genuine reduced rational comb, with d∈[cA,CQ], signed nonzero |p|/d≍1/A, and
\[
 |(X_*\partial_x)^j c_{p/d}(x)|\ll_j W^j A/d .        \tag{2}
\]

Here are details to make (1)--(2) valid with the growing modulation norms. Poisson in k as in the fixed-smooth-weight chart gives positive central dual j≍AR and phase x r/j. The normalized stationary parameter is λ=AN. On the central compact region the ordinary one-variable Morse coordinate about the critical k/K is uniformly nonsingular; after smooth extension by zero the exact stationary integral is a constant Gaussian times a Fourier integral of the transformed compact weight against a multiplier e(c η²/λ). Its leading error is bounded by λ^(-3/2) times the weighted Fourier norm ∫|hat w(η)|η² dη, with the physical factor K. This norm is O(W^(5/2)): on |η|≤W use Cauchy--Schwarz and bounded L² norm; on dyadic |η|≍V≥W use the L² norm of any fixed derivative m>5/2, which is O(W^m), yielding O(W^m V^(5/2−m)), summable. The Morse change preserves these derivative norms. Noncentral tails, including critical points outside an enlarged compact interval, are negligible by smooth integration by parts, since λ≫W by a fixed power. Summing this error over O(AR²) central (r,j) pairs gives the first term of (1). Retain the smooth leading weight W₁ with normalized derivatives O_j(W^j), supported in the same positive r/R range.

The second Poisson in r is exact and linear. It gives the short product integral kernel
\[
 \widehat W_1((R/j)(qj-x),j/(AR),\xi/\Xi),
\]
summed over j,q with q≍Q after negligible tails (noncentral arguments have size ≫R and W≪R). The transform in the first variable obeys, for the remaining normalized derivatives of order a and any fixed v derivative,
\[
 O_{a,b,L}(W^a(1+|v|/W)^{-L}).
\]
This follows by integrating by parts in the compact r/R variable and combining with the trivial L1 bound; derivatives in v merely insert bounded powers of the compact variable.

Freeze j and its associated argument scale at j_*=x/q as in the earlier comb proof. With v=(R/j_*)q(j-j_*), the normalized j displacement is O(|v|/(AN)) and the first argument displacement is O(v²/(AN)) on the comparable j support. By the mean-value theorem and the last weighted Fourier estimates, the kernel error is
\[
 O_L\left(\frac{W|v|+v²}{AN}(1+|v|/W)^{-L}\right).
\]
Since the v spacing on the integer j lattice is ≍K≫W, summing this error over j gives O(W²/(AN)) for each x,q. Summing q gives O(W²/R); multiplying the stationary scale √(N/A) gives the second error in (1). Noncomparable j values give arbitrary decay. All support extensions are smooth; freezing does not introduce an integer rounding choice.

Poisson in the frozen j sum is exact. Its coefficients have size O(1/K) and j-th normalized x derivative O_j(W^j/K). The Fourier support remains in |ell|≍K: inverse transforming the frozen kernel evaluates W₁ at the corresponding normalized original r/R variable, whose fixed positive support is unchanged by the modulations. Grouping q,ell into reduced p/d costs multiplicity O(Q/d) as previously reviewed; this gives (2). In particular the centering is still exact, and the actual product coefficient has not been assumed arbitrary.

For ordinary roots, the exact B-process from the mixed theorem gives amplitude √(N/A) times a comb of O(A) shifted reciprocal frequencies 1/(v−m/N), v≍A, coefficients of bounded normalized x derivatives, and error O((AN)^(-1/2)). The real shift is retained in the phase.

The errors in (1) and the ordinary formula are negligible in the full normalized fourth integral after the separated coefficient loss. Indeed each original root factor has L4 norm at most X^ε√N(1+N/A)^(1/4) by the reviewed positive Robert--Sargos spacing estimate (modulations have modulus one); for the ordinary factor the sharper bound with shift may also be used. The same bound applies to the main comb expression by the L4 triangle inequality. Replacing one factor by its uniform error contributes at most X^ε N^(3/2)(1+N/A)^(3/4) times that error; even this conservative bound is power-smaller than N² on the stated adjacent high scales. For example W≤T^(δ+small), first product error in (1) has T exponent at most 5δ/2−1/2−δ/6<−1/4 up to small margins, and the second is smaller. The polynomial outer scale ρ^(-19/6) and coefficient factor are harmless against the √N saving here; the actual far normalization is checked next. This bounds the total replacement remainder, not a masked error inferred from a main-term label selection.

## 2. Exact near constraints and selected mixed pair sectors

After the ordinary and product comb steps, each main mixed factor product has the common amplitude N²/A². In a mixed re-pairing, each pair contains one genuine product frequency p/d and one shifted ordinary reciprocal ±1/(v−m/N). Any of the appropriate signed re-pairings of the fourth-frequency difference may be chosen.

Use *unshifted* rational pair labels p/d±1/v for defining the masks from the preceding note:
C3-371, `C3-371-weighted-root-pair-sum-small-denominator-near-sector.md`.
Their exact phase shifts are not discarded. The difference between shifted and unshifted ordinary frequencies is O(W/X_*), because v≍A. Also the normalized x derivatives of the integral amplitudes and products of coefficients have the scale W from (2), including the separated τ modulation after smooth change of variable x≍Xi². Integration by parts in x/X_* therefore makes the absolute kernel decay as (1+X_*|β_shift−β'_shift|/W)^(-L), for arbitrarily large fixed L. In shell Y=2^b, the exact inequality on shifted pairs implies an unshifted near constraint of radius O(YW/X_*). This enlargement replaces Y by YW in the freshly proved divisor counts; the exact phase remains in the integral.

For any nonzero low reduced unshifted mixed-pair denominator ≤D_max on at least one side, the normalized weighted comb contribution is consequently
\[
 M_\mathrm{low}\ll X^\epsilon\left(\frac{D_{\max}²}{A}
                      +\frac{W D_{\max}³}{A R}\right).      \tag{3}
\]
Indeed mixed pair denominator product is at most O(AQ), so QA/X_*=1/R. The exact dyadic-shell proof applies until YW/X_* ≪1/Q, and afterward the old polynomial-mass/arbitrary-decay tail is negligible (W much smaller than the corresponding polynomial scale). This is the same true cross low denominator estimate as before, not a new claim of small mean for all pairs.

For the raw signed mixed pair numerator s=p_1d_2+p_2d_1, use its nonzero selected sector
\[
 |s|\lesssim S_*\frac{\sqrt{d_1d_2}}{\sqrt{AQ}}
\]
on at least one side. The validated monotone-product argument with maximal denominator product AQ gives
\[
 M_\mathrm{raw}\ll X^\epsilon
             \left(A S_*²+\frac{W A² S_*}{R}\right).       \tag{4}
\]
The near shells initially require YW/X_* smaller than c/(AQ) so that the other pair is nonzero and comparable. This holds through polynomially many shells before rapid tails take over, since X_*/(AQ)=R≫W. Input frequency ratios stay comparable to 1/A exactly. Use either or both finite mixed re-pairings; any finite union is bounded absolutely by the sum. Exact zero unshifted pair interactions cost A² by Cauchy; their cross nonzero part is negligible since the other rational denominator ≤AQ and shifts are O(W/X_*). Away balance the outer coefficient loss must still be paid even on that A² contribution, so no new adjacent zero-pair endpoint assertion is made.

These selected bounds account for the near-unequal weighted rational comb interactions, not merely exact coincidences. The normalization of (3)--(4) is the x-dyad expectation (integral divided by X_*), equivalent to the original normalized τ integral.

## 3. Endpoint budget with the actual separated coefficient norm

The previously proved far mixed radial transfer has common factor giving normalized ratio ρ^(-2/3)(P′/P) for a mixed fourth at the diagonal value N², before the separated coefficient absolute norm. Use the refined smooth self-dual norm D^(5/2) (D=ρ^(-1)), and define
\[
 \mathcal B=\max(1,D^{5/2}\rho^{-2/3} P'/P).
\]
The kernel shift/broadening W is already paid in (3)--(4). Since each selected mixed root integral has size X^ε(N²/A²) times its M, it suffices that M≤A²/𝔅. Thus these selected parts of the actual smooth far-gap high product expansion are at the endpoint scale for
\[
 D_{\max}\lesssim\min(A^{3/2}\mathcal B^{-1/2},
                 A(R/(W\mathcal B))^{1/3})
\]
in (3), or
\[
 S_*\lesssim\min(\sqrt{A/\mathcal B},R/(W\mathcal B))
\]
in (4). At balance ρ=1,C₀≍1, W is subpower and 𝔅≍1, recovering the mixed cutoff D_max≈A^(4/3) and S_*≈√A (up to arbitrarily small power margins). The adjusted adjacent formulas retain the true smooth-mode loss. This is a bound on explicitly selected rational tuple sectors of the stationary main expansion, plus the separate total replacement error from §1. It is not a conclusion by restricting the Hölder estimate on the original untransformed mixed root factors.

The generic upper product range still contains tuples with both raw numerators and reduced denominators large, outside these masks. No general fourth moment or global C3 exponent follows from this transfer. Independent mathematical cross-check passed the growing seminorm errors, kernel freezing, exact ordinary shift, widened shells and actual selected-sector normalization. Internal AI review, not human peer review.
