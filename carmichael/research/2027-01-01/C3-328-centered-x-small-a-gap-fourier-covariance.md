# C3-328: Near-a Fourier covariance in the centered x variance

January 1, 2027. Restricted signed Fourier-pair estimate for the centered weighted x-energy of the reviewed centered bilinear transfer. This is not an absolute near-bin count in the original center list (C3-325), nor a bound for all distinct a,a' pairs.

## 1. Exact smoothing, Poisson in h, and negligible density error

Retain adjacent high dyad scales
    A=T^(3−δ), B=T³, K=T^(1+4δ/3), M=AK, ρ=A/B,
    H=BKρ², L=Bρ^(−1/3), B≲R≲L, P=RKρ²=RH/B,
    0≤δ≤.1.
For D=1+a²k, write x(a,k,h)=D/h−a. Use any smooth normalized compact positive-box weight α(a/A,k/K,h/H), including the additional smooth cutoff in x/B required by the centered transfer. All fixed-order derivatives are bounded, with constants allowed to depend polynomially on finitely many of these bounds. Let σ_x sum the weighted points x(a,k,h) over integer a,k,h, and μ_x be the same continuous pushforward. Put ν_x=σ_x−μ_x and
    f(x)=(ν_x*κ_{1/P})(x), κ_{1/P}(x)=P κ(Px).
Here κ is the fixed Schwartz kernel of the centered transfer, with smooth compact Fourier support. Both unsmoothed measures are supported on x≈B>0, so outside a fixed positive comparable enlargement their smoothing tails are negligible in L² by Schwartz decay and polynomial total variations. We may insert a smooth compact positive cutoff χ(x/B) equal to one on that enlargement.

For fixed a,k, put q(y)=D/(y+a) and
    A_{a,k}(y)=α(a/A,k/K,q(y)/H)·D/(y+a)².
The minus sign of q' is accounted for by reversing integration bounds. This smooth function is supported on y≈B, with derivatives of order m bounded by O_m((H/B)B^(−m)); the same bound up to normalized derivative constants holds for scaled a/A,k/K derivatives. On this support q≈H and |q'|≈H/B. All expressions can be extended by zero outside a fixed positive comparable range of y, without approaching y=−a.

Poisson summation in the original h variable of the smoothed discrete measure gives, for each fixed integer a,k,
    I_ℓ(x)=∫ P κ(P(x−y)) A_{a,k}(y)e(−ℓ q(y))dy
          =∫ κ(−z) A_{a,k}(x+z/P)e(−ℓ q(x+z/P))dz,
where ℓ runs over all integers. The sign of ℓ is immaterial. The ℓ=0 term summed over discrete a,k differs from the continuous reference density smoothed by κ_{1/P} only by Poisson errors in a,k. These errors are arbitrarily power-small: A_{a,k}(y) has compact smooth normalized a,k dependence with all fixed-order derivatives O(H/B), uniformly under convolution in y. Both A and K grow by fixed powers, so repeated integration by parts in the corresponding nonzero dual frequencies is uniformly summable. This is the exact continuous-density subtraction, not a replacement by an unweighted mean.

On x≈B we have |q'|≈H/B, |q''|≲H/B². Integration by parts in z on the support of A gives
    I_ℓ(x) ≪_J (H/B)(1+|ℓ|/R)^(-J),
since H/(BP)=1/R. Derivatives of the scaled phase gradient cost O_J((BP)^(-1)) relative to it, and κ has integrable derivatives. This controls |ℓ|>R X^ζ, for any sufficiently small fixed ζ>0, with an arbitrarily small total tail on choosing J large.

