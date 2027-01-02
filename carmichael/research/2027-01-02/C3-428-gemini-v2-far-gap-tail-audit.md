# Audit of Gemini's revised far-gap centered Voronoi handoff

2 January 2027. Reviewed local Gemini commit `a47d0fc` on `research/far-gap-centered-voronoi-20270102` (original not merged or uploaded by Dot). The original revises `3e1d011` and C3-410's first audit. This record preserves the valid restricted results and identifies the remaining defects without endorsing the entire submission. Two independent AI checks agreed on the conclusions below. This is not human peer review.

## 1. PASS: exact Möbius inclusion–exclusion and large-divisor tail at balance

Put A=B=U=T³, K=T, N=UK=T⁴, G=T^g, 5/2<g≤3, L=NG/A. Retain actual factorizations N_i=k_i n_i, actual smooth weights after fixed bounded-seminorm mode separation, and a positive normalized high cutoff w(τ). On the gap N_1−N_2≈L>0, the exact indicator gcd(N_1,N_2)≤D₀ is
α_{D₀}(d)=∑_{m|d,m≤D₀} μ(d/m), summed over all d|gcd(N_1,N_2).
In particular α(d) vanishes for 1<d≤D₀ but need not vanish for larger d; d≲L is a true hard cutoff. For D₁≥D₀, define the full tail P_{>D₁}=∑_{d>D₁}α(d)S_d, where S_d is the true fixed-d product-root pair sum.

For fixed d, writing N_i=d u_i gives u_i≈N/d=M_d. The exact root-spacing normalization is δ_d=1/(AN), because the original phase scale A√N is multiplied by √d. The usual Robert–Sargos four-root estimate at this tolerance, plus subpower multiplicities of the actual divisors, gives
∫w|S_d|² ≪_ε T^ε(M_d²+δ_d M_d⁴)=T^ε(N²/d²+N³/(Ad⁴)).
Minkowski in the weighted L² norm and |α(d)|≲T^ε then give
||P_{>D₁}||₂ ≪_ε T^ε[N+N^{3/2}/(√A D₁)]
and hence
∫w|P_{>D₁}|² ≪_ε T^ε[N²+N³/(A D₁²)].
Since L≤N, choose D₁≥max(D₀,√(L/A)) to obtain the desired N³/L tail budget. This is a genuine unconditional balanced-box deletion, not a skew transfer.

## 2. Partial PASS: exact dual frequency, not a complete Voronoi decomposition

The identity ω(h,τ)=A√N τ−2√(h/c*) gives
A√N τ√(c*x)−2√(hx)=ω√(c*x).
The inverse h=(c*/4)(A√N τ−ω)² and dh/dω=−√(c*h) are exact. The old illegal freezing of h is thereby avoided in the phase.

However the revised F_t(x) still contains w_long(c*x/(k_1 U)) while k_1 is being summed as part of the generalized divisor coefficient. This does not yet give a single test function of x. Use a separate Mellin decomposition of both genuine short and long weights (including their normalizations), derive the resulting generalized divisor coefficients and their matching Bessel kernels, and prove the nonstationary and Euler–Maclaurin estimates for the whole exact smooth amplitude. The frequency identity alone does not establish the full centered Voronoi theorem or all stated uniform error terms.

In §4 the squared low-divisor sum is not represented by a same-d sum with a single α(d). It requires all pairs d,d′, α(d)overline{α(d′)}, and corresponding factor, Mellin and mode labels, or alternatively a valid Minkowski transfer with all losses paid. Thus the submission's stated Minimal Remaining Lemma 1 cannot as written imply the full desired low-d norm.

## 3. PASS: genuine b-Poisson pointwise bound

For smooth fixed normalized weights with b≈K, x≈AK and high t≈NA², ordinary Poisson in the linear b variable gives exactly
D(t)/K=∑_{x,m} W_hat(K(m−t/x), x/(AK)).
The Fourier transform decays rapidly; the central terms have |mx−t|≲T^ε x/K≈T^ε A, with positive integer product mx of polynomial height. There are O(T^ε A) product integers and subpower divisor multiplicities. Hence D(t)≪_ε T^ε K A. This is a pointwise bound, not the four-distinct-cell mixed fourth-moment estimate. Exact x-Poisson summation followed by stationary asymptotics needs explicit derivative norms and error control; it is not an exact algebraic equality of arbitrary weighted fourth moments.

## 4. Finite verification and scope

The revised stdlib Python script `verify_far_gap_v2_mobius_omega_c423.py` reran locally with exit code 0. It verifies fraction exponent identities and finite full Möbius split examples and reports floating-point oscillatory diagnostics and C3-423 kernel identities. These are finite checks only; their agreement does not certify the missing analytic estimates.

The safe tail and pointwise bounds above passed independent mathematical review. The missing true joint off-diagonal remains open, in particular four distinct base-denominator cells in C3-427. No new global C3 exponent, no endorsement of the complete Gemini original, and no main merge.
