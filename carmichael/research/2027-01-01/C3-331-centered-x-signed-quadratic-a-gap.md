# C3-331: Signed quadratic-a averaging for centered x cross covariance

January 1, 2027. This extends the small-a Fourier covariance bound C3-328 by genuine signed cancellation in the a variable, averaged over the a-gap. It uses the same exact smooth centered-x density expansion, not raw center-pair counts. Farther gaps beyond the stated threshold remain open.

## 1. Setup

Keep the notation and proof of the independently reviewed centered-x Fourier expansion:
    A=T^(3−δ), B=T³, K=T^(1+4δ/3), ρ=A/B,
    H=BKρ², L=Bρ^(−1/3), B≲R≲L, P=RKρ²=RH/B,
    C₀=1+R/B, 0≤δ≤.1.
Up to an error whose L² norm is negligible compared with the required centered norm, the density is a smooth sum
    F(x)=Σ_{a,k,0<|ℓ|≤CR} W_{a,k,ℓ}(x)e(−ℓ(1+a²k)/(x+a)),
on x≈B>0, with each weight and its j-th x derivative bounded by O_j((H/B)B^(−j)). The normalized weights come from evaluating the smooth α and Fourier smoothing multiplier at q(x)=D/(x+a); their dependence on normalized a,k,h coordinates is smooth. A fixed compact smooth cutoff in x/B is included in the L² integral.