For |ℓ|≤R X^ζ, Taylor expansion at x (with the far Schwartz z tails discarded) gives
    I_ℓ(x)= A_{a,k}(x)e(−ℓ q(x)) hat κ(−ℓ q'(x)/P)
           +O(H/(B²P)(1+|ℓ|/R)).                 (1)
Indeed the amplitude displacement is O((H/B)|z|/(BP)); the quadratic phase error is O(|ℓ|H z²/(B²P²)); integrate these against the finite Schwartz moments. The sign in the Fourier multiplier corresponds to κ(−z); only its compact support and derivative bounds are used. If x is outside the original support near its edge, the same argument uses the smooth zero extension. The leading term is identically zero for |ℓ|>C R, since hat κ is compactly supported and A_{a,k}(x)≠0 implies |q'(x)|≈H/B.

Sum the Taylor errors through R X^ζ and all a,k: their density is O(M X^(2ζ)/B), using H R=P B. Their squared L² norm over x≈B is O(M² X^(4ζ)/B), power-smaller than the required PAKHρ^(−1/3) for small fixed ζ. We need not multiply this error by a trivial bound for the as-yet-uncontrolled leading density; the triangle inequality in L² suffices once its norm is bounded. Thus the remaining centered L² problem is reduced to the leading density
    F(x)=Σ_{a,k,0<|ℓ|≤CR} W_{a,k,ℓ}(x)e(−ℓ D/(x+a)),         (2)
with W=A_{a,k}(x)hat κ(−ℓ q'(x)/P). Each W has x derivative bounds O_m((H/B)B^(-m)), uniformly for the included ℓ. In particular no finite-D term has been discarded.

## 2. Cross-pair stationary classification

Expand ∫χ(x/B)|F(x)|² dx. A pair uses a,a', k,k', ℓ,ℓ'. Opposite signs of ℓ,ℓ' give a phase derivative of magnitude comparable to the sum of the two positive frequency scales, and are negligible by repeated integration by parts. For the same sign write
    N_i=|ℓ_i| k_i,  n_i=|ℓ_i|D_i=a_i² N_i+|ℓ_i|.
Divide |ℓ| into dyadic intervals R'≤O(R), allowing R'≈1. If N_1,N_2 fail fixed comparability bounds, phase derivatives again have magnitude comparable to the larger frequency scale, so the integral is rapidly small. Thus it suffices to consider comparable dyads, with
    N'≈R'K,   P'=N'ρ²,
and N_i≈N'. In particular P'≳Kρ²≫1. For each a,N_i, possible |ℓ_i|,k_i factorizations are divisor-many, with O(X^ε) uniform loss.

Let Δ=|a−a'|. The pair phase up to global sign is
    Φ(x)=n_1/(x+a)−n_2/(x+a').
Write σ_i=n_i/(x+a_i)^2≈P'. If Δ≥1 and
    |N_1−N_2| ≥ C_2(1+N'Δ/A),                   (3)
with a sufficiently large fixed C₂, then
    |Φ'(x)|≳ρ² |N_1−N_2|.
This follows from σ_i=(a_i/(x+a_i))² N_i+|ℓ_i|/(x+a_i)^2, the derivative in a of the first coefficient being O(ρ²/A). The additive term |ℓ_i|/(x+a_i)^2 is o(ρ²) since R/A²→0. Moreover the higher derivative differences satisfy
    B^(j−1)|Φ^(j)(x)| ≪_j ρ²|N_1−N_2|, j≥1,
by the same coefficient comparison and (3). Hence repeated smooth integration by parts gives O_J(B(1+Bρ²|N_1−N_2|)^(-J)) for the normalized pair integral. All these terms summed over polynomially many indices are negligible, because Bρ² grows by fixed power. The same estimates follow directly on noncomparable/opposite-sign dyads, with the larger scale in place of the difference.

It remains to consider
    |N_1−N_2|≲1+N'Δ/A.                           (4)
For fixed a,a',N_1≈N' this gives O(1+N'Δ/A) possible integers N_2. If Δ≥1, there is a uniform integral estimate for each such pair:
    |∫ weight_normalized(x) e(Φ(x)) dx|
       ≪ B/(√(P'Δ)).                             (5)
Indeed Φ'=σ₂−σ₁. On the region |Φ'|≤cP'Δ/B, for a sufficiently small fixed c, use
    Φ''=2σ₁(1/(x+a)−1/(x+a'))+2(σ₁−σ₂)/(x+a').
The first term has magnitude ≍P'Δ/B² and dominates the second, so |Φ''|≳P'Δ/B². The ordinary second derivative integral bound gives (5). On the complementary region |Φ'|≳P'Δ/B, the first derivative integral bound is O(B/(P'Δ)), smaller than (5) as P'Δ≫1. These regions may be partitioned into O(1) intervals on which the needed derivative condition holds: Φ' is a rational difference with bounded-degree numerator, and Φ'' can change sign at most once on the positive x support (equality of two positive reciprocal cubes). Smooth weights with bounded normalized total variation are handled by ordinary partial summation. The true pair amplitude before normalization contributes an extra (H/B)^2.

For Δ=0, the exact difference is n₁−n₂=a²(N₁−N₂)+|ℓ₁|−|ℓ₂|. Because R≪A², N₁≠N₂ again implies rapid nonstationarity at scale Bρ²|N₁−N₂|. The remaining N₁=N₂ pairs have divisor-many choices of their representations; they may simply use the integral bound O(B). No equality of the finite corrections is needed.

## 3. Small a-gap contribution and its scale

Let G≥1. For each comparable dyad, the Δ=0 contribution to the absolute sum of Fourier-pair integrals is
    ≪_ε X^ε A N' H²/B.
For 1≤Δ≤G, summing (4) and (5) over a,a',N₁,N₂ yields
    ≪_ε X^ε A N' (H²/B)/√P'
                 [√G+(N'/A)G^(3/2)].
Here Σ Δ^(-1/2)≪√G, Σ Δ^(1/2)≪G^(3/2), and the divisor multiplicities from ℓ_i k_i are absorbed. The logarithmically many sign and comparable dyadic choices are harmless, while previously discarded tails are negligible.

The squared centered x norm required in the bilinear transfer is P AKHρ^(-1/3), since E_x^cent=P^(-1)||f||². Divide the preceding bounds by it, using H/B=Kρ², P'=N'ρ² and P'≤O(P). The diagonal ratio is O(X^ε ρ^(1/3)), and the small-gap ratio is at most
    X^ε [ρ^(1/3)√(G/P) + (√P/(Aρ^(5/3))) G^(3/2)].             (6)
Consequently the complete Fourier cross-pair sector |a−a'|≤G is within the required centered-energy budget whenever
    G ≲ (Aρ^(5/3)/√P)^(2/3).
The first term of (6) is then harmless, since G≪A≪P. At balance this is G of scale (A/K)^(1/3)=T^(2/3), and a uniform high-dyad cutoff is T^(2/3−5δ/3) using P≲BKρ^(5/3). This is a genuine range of cross-a Fourier covariance after density centering, beyond the same-a diagonal.

The remaining larger Δ sector in the exact squared norm of (2) is not controlled. The estimate concerns a sum of absolute Fourier-pair integrals only on the specified cross-a range, not a nonnegative original-bin population. It does not establish an estimate for the full squared norm or imply the endpoint without the remaining signed covariance. It uses the actual smooth weighted x reference and no discontinuous restrictions on the original Carmichael or radical tuples.

Independent mathematical cross-check: separate energy and coordinating review verified the exact smoothing and density error, finite-D phase, derivative separation, oscillatory integral, and summed small-gap scale. The separated-a covariance remains open.

## 4. Corollary: small squarefree kernels of Fourier product pairs, with all a gaps

The per-pair integral bound (5) also gives a different fixed-mask deletion without restricting Δ=|a−a'|. In each comparable same-sign dyad let N_i=|ℓ_i|k_i≈N'=R'K and let σ=sf(N_1 N_2), where sf is the squarefree kernel. Fix a cutoff S_0≥1 on σ. This is a mask on the NEW Fourier product indices in (2), not on any original n=rk radical tuple.

For fixed σ, the two squarefree kernels can be written sf(N_1)=gα, sf(N_2)=gβ, with αβ=σ, pairwise coprime squarefree α,β and g coprime to σ. There are divisor-many assignments α,β. For each g, the square-multiplier counts for N_1,N_2 are at most O(√(N'/(gα))√(N'/(gβ)))=O(N'/(g√σ)), ignoring empty ranges. The harmonic g sum and the divisor assignment bound give O_ε(X^ε N'/√σ) pairs. Sum σ≤S_0 to obtain O_ε(X^ε N'√S_0) ordered product pairs, with divisor-many representations |ℓ_i|,k_i per product.

Use this count for each fixed a,a' and every Δ≥1, dropping the extra derivative proximity condition (4); pairs failing (4) are already negligible, so this enlargement is harmless for the near-pair bound (5). With the same weight (H/B)^2, sum all Δ≤O(A) using Σ Δ^(−1/2)≪√A. The absolute Fourier-pair contribution in the dyad is
    ≪ X^ε (H²/B) A N' √S_0 √A /√P'.
The Δ=0 contribution is already controlled by §3, regardless of this mask. Divide the displayed bound by P AKHρ^(−1/3), using H/B=Kρ² and P'=N'ρ²:
    ratio ≪ X^ε ρ^(1/3) √(A S_0 P')/P
          ≤ X^ε ρ^(1/3) √(A S_0/P).
Dyadic summation is harmless; a uniform cutoff S_0≲P/(Aρ^(2/3)) suffices. This includes all exact same-squareclass product pairs (σ=1), even for the otherwise unbounded far-a gaps. At balance the admitted product-kernel range is of order K. Neither this corollary nor §3 controls the large-kernel far-a Fourier covariance. Overlapping masks in the expansion of the SAME squared norm are harmless as both estimates bound the absolute sum of the selected Fourier-pair integrals.

Independent audit of §§1–3: energy FULL PASS, including Fourier sign, Taylor-error norm, finite corrections, far derivative threshold and exact scale. The corollary was separately checked by two independent reviewers and the coordinating reviewer.

