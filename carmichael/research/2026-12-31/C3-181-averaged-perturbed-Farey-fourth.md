# Averaged perturbed Farey fourth moment for rational-twist inner sums

Research note. Independent AI-assisted mathematical audit and root verification: PASS; external human peer review pending.

This is a restricted rigorous component of the divisor-weighted square-root moment; it does not bound the full cross-m reciprocal sum.

Let K≥2, A,N≥2 have polynomial height in X, with A²≫K⁴ and N≫K⁴ (fixed constants harmless). Let F_K be the reduced rational fractions θ=a/d in [0,1], 1≤d≤C K, with 0≤a≤d and gcd(a,d)=1 (endpoints have denominator one). Suppose for each integer m in a fixed positive dyadic A interval,
 B_m(v)=sum_{θ∈F_K} b_{θ,m}(v) e(v(θ+θ²/m)),
 where v lies in a fixed compact positive N interval and the normalized smooth coefficient bounds are
 |(N d/dv)^h b_{θ,m}(v)| ≤ C_h/d
 for all fixed orders h used below. These bounds include the product of a smooth stationary amplitude and the Fourier rational-twist coefficients obtained by combining k~K multiples of each reduced denominator: sum_{k~K,d|k} 1/k≪1/d.

Then
 sum_{m~A} int_{v~N}|B_m(v)|^4 dv ≪_epsilon X^epsilon A N,
 with polynomial dependence on a fixed finite list of smooth seminorms. More generally the proof gives
 ≪_epsilon X^epsilon A N [1+K⁴/A²+K⁴/(A N)+K⁴/N]
 without the displayed scale assumptions.

## 1. Exact Farey additive energy

For four reduced fractions θ_i=a_i/d_i, let L=lcm(d_1,d_2,d_3,d_4), and write Δθ=θ_1+θ_2−θ_3−θ_4. The numerator of Δθ over L is an integer. For fixed denominators, the congruence specifying that integer modulo L has at most product(d_i)/L solutions in the residue classes a_i mod d_i: the homomorphism
 product Z/d_i → Z/L, (a_i)↦sum ε_i a_i L/d_i
 is onto, since gcd(L/d_1,...,L/d_4)=1. Restricting to reduced numerators only lowers the count; the endpoints contribute at most an extra fixed factor.

If Δθ=0, each maximal prime power occurring in L must occur in at least two of the reduced denominators. Otherwise reduction of the numerator relation modulo that prime forces the corresponding reduced numerator to be divisible by that prime. Consequently L² divides product(d_i), so L≪K². With weight product 1/d_i, each fixed denominator tuple contributes at most 1/L. Summing over L and divisor tuples gives
 sum_{Δθ=0} product 1/d_i ≪ sum_{L≪K²} tau(L)^4/L ≪_epsilon X^epsilon.
This also implies the fixed-quadratic-coefficient fourth moment via ordinary large sieve for pair-sum frequencies spaced at least constant times K^(-4), but the variable coefficient v/m requires the next averaging step.

## 2. Near collisions averaged over m

For each tuple write Δθ=a/L and Δ(θ²)=b/L², with integers a,b and |b|≪L². Fix W≥1. We bound the weighted number of tuples and m with
 |a/L+b/(m L²)| ≤ W/N.
The a=0 portion, including any m, is ≪_epsilon A X^epsilon by Section 1. For a≠0, the condition first implies
 1≤|a|≪L/A+W L/N.
For each fixed tuple with this nonzero a, multiplying the condition by m shows that the allowable m lie in an interval of length O(A W L/(N|a|)): |m a/L+b/L²|≪A W/N. Thus at most O(1+A W L/(N|a|)) integers m can occur.

For fixed denominators and exact a, Section 1's linear congruence bound still gives weighted count at most O(1/L), even though the value b is not fixed. We used a uniform interval-length bound independent of b. Since all d_i divide L, there are at most tau(L)^4 denominator choices. Summing positive and negative a up to O(L/A+W L/N), their total contribution for each L is
 ≪ tau(L)^4 [1/A+W/N+(A W/N) log(2+K+W)].
Here the log bounds the harmonic a sum; in fact |a|≪L always. As L≪K⁴, division by A gives the averaged near-collision estimate
 (1/A) sum_{m~A} sum_{|Δθ+Δ(θ²)/m|≤W/N} product 1/d_i
 ≪_epsilon X^epsilon [1+K⁴/A²+W K⁴/(A N)+W K⁴/N].
All constants are uniform; there is no spacing assumption for the perturbed fractions and no random coefficient assumption. For arbitrarily large W in dyadic tails, use the |a|≪L bound in the harmonic logarithm, so the X^epsilon cost is uniform in W.

## 3. Fourth-moment consequence and scale

Use a nonnegative smooth majorant of the v interval. Expanding the fourth power and repeatedly integrating by parts gives for each quadruple an integral bound
 ≪_h N product(1/d_i) (1+N|Δθ+Δ(θ²)/m|)^(-h),
 by the derivative bounds on coefficients. Sum over m and dyadic widths W; Section 2 grows at most linearly with W, so sufficiently large h gives the displayed moment estimate.

At the balanced C3 harmonic scales K=T, A=T³, N=T⁴, the factors K⁴/A²=T^-2 and K⁴/N=1 are harmless. On the adjacent top ray, K⁴/N=T^(7 delta/2), K⁴/A²=T^(−2+22 delta/3), and N/A²=T^(−2+23 delta/6). Thus the averaged inner moment loses at most T^(7 delta/2) at the top for sufficiently small delta (in addition to the stated smooth seminorms). At lower dyadic N the formula records the exact K⁴/N loss, rather than claiming a uniform diagonal bound.

After the rational-twist B-process, the root phase is e(ω²/[4(m−θ)]), with m~A, θ=ℓ/k. Its Taylor expansion is
 e(ω²/(4m)) e(v(θ+θ²/m)) times a uniform phase correction of size O(N/A²),
 where v=ω²/(4m²)~N. At balanced scales N/A²=T^-2. The result above controls the averaged inner fourth moments for the quadratic approximation, including smooth coefficient modulations. In fact the exact Taylor remainder can be retained in the coefficient: 1/(m−theta)=m^(-1)+theta m^(-2)+theta² m^(-3)+theta³/[m³(m−theta)], so its phase is v theta³/[m(m−theta)]. Every normalized v derivative of its exponential has bounded seminorm whenever N/A²≪1. The stationary amplitude is likewise smooth in v/N after substituting omega=2m sqrt(v), with m/A in a fixed positive interval. Thus the inner moment handles the exact reciprocal phase after removing the common carrier, for all genuinely smooth amplitudes; no high Taylor term has been lost. If hard endpoint weights require a separate smoothing or dyadic boundary argument, that is not supplied by this inner lemma.

Most importantly, the overall dual sum also sums over m with the carrier phase e(ω²/(4m)). Averaged individual B_m moments do not imply diagonal fourth moment for that sum. Any final transfer must bound cross-m correlations; treating these inner coefficients as arbitrary slowly varying weights would be invalid, because v changes on the large scale N. No endpoint is claimed.