As in C3-328, opposite-sign ℓ,ℓ' and noncomparable dyads are negligible by nonstationary phase. In a comparable positive-magnitude dyad write |ℓ|≈R', N_i=|ℓ_i|k_i≈N'=R'K, P'=N'ρ², and n_i=a_i² N_i+|ℓ_i|. Actual representations of N_i have divisor-many multiplicity. Pair phases, up to a common sign, are
    Φ(x)=n_1/(x+a)-n_2/(x+a'),
with a'=a+Δ, Δ>0; the reversed pairs are conjugate and identical estimates apply. Let Δ≈G be a gap dyad with 1≲G≲A. The previously reviewed near derivative condition is |N_1−N_2|≲1+N'G/A; failures are negligible with rapid decay. The squared density norm target is PAKHρ^(−1/3).

Here we prove the same target for this dyad whenever
    G ≲ A ρ^(5/3)/(C₀√P).                        (1)

## 2. Stationary phase in x and variation of the exact correction

A critical point x_* in a fixed enlarged positive x interval satisfies
    √n_1/(x_*+a)=√n_2/(x_*+a')≈√P'.
In particular √n_2−√n_1 ≍Δ√P', and
    x_*=(a√n_2−a'√n_1)/(√n_1−√n_2).
All critical points are unique on the positive interval. Its curvature is
    Φ''(x_*)=2n_1/(x_*+a)^3−2n_2/(x_*+a')^3
             ≍ P' Δ/B² >0.
Across an enlarged positive x interval containing a critical point, the scaled higher derivative differences are O_j(P'Δ/B^j) for j≥1, since the derivatives agree to first order at x_* and the two positive denominators differ by Δ. Thus the scaled stationary parameter is P'G≫1, and the ordinary one-dimensional stationary expansion for smooth compact weights gives main size
    (H/B)^2 B/√(P'G)
times a uniformly bounded normalized stationary weight and phase e(Φ(x_*)), with constant signature. The remainder is
    O((H/B)^2 B (P'G)^(-3/2))
per pair. This expansion is uniform with the stationary point outside the original smooth support by extending that weight by zero. If no point is in the enlarged positive interval, the ratio (√n_2/√n_1)(x+a)/(x+a') is monotone with derivative of size Δ/B² in that interval. Its distance from 1 on the original interval is ≳Δ/B when the root is outside the enlargement. Thus |Φ'|≳P'Δ/B there, and higher derivative differences have the corresponding relative scaled bounds. Nonstationary integration by parts gives rapid (P'G)^(-J) decay. The same estimates hold for negative simultaneous ℓ signs by conjugation of the phase.

The exact critical action is
    Φ(x_*)=−(√n_1−√n_2)^2/Δ.                    (2)
Ignoring only for notation the finite |ℓ_i| terms, put
    U=(√N_1−√N_2)^2.
The homogeneous action is −(a√N_1−a'√N_2)^2/Δ, which is exactly congruent modulo integers to
    −a(a+Δ) U/Δ.                                 (3)
Indeed the difference before signs is −a N_1+a' N_2, an integer.

The correction from (2) to (3) is retained in the weight. Write ε_i=√(a_i²N_i+|ℓ_i|)−a_i√N_i; then |ε_i|≲R'/(A√N'). On critical support the exact radical difference has magnitude ≍Δ√P', hence the action correction in absolute value is
    O((R'/(A√N'))√P' + (R'/(A√N'))²/Δ)
       = O(1+R'/B) ≪ C₀.                         (4)

We need its variation in a, not merely its size. For fixed Δ,N_i and fixed factorization choices ℓ_i,k_i, all of x_*/B, a_i/A, D_i/((x_*+a_i)H), the normalized curvature factor (B²Φ''(x_*)/(P'G))^(-1/2), and the correction (4) are algebraic functions of a of uniformly bounded degree on the critical support. Their ranges in the first coordinates are bounded and in the last are O(C₀). The support may be restricted to a fixed finite semialgebraic union of intervals by a,a'≈A, x_*≈B, and the positive curvature comparisons. These coordinates each have only O(1) monotone pieces there: for a fixed-degree algebraic function on a specified nonsingular branch, derivative-zero sets have boundedly many components, by elimination of its defining polynomial and derivative, with identically constant components harmless. Equivalently this is the elementary one-variable semialgebraic monotonicity fact (the degree/number of algebraic operations here is fixed). Singular endpoints and the compact support cutoffs are handled by this same finite partition; a point where the critical formula denominator vanishes cannot lie in the compact critical support with Δ>0. Thus each coordinate has bounded total variation (O(C₀) for the correction). Composition with the smooth normalized α, smoothing Fourier multiplier, and x cutoff preserves a bounded total variation up to their fixed derivative norms. In particular the normalized stationary weight including the factor e(correction) has total variation O(C₀), and supremum O(1), as a function over the finite a intervals. No claim of uniform a/A derivatives near the stationary-support boundary is needed; bounded variation suffices for partial summation.

The count of remainders in this dyad costs at most
    X^ε (H²/B) N'^2 √G/P'^(3/2)
when N'G/A≫1: there are O(A G·N'^2 G/A) admissible pairs of a,a',N_i in the near range. Dividing by the target gives O(X^ε ρ^(-5/3)√(P'G)/(PA)), power-smaller on the stated scales. The nonstationary tails are smaller. When N'G/A≲1, the earlier absolute pair estimate already gives ratio ≪X^ε ρ^(1/3)√(P'G)/P≪1, so no new stationary expansion is needed for those small product dyads.

## 3. Average quadratic Weyl bound using divisors of near integers

Assume N'G/A is larger than a sufficiently large fixed constant, so the preceding small case is excluded. On exact critical support,
    |N_1−N_2| ≍ N'Δ/A,
    U ≍ N'Δ²/A² ≍ N'G²/A².                       (5)
Indeed the critical ratio implies (up to relative error O(1/(A²K)) from |ℓ_i|)
    √(N_2/N_1) = (a/a')·(x_*+a')/(x_*+a)
and its difference from 1 has magnitude ≍Δ/A because x_*≈B≥cA. Thus (5) follows; the finite relative error is negligible for Δ≥1. In particular U>0, and for sufficiently large lower constant in N'G/A, one has U≫G/A.

Fix N_1,N_2 and their factorization choices, which are independent of a,Δ. For each occupied Δ≈G choose a Dirichlet rational approximant p/q to U/Δ with (p,q)=1, 1≤q≤A_0=⌊A⌋, and
    |U/Δ−p/q|≤1/(q A_0).
The integer m=pΔ then satisfies |qU−m|≲G/A=O(1). It is nonzero because qU≥U≫G/A on this occupied regime. For each fixed q there are O(1) possible m, and only divisor-many positive Δ|m. Consequently **each denominator q is assigned to at most X^ε occupied Δ** for these fixed N_i. All heights remain polynomial.

For any a interval of length O(A), the usual quadratic Weyl estimate gives
    |Σ_a e(−(U/Δ)a(a+Δ))|
        ≪_ε X^ε (A/√q+√A).
For completeness this follows by expanding the squared sum in shifts, bounding by geometric progressions in frequency 2(U/Δ)j, j≲A. On blocks of length q the approximant 2p/q samples an ordinary rational mesh (with the absolute factor 2), deviating by O(1/q) from it; each block contributes O(A+q log(2q)) to the sum of min(A,||2(U/Δ)j||⁻¹). There are O(A/q+1) blocks, giving O(X^ε(A²/q+A+q)) for the squared sum. This bound is uniform on all subintervals, with any linear coefficient, so partial summation handles the actual normalized stationary weight of total variation O(C₀).

Sort the assigned denominators q into increasing order, using at most X^ε repetitions and at most O(G) occupied Δ. Then
    Σ_{Δ≈G} q(Δ)^(-1/2) ≪_ε X^ε √G.
It follows that the sum over Δ of the absolute signed a-sums, after the normalized weights and exact phase correction, is
    ≪_ε X^ε C₀(A√G+G√A) ≪ X^ε C₀ A√G,          (6)
since G≲A. This is genuine cancellation over a; the Dirichlet approximation is only a bound for this family of Weyl sums, not an added approximation to the original carrier.

## 4. Signed gap budget

For the fixed Δ dyad, (5) allows at most O(N'^2 G/A) choices of the pair N_i. Their divisor-many representations remain harmless. Combine (6) with the common stationary amplitude (H/B)^2 B/√(P'G). The whole signed contribution is
    ≪_ε X^ε C₀ (H²/B) N'^2 G/√P'.
Divide by PAKHρ^(-1/3), use H/B=Kρ² and P'=N'ρ²≤O(P). The ratio is
    ≪ X^ε C₀ P'^(3/2)G/(P Aρ^(5/3))
    ≲ X^ε C₀ √P G/(Aρ^(5/3)).
This proves the claimed (1). The smaller N'G/A case and all stationary errors are already within the target as above. Summing dyads is only logarithmic.

At balance C₀=O(1), A≈B and P≈BK, so (1) extends the cross-a cutoff from T^(2/3) in the absolute proof of C3-328 to T. A uniform adjacent high-dyad cutoff is T^(1−17δ/6), using C₀≲ρ^(−1/3) and P≲BKρ^(5/3). This is a signed improvement on the SAME smooth Fourier covariance; one must not use arbitrary discontinuous masks in a before partial summation, or infer any bound for the remaining larger Δ. No global C3 exponent or full centered x variance is proved.

Independent mathematical cross-check: independent energy and coordinating review checked critical action, finite correction, semialgebraic variation, divisor-packed denominators, Weyl estimate and scale. No general far-gap bound.